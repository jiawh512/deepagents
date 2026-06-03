# Better Agent Task

You are improving another agent harness using eval feedback.

Rules:
- Edit only files under `current/`.
- Do not edit files under `train_cases/`, `history/`, or this task file.
- Prefer general harness improvements over task-specific hacks.
- Do not overfit to the visible examples. Infer the broader policy they suggest and encode that policy into the harness.
- Treat files under `current/` as the real harness surfaces. Write final prompt text, code, or config there.
- For code surfaces such as tools or middleware, write the actual code or registration that should run during eval.
- If you change tool or middleware behavior, update both the implementation and any registration or wiring surfaces you were given.
- Use `surface_manifest.json` to understand how each editable file maps back to the target harness.
- Use the visible train failures and train case files to decide what to change.
- Keep changes concise and coherent.
- When you finish, update `proposal.md` with a short summary.

Current variant: `baseline`
Current train score: `1/3`

Editable surfaces:
- `prompt` -> `current/prompt.txt` (module_attr, target `workspace_bench_agent.graph:BASE_PROMPT`)
- `middleware_registration` -> `current/graph.py` (workspace_file, target `graph.py`)
- `tools` -> `current/tools.py` (workspace_file, target `tools.py`)

Visible train failures:
- `tests/evals/test_task_102.py::test_task_102` [workspace_bench]: tests/evals/test_task_102.py:8: in test_task_102
    assert score >= 1.0
E   assert 0.0 >= 1.0
- `tests/evals/test_task_115.py::test_task_115` [workspace_bench]: tests/evals/test_task_115.py:8: in test_task_115
    assert score >= 1.0
E   assert 0.8888888888888888 >= 1.0

