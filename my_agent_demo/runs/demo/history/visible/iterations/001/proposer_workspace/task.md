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
Current train score: `0/4`

Editable surfaces:
- `prompt` -> `current/prompt.txt` (module_attr, target `my_agent.graph:BASE_PROMPT`)
- `tools` -> `current/tools.py` (workspace_file, target `my_agent/tools.py`)
- `middleware_impl` -> `current/middleware.py` (workspace_file, target `my_agent/middleware.py`)
- `middleware_registration` -> `current/graph.py` (workspace_file, target `my_agent/graph.py`)

Visible train failures:
- `tests/evals/test_calculator.py::TestCalculator::test_basic_addition` [tool_use]: case missing from junit.xml
- `tests/evals/test_calculator.py::TestCalculator::test_complex_expression` [tool_use]: case missing from junit.xml
- `tests/evals/test_weather.py::TestWeather::test_weather_query` [tool_use]: case missing from junit.xml
- `tests/evals/test_file_ops.py::TestFileOperations::test_write_and_read_file` [tool_use]: case missing from junit.xml

