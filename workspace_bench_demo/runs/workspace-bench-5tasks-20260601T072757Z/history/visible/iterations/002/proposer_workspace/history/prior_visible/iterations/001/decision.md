# Iteration 1

- Starting variant: `baseline`
- Candidate variant: `iter-001`
- Decision: `rejected`
- Train: `1/3`
- Changed surfaces: `middleware_registration, prompt, tools`
- Reason: did not improve combined score

## Proposal Summary

# Proposal

## Summary
Added a `compute_hash` tool for efficient file hash computation (md5/sha256), registered it in the agent graph, and updated the prompt to reference it. Also cleaned up `prompt.txt` to contain only prompt text (instead of the full graph.py Python code), and updated `graph.py`'s inline `BASE_PROMPT` to match.

## Why this should help
- Task 115 (and any future duplicate-detection or file-verification task) benefits from a dedicated `compute_hash` tool instead of the agent needing to write ad-hoc Python in `execute()` blocks. The tool auto-installs hashlib (stdlib), returns structured hash + file size, and avoids `read_file` on large binary files.
- Clean separation of `prompt.txt` (pure prompt) from `graph.py` (full Python module) ensures the harness correctly sets `BASE_PROMPT` without Python-code noise in the system prompt.
- The `compute_hash` tool generalizes well: duplicate detection, checksum verification, file comparison across many workspace-bench tasks.

## Surfaces changed
- `current/tools.py` — Added `compute_hash` tool
- `current/graph.py` — Imported `compute_hash`, added to `tools=[...]`, updated inline `BASE_PROMPT` to reference it
- `current/prompt.txt` — Replaced full graph.py content with clean prompt-only text; mentions `compute_hash` as preferred for file hashes
