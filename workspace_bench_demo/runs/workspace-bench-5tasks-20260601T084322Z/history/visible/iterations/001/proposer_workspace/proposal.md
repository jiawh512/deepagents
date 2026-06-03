# Proposal

- Summary: Changed the default model from `deepseek-v4-pro` to `deepseek-chat` and added `timeout=120` and `max_retries=3` to the ChatOpenAI configuration. The baseline failures were all caused by API connection errors (`peer closed connection without sending complete message body (incomplete chunked read)`) when calling `deepseek-v4-pro`. Task 115 actually completed successfully (the agent produced correct output), but the judge also used the same failing model and could not score it.

- Why this should help: `deepseek-v4-pro` appears to be unavailable or unstable on the DeepSeek API endpoint, causing `openai.APIConnectionError` on every model call. Switching to `deepseek-chat` (DeepSeek-V3) should provide a stable alternative. Adding timeout and retry parameters makes the client more resilient to transient network issues.

- Surfaces changed:
  - `current/graph.py`: changed default model from `deepseek-v4-pro` to `deepseek-chat`; added `timeout=120` and `max_retries=3` to `ChatOpenAI`.
  - `current/prompt.txt`: same changes as `graph.py` (kept in sync since both files contain the same code).
