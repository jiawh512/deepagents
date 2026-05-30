"""Simplified AI judge for workspace-bench rubrics using OpenAI-compatible API."""

import json
import os
from pathlib import Path
from typing import Any

Json = Any


def run_judge(
    *,
    task_dir: Path,
    metadata: dict,
    output_files: list[str],
    api_key: str | None = None,
    base_url: str | None = None,
    model: str | None = None,
) -> dict[str, Json]:
    """Run AI judge on workspace-bench rubrics.

    Uses an OpenAI-compatible API (e.g., Moonshot) to evaluate each rubric.
    """
    api_key = api_key or os.environ.get("JUDGE_API_KEY")
    base_url = base_url or os.environ.get("JUDGE_BASE_URL", "https://api.deepseek.com")
    model = model or os.environ.get("JUDGE_MODEL", "deepseek-chat")

    if not api_key:
        raise ValueError("JUDGE_API_KEY not provided")

    try:
        import openai
    except ImportError as exc:
        raise ImportError("openai package required for judge") from exc

    client = openai.OpenAI(api_key=api_key, base_url=base_url)

    rubrics = metadata.get("rubrics", [])
    task_desc = metadata.get("task", "")

    # Collect output file contents/excerpts
    output_excerpts = []
    for f in output_files:
        p = Path(f)
        if not p.exists():
            output_excerpts.append(f"{p.name}: FILE NOT FOUND")
            continue
        if p.stat().st_size == 0:
            output_excerpts.append(f"{p.name}: EMPTY FILE")
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
            excerpt = text[:1500] if len(text) > 1500 else text
            output_excerpts.append(f"--- {p.name} ---\n{excerpt}")
        except Exception:
            output_excerpts.append(f"{p.name}: BINARY FILE ({p.stat().st_size} bytes)")

    output_section = "\n\n".join(output_excerpts) if output_excerpts else "NO OUTPUT FILES FOUND"

    # Build evaluation prompt
    rubric_list_text = "\n".join(f"{i+1}. {r}" for i, r in enumerate(rubrics))

    system_prompt = (
        "你是一个严格的任务评测员（agent-as-a-judge）。"
        "你的职责是根据给定的 rubrics，逐条评估任务输出是否符合要求。"
        "请基于输出文件的内容进行客观判断，不要臆测。"
    )

    user_prompt = f"""## 任务描述

{task_desc}

## 输出文件内容

{output_section}

## Rubrics（评测标准）

{rubric_list_text}

## 要求

请对每一条 rubric 进行评估，返回严格的 JSON 格式：

{{
  "rubrics": [
    {{
      "rubric": "原文",
      "passed": true/false,
      "evidence": "简短的判断依据"
    }},
    ...
  ],
  "summary": {{
    "total": {len(rubrics)},
    "passed": 通过的条数,
    "failed": 未通过的条数
  }}
}}

注意：
- passed 只能是 true 或 false，不要写 "partial"
- evidence 要简洁，引用输出文件中的具体证据
- 如果输出文件不存在，对应的 rubric 直接判 false
"""

    # Retry with exponential backoff for transient network errors
    last_exc = None
    for attempt in range(3):
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
            )
            raw = response.choices[0].message.content or "{}"
            break
        except Exception as exc:
            last_exc = exc
            if attempt < 2:
                import time
                time.sleep(2 * (attempt + 1))
    else:
        raise last_exc

    # Try to parse JSON from response
    result = _extract_json(raw)
    if result is None:
        raise ValueError(f"Judge returned non-JSON: {raw[:500]}")

    # Ensure structure
    if "rubrics" not in result:
        result["rubrics"] = []
    if "summary" not in result:
        passed = sum(1 for r in result.get("rubrics", []) if r.get("passed"))
        result["summary"] = {
            "total": len(rubrics),
            "passed": passed,
            "failed": len(rubrics) - passed,
        }

    return result


def _extract_json(text: str) -> dict | None:
    """Extract JSON object from text that may contain markdown fences."""
    import re

    # Try fenced code block
    m = re.search(r"```json\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass

    # Try plain code block
    m = re.search(r"```\s*([\s\S]*?)```", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass

    # Try first curly-brace object
    m = re.search(r"(\{[\s\S]*\})", text)
    if m:
        try:
            return json.loads(m.group(1).strip())
        except json.JSONDecodeError:
            pass

    # Try entire text
    try:
        return json.loads(text.strip())
    except json.JSONDecodeError:
        return None
