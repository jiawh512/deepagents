# Proposal

- Summary: The harness was failing on all train cases with `AttributeError: 'Stream' object has no attribute 'model_dump'`. This occurs because `ChatOpenAI` was initialized with `stream=True`, causing the OpenAI client to return a streaming response object that `langchain_openai` cannot process in non-streaming invoke mode.
- Why this should help: Setting `stream=False` on `ChatOpenAI` ensures the model returns a standard response object with `model_dump()`, which is what the LangChain/LangGraph pipeline expects during `agent.invoke()`. This is a general fix that resolves the fundamental incompatibility between streaming mode and the synchronous invoke path used by the eval harness.
- Surfaces changed: `current/graph.py` — changed `stream=True` to `stream=False` in the `ChatOpenAI` constructor.
