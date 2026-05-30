"""Manual end-to-end test for workspace-bench task 115."""

import json
import os
import shutil
import sys
from pathlib import Path

# Ensure workspace_bench_agent is importable
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from workspace_bench_agent.graph import build_agent
from workspace_bench_agent.judge_wrapper import run_judge

TASK_ID = "115"
TASK_ROOT = Path("/Users/zxc/workspace-bench/Workspace-Bench/evaluation/tasks_lite")
META_PATH = TASK_ROOT / TASK_ID / "metadata.json"
DATA_DIR = TASK_ROOT / TASK_ID / "data"
WORK_DIR = Path("/tmp/wb_task_115_manual")


def main():
    print(f"=== Manual Run: Task {TASK_ID} ===")

    # 1. Load metadata
    meta = json.loads(META_PATH.read_text(encoding="utf-8"))
    prompt = meta["task"]
    expected_outputs = meta.get("output_files", [])

    # Append explicit output filename requirement to the prompt
    if expected_outputs:
        output_names = ", ".join(f"`{f}`" for f in expected_outputs)
        prompt = (
            f"{prompt}\n\n"
            f"CRITICAL: You MUST create the following output file(s) exactly as named: {output_names}. "
            f"Do NOT use any other filename."
        )
    print(f"Task: {prompt}")
    print(f"Expected outputs: {expected_outputs}")

    # 2. Prepare workspace
    if WORK_DIR.exists():
        shutil.rmtree(WORK_DIR)
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    for item in DATA_DIR.iterdir():
        if item.is_file():
            shutil.copy2(item, WORK_DIR / item.name)
    print(f"Workspace prepared: {WORK_DIR}")
    print(f"Files: {list(WORK_DIR.iterdir())}")

    # 3. Set env var for agent
    os.environ["WB_TASK_WORK_DIR"] = str(WORK_DIR)

    # 4. Build agent and run
    print("\n--- Building agent ---")
    agent = build_agent()

    print("\n--- Invoking agent ---")
    print(f"Prompt: {prompt}")
    result = agent.invoke({"messages": prompt})

    print("\n--- Agent finished ---")
    final_msg = result.get("messages", [])
    if final_msg:
        last = final_msg[-1]
        print(f"Final message type: {getattr(last, 'type', 'unknown')}")
        content = getattr(last, "content", "")
        print(f"Final content preview: {str(content)[:500]}")

    # 5. Debug: list ALL files in workspace after agent run
    print("\n--- Workspace files after agent run ---")
    for f in sorted(WORK_DIR.rglob("*")):
        if f.is_file():
            rel = f.relative_to(WORK_DIR)
            print(f"  {rel} ({f.stat().st_size} bytes)")

    # 6. Check output files
    print("\n--- Checking output files ---")
    output_files = []
    for f in expected_outputs:
        p = WORK_DIR / f
        if p.exists():
            size = p.stat().st_size
            print(f"  ✅ {f} exists ({size} bytes)")
            output_files.append(str(p))
        else:
            print(f"  ❌ {f} NOT FOUND")

    if not output_files:
        print("\nNo output files generated. Skipping judge.")
        return

    # Show output content preview
    for f in output_files:
        p = Path(f)
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
            print(f"\n--- {p.name} content preview ---")
            print(text[:2000])
        except Exception as e:
            print(f"\n--- {p.name} --- (failed to read: {e})")

    # 6. Run judge
    print("\n--- Running AI Judge ---")
    try:
        judge_result = run_judge(
            task_dir=WORK_DIR,
            metadata=meta,
            output_files=output_files,
        )

        rubrics = judge_result.get("rubrics", [])
        summary = judge_result.get("summary", {})

        print(f"\nJudge Summary: {json.dumps(summary, ensure_ascii=False, indent=2)}")

        passed = sum(1 for r in rubrics if r.get("passed"))
        total = len(rubrics)
        score = passed / total if total > 0 else 0.0
        print(f"\nPartial Score: {passed}/{total} = {score:.2%}")

        print("\n--- Detailed Rubric Results ---")
        for i, r in enumerate(rubrics, 1):
            status = "✅ PASS" if r.get("passed") else "❌ FAIL"
            print(f"{i}. {status}: {r.get('rubric', '')[:80]}")
            print(f"   Evidence: {r.get('evidence', 'N/A')[:120]}")

        # Save judge result
        judge_path = WORK_DIR / "judge_result.json"
        judge_path.write_text(json.dumps(judge_result, ensure_ascii=False, indent=2))
        print(f"\nJudge result saved to: {judge_path}")

    except Exception as e:
        print(f"Judge failed: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
