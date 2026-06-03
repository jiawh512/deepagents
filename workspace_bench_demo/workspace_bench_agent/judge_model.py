"""Judge LLM instance — similar to inner agent's ChatOpenAI setup.

Provides a LangChain ChatOpenAI model for the judge (evaluator),
with the same robust connection config (timeout, retries) as the inner agent.
"""

import logging
import os
from typing import Any

import httpx
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

logger = logging.getLogger(__name__)
Json = Any

# ═══════════════════════════════════════════════════════════════
# 1. Build a Judge LLM instance (like build_agent() for inner)
# ═══════════════════════════════════════════════════════════════


def build_judge_llm(
    model: str | None = None,
    api_key: str | None = None,
    base_url: str | None = None,
    temperature: float = 0.0,
) -> ChatOpenAI:
    """Build and return a ChatOpenAI instance for judge (evaluator).

    Args:
        model: Model name. Defaults to JUDGE_MODEL env var, then "deepseek-chat".
        api_key: API key. Defaults to JUDGE_API_KEY env var.
        base_url: API base URL. Defaults to JUDGE_BASE_URL env var, then "https://api.deepseek.com".
        temperature: Sampling temperature. 0 for deterministic evaluation.

    Returns:
        A configured ChatOpenAI instance ready for judge.invoke().
    """
    model = model or os.environ.get("JUDGE_MODEL", "deepseek-chat")
    api_key = api_key or os.environ.get("JUDGE_API_KEY")
    base_url = base_url or os.environ.get("JUDGE_BASE_URL", "https://api.deepseek.com")

    if not api_key:
        raise ValueError(
            "JUDGE_API_KEY not provided. Set it via env var or pass api_key=..."
        )

    logger.info(f"Building judge LLM: model={model}, base_url={base_url}")

    return ChatOpenAI(
        model=model,
        api_key=api_key,
        base_url=base_url,
        timeout=httpx.Timeout(
            connect=5.0,
            read=60.0,      # Judge evaluates complex rubrics; give it more time
            write=10.0,
            pool=5.0,
        ),
        max_retries=5,
        streaming=False,   # Judge doesn't need streaming
        temperature=temperature,
        extra_body={"thinking": {"type": "disabled"}},
    )


# ═══════════════════════════════════════════════════════════════
# 2. Quick chat-completion helper (OpenAI-style interface)
# ═══════════════════════════════════════════════════════════════


def judge_chat_completion(
    messages: list[dict[str, Json]],
    model: str | None = None,
    api_key: str | None = None,
    base_url: str | None = None,
) -> tuple[dict[str, Json] | None, dict[str, Json] | None, str]:
    """Drop-in replacement for raw OpenAI chat completions.

    Converts OpenAI-style message dicts to LangChain messages, invokes the judge,
    and returns an OpenAI-compatible response tuple.

    Args:
        messages: List of {"role": "system|user", "content": "..."} dicts.
        model, api_key, base_url: Passed to build_judge_llm().

    Returns:
        (full_response_dict, usage_dict, assistant_content_str)
        On error: (None, None, error_message_str)
    """
    llm = build_judge_llm(model=model, api_key=api_key, base_url=base_url)

    lc_messages = []
    for m in messages:
        role = m.get("role", "")
        content = m.get("content", "")
        if role == "system":
            lc_messages.append(SystemMessage(content=content))
        else:
            lc_messages.append(HumanMessage(content=content))

    try:
        response = llm.invoke(lc_messages)
        content = str(response.content) if response.content else ""

        # OpenAI-compatible response shape
        full_response = {
            "choices": [
                {
                    "message": {"role": "assistant", "content": content},
                    "finish_reason": "stop",
                }
            ]
        }

        usage = {}
        if hasattr(response, "usage_metadata") and response.usage_metadata:
            um = response.usage_metadata
            usage = {
                "prompt_tokens": um.get("input_tokens", 0),
                "completion_tokens": um.get("output_tokens", 0),
                "total_tokens": um.get("total_tokens", 0),
            }

        return full_response, usage, content

    except Exception as exc:
        err_msg = f"Judge LLM error: {type(exc).__name__}: {exc}"
        logger.error(err_msg)
        return None, None, err_msg


# ═══════════════════════════════════════════════════════════════
# 3. Convenience: pre-built singleton-like judge instance
# ═══════════════════════════════════════════════════════════════

_judge_instance: ChatOpenAI | None = None


def get_judge() -> ChatOpenAI:
    """Return a cached judge LLM instance (builds once, reuses afterwards).

    Usage:
        from workspace_bench_agent.judge_model import get_judge
        judge = get_judge()
        resp = judge.invoke([HumanMessage(content="Evaluate this output.")])
    """
    global _judge_instance
    if _judge_instance is None:
        _judge_instance = build_judge_llm()
    return _judge_instance


def reset_judge() -> None:
    """Clear the cached judge instance so next get_judge() rebuilds it."""
    global _judge_instance
    _judge_instance = None


# ═══════════════════════════════════════════════════════════════
# Smoke test
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    import sys

    print("🔧 Judge LLM Smoke Test")
    print("=" * 40)

    try:
        judge = build_judge_llm()
        print(f"✅ Judge model created: {judge.model_name}")
        print(f"   base_url: {os.environ.get('JUDGE_BASE_URL', 'https://api.deepseek.com')}")
        print(f"   model:    {os.environ.get('JUDGE_MODEL', 'deepseek-chat')}")

        # Quick invoke test
        resp = judge.invoke([HumanMessage(content="Say 'judge is ready' only.")])
        print(f"\n📨 Response: {resp.content}")
        print("\n✅ Judge instance is working!")

    except ValueError as exc:
        print(f"❌ {exc}")
        print("\n💡 To test, set the environment variable:")
        print("   export JUDGE_API_KEY='your-api-key'")
        sys.exit(1)
    except Exception as exc:
        print(f"❌ Invocation failed: {type(exc).__name__}: {exc}")
        sys.exit(1)
