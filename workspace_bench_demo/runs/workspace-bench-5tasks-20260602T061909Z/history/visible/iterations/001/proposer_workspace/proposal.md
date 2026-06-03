# Proposal

- Summary: Increase LLM timeout from 60s to 120s and max_retries from 2 to 5 to handle transient API connection errors (`RemoteProtocolError` / `APIConnectionError`) that caused task 100 and 102 to fail.
- Why this should help: The failures were not logic errors but network-level server disconnects during model invocation. A longer timeout and more retries give the backend time to recover and complete the request, which is especially important for longer-running workspace-bench tasks.
- Surfaces changed: `current/graph.py` (LLM configuration in `build_agent`).
