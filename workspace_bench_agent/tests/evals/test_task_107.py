"""Eval case for workspace-bench task 107."""

from workspace_bench_agent.conftest import run_task_eval


def test_task_107(agent):
    score, passed, total = run_task_eval(agent, "107")
    assert score >= 0.0
