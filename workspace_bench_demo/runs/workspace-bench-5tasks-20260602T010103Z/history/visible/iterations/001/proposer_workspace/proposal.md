# Proposal

- Summary: Fixed two root causes of train failures: (1) `compute_hash` and `parse_pdf` tools resolved paths against the wrong working directory, causing "File not found" errors in task 115; (2) the agent was using absolute paths for `write_file`, which the judge could not track. Added explicit "Path Rules" to the prompt forbidding absolute paths, and updated both tools to resolve relative paths against `WB_TASK_WORK_DIR`. Also removed the DeepSeek-incompatible `extra_body={"thinking": ...}` from the LLM config and increased `max_retries` from 3 to 5 to mitigate the transient API connection error in task 102.

- Why this should help:
  - Task 115: The agent can now successfully call `compute_hash` with relative paths, and the prompt instructs it to use only relative paths for `write_file`, ensuring the judge can see and verify `output2.md`.
  - Task 102: Removing the Anthropic-specific `thinking` parameter from the DeepSeek API request reduces the chance of server-side connection drops, and more retries improve resilience against transient network errors.

- Surfaces changed:
  - `current/tools.py` — Added `_resolve_path()` helper and updated `parse_pdf` and `compute_hash` to resolve paths relative to `WB_TASK_WORK_DIR`.
  - `current/prompt.txt` / `current/graph.py` — Added "Path Rules (CRITICAL)" section instructing the agent to always use relative paths and never absolute paths for all file operations. Removed `extra_body={"thinking": {"type": "disabled"}}` from `ChatOpenAI` initialization. Increased `max_retries` from 3 to 5.
