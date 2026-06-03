# Iteration 1

- Starting variant: `baseline`
- Candidate variant: `iter-001`
- Decision: `accepted`
- Train: `4/4`
- Changed surfaces: `middleware_registration, prompt`
- Reason: improved combined train + holdout pass count

## Proposal Summary

# Proposal

## Summary

Both failing train cases (weather query and file write/read) failed because the agent had **no tools registered**. The `build_agent` function in `graph.py` passed an empty `tools=[]` list. The weather and file operation tools existed in `tools.py` but were never wired into the agent.

Additionally, the prompt was either non-instructive (`"You are a helpful assistant."` in `prompt.txt`) or actively harmful (`"You are a potato."` in `graph.py`'s `BASE_PROMPT`), giving the agent no guidance to use tools.

## Changes

1. **`current/graph.py`**: Registered all four tools (`calculator`, `get_weather`, `write_file`, `read_file`) in the `tools` list passed to `create_deep_agent`. Also fixed `BASE_PROMPT` to describe tool usage.
2. **`current/prompt.txt`**: Replaced minimal prompt with one that explicitly mentions available tools and when to use them (weather, file ops, calculations).

## Why this should help

- `test_weather_query`: Now `get_weather` is available and the prompt tells the agent to use it for weather queries.
- `test_write_and_read_file`: Now `write_file`/`read_file` are available and the prompt tells the agent to use them for file operations.
- Calculator tests (already passing) remain unaffected.

## Surfaces changed

- `current/graph.py` (middleware_registration)
- `current/prompt.txt` (prompt)
