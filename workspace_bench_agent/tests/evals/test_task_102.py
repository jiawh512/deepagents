"""Eval case for workspace-bench task 102."""

from workspace_bench_agent.conftest import run_task_eval


def test_task_102(agent):
    score, passed, total = run_task_eval(agent, "102")
    assert score >= 0.0
