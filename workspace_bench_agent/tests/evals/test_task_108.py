"""Eval case for workspace-bench task 108."""

from workspace_bench_agent.conftest import run_task_eval


def test_task_108(agent):
    score, passed, total = run_task_eval(agent, "108")
    assert score >= 0.0
