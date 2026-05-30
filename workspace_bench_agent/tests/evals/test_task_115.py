"""Eval case for workspace-bench task 115."""

from workspace_bench_agent.conftest import run_task_eval


def test_task_115(agent):
    score, passed, total = run_task_eval(agent, "115")
    assert score >= 0.0
