# Proposal

## Summary
Added `compute_hash` tool for efficient file hash computation, registered it in the agent graph, and improved the prompt with clearer instructions for task completion.

## Why this should help
- `compute_hash` provides a dedicated tool for file hash computation (md5/sha256/sha1) used in duplicate detection and file verification, reducing the need for ad-hoc `execute("python3 -c ...")` calls.
- The prompt now explicitly instructs the agent to end its response with ONLY the Python list of output file paths (no code fences, no extra text after it). This addresses the root cause of the prior iteration's failure where output files existed but the judge couldn't read them — the agent was wrapping or burying the output list in explanatory text.
- Added guidance for creating binary Office documents (use `execute` with python-docx/openpyxl/python-pptx, not `write_file`), preventing common errors.
- Cleaned up `prompt.txt` to contain only prompt text (instead of the full `graph.py` Python code), keeping `BASE_PROMPT` in sync across both surfaces.

## Surfaces changed
- `current/tools.py` — Added `compute_hash(path, algorithm)` tool
- `current/graph.py` — Imported `compute_hash`, added to `tools=[...]`, updated inline `BASE_PROMPT` with improved task completion guidance and `compute_hash` reference
- `current/prompt.txt` — Replaced full graph.py code with clean prompt-only text; same improvements as graph.py's BASE_PROMPT
