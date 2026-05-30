"""Pytest fixtures and shared eval logic for workspace-bench tasks."""

import json
import os
import shutil
import sys
from pathlib import Path

import pytest

# Ensure workspace_bench_agent is importable when pytest runs from uv run --project
sys.path.insert(0, str(Path(__file__).resolve().parent))

from workspace_bench_agent.graph import build_agent
from workspace_bench_agent.judge_wrapper import run_judge

TASK_ROOT = Path("/Users/zxc/workspace-bench/Workspace-Bench/evaluation/tasks_lite")


def pytest_configure(config):
    """Capture --evals-report-file path so tests can write scores there."""
    try:
        report_file = config.getoption("--evals-report-file")
    except ValueError:
        report_file = None
    if report_file:
        os.environ["PYTEST_EVAL_REPORT"] = report_file


def run_task_eval(agent, task_id: str) -> tuple[float, int, int]:
    """Generic eval logic for any workspace-bench task.

    Returns:
        (score, passed_rubrics, total_rubrics)
    """
    meta_path = TASK_ROOT / task_id / "metadata.json"
    data_dir = TASK_ROOT / task_id / "data"
    work_dir = Path(f"/tmp/wb_task_{task_id}")

    # 1. Load metadata
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    prompt = meta["task"]
    expected_outputs = meta.get("output_files", [])
    rubrics = meta.get("rubrics", [])

    # Append explicit output filename requirement
    if expected_outputs:
        names = ", ".join(f"`{f}`" for f in expected_outputs)
        prompt = (
            f"{prompt}\n\n"
            f"CRITICAL: You MUST create the following output file(s) exactly as named: {names}. "
            f"Do NOT use any other filename."
        )

    # 2. Prepare workspace
    if work_dir.exists():
        shutil.rmtree(work_dir)
    work_dir.mkdir(parents=True, exist_ok=True)
    for item in data_dir.iterdir():
        if item.is_file():
            shutil.copy2(item, work_dir / item.name)

    # 3. Run agent
    os.environ["WB_TASK_WORK_DIR"] = str(work_dir)
    try:
        result = agent.invoke({"messages": prompt})
    except Exception as exc:
        # Agent crashed — write score 0 and re-raise so pytest marks it failed
        _write_score_report(0.0, 0, len(rubrics))
        raise

    # 4. Collect output files
    output_files = []
    for f in expected_outputs:
        p = work_dir / f
        if p.exists():
            output_files.append(str(p))

    # 5. Run judge (no outputs → score 0)
    if not output_files or not rubrics:
        _write_score_report(0.0, 0, len(rubrics))
        return 0.0, 0, len(rubrics)

    try:
        judge_result = run_judge(
            task_dir=work_dir,
            metadata=meta,
            output_files=output_files,
        )
    except Exception:
        # Judge failed — fall back to file-existence heuristic
        _write_score_report(0.0, 0, len(rubrics))
        return 0.0, 0, len(rubrics)

    judged_rubrics = judge_result.get("rubrics", [])
    passed = sum(1 for r in judged_rubrics if r.get("passed"))
    total = len(rubrics)
    score = passed / total if total > 0 else 0.0

    # Save judge result for debugging
    (work_dir / "judge_result.json").write_text(
        json.dumps(judge_result, ensure_ascii=False, indent=2)
    )

    # 6. Write score report for better-harness
    _write_score_report(score, passed, total)

    return score, passed, total


def _write_score_report(score: float, passed: int, total: int) -> None:
    """Write summary.json so better-harness can read the partial score."""
    report_file = os.environ.get("PYTEST_EVAL_REPORT")
    if not report_file:
        return
    summary = {
        "passed": passed,
        "total": total,
        "correctness": score,
    }
    Path(report_file).write_text(json.dumps(summary, indent=2) + "\n")


@pytest.fixture
def agent():
    """Build the inner agent for workspace-bench tasks."""
    return build_agent()
