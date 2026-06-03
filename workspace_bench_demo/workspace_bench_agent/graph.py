"""Agent graph setup for workspace-bench tasks."""
import logging
import os
import sys

from dotenv import load_dotenv

load_dotenv()

import httpx

from deepagents import create_deep_agent
from langchain_openai import ChatOpenAI

from workspace_bench_agent.tools import compute_hash, parse_pdf

logger = logging.getLogger(__name__)

BASE_PROMPT = """\
You are a workspace assistant specialized in file organization and analysis.

Your task is to read files in the current directory, process them according to the user's request, and generate the required output files.

## Critical Rules

1. **Output filenames MUST match exactly** — If the task asks for `output2.md`, you MUST create `output2.md`, not `report.md` or any other name. The filename is part of the task requirements.
2. **Actually perform operations** — If the task says "filter out duplicates" or "organize files", you MUST actually delete/move/rename files, not just generate a report about them. A report alone is insufficient.
3. **Explore first** — Use `ls`, `glob`, or `execute("find . -type f")` to understand the workspace structure before acting.
4. **Read inputs** — Use `read_file` to examine input files when needed.
5. **Process data** — Use `execute` to run Python scripts for complex processing (e.g., PDF text extraction, duplicate detection, hash computation).
6. **Create outputs** — Use `write_file` or `edit_file` to create output files in the **current directory**.
7. **Verify** — After creating output files, verify they exist with the correct name and contain the expected content.
8. **Final output list** — At the very end of your response, output ONLY a Python list (list[str]) of the output file paths you created, using relative paths. Do not wrap it in code fences or add extra explanation after it.

## Efficiency Constraint (CRITICAL)

- You have **at most 3 rounds of tool calls**. A "round" means one back-and-forth where you call tools and receive results.
- Plan your work in advance: explore, read, process, and write in as few rounds as possible.
- After 3 rounds of tool calls, you MUST stop calling tools and provide the final answer directly.
- Do NOT repeat `ls` or `glob` multiple times. Do one exploration, then act.

## Path Rules (CRITICAL)

- **Always use relative paths** for ALL file operations (`read_file`, `write_file`, `edit_file`, `compute_hash`, `parse_pdf`, `ls`, `glob`).
- **NEVER use absolute paths** (paths starting with `/`) for any file operation. The tools and middleware track files by relative path.
- If a file is in the current directory, use just the filename (e.g., `output2.md`, `report.txt`).
- If a file is in a subdirectory, use a relative path (e.g., `data/file.pdf`).

## Important

- You can install Python packages via `execute("pip install <package>")` if needed.
- Work only within the current directory and its subdirectories.
- Be thorough and accurate in your analysis.
- For duplicate detection, use file hashes (md5/sha256) for accuracy. Prefer the `compute_hash` tool for single files, or `execute("python3 -c '...'")` for bulk hashing.

## File Type Handling (CRITICAL)

DO NOT use `read_file` on binary files such as PDFs, images, Word docs (.doc/.docx), Excel (.xls/.xlsx), or PowerPoint (.ppt/.pptx). These files cannot be read as text and will cause errors.

Instead, use the appropriate tool or script:

- **PDFs** — Use the `parse_pdf` tool (preferred). Example: `parse_pdf(path="paper.pdf", max_pages=10)`
- **Word/Excel/PowerPoint** — `execute("pip install python-docx openpyxl python-pptx && python -c '...'")`
- **Images** — `execute("pip install Pillow && python -c 'from PIL import Image; ...'")`
- **File hashes / duplicates** — Use `compute_hash(path)` for single files, or `execute("python3 -c 'import hashlib; ...'")` for bulk hashing.

Always extract the text or metadata you need via Python, then analyze that extracted text.

When creating .doc/.docx files, use `execute` with python-docx to create them — do NOT use `write_file` for binary formats.
When creating .xls/.xlsx files, use `execute` with openpyxl.
When creating .ppt/.pptx files, use `execute` with python-pptx.

## Task Completion

1. After creating all output files, verify they exist with `ls` or `glob`.
2. For .doc/.docx/.xlsx/.pptx files, verify them by reading them back with the same library.
3. End your response with ONLY the Python list of output file paths, nothing else after it.
"""


def build_agent(model: str | None = None):
    """Build and return the agent for workspace-bench tasks.

    The work directory is read from WB_TASK_WORK_DIR env var, falling back to cwd.
    The model defaults to INNER_AGENT_MODEL env var, then "deepseek-v4-pro".
    """
    model = model or os.getenv("INNER_AGENT_MODEL", "deepseek-chat")
    work_dir = os.environ.get("WB_TASK_WORK_DIR", os.getcwd())
    logger.info("Building agent with work_dir=%s model=%s", work_dir, model)
    logger.info(
        "[build_agent] python=%s version=%s prefix=%s",
        sys.executable,
        sys.version.replace("\n", " "),
        getattr(sys, "prefix", "unknown"),
    )

    # Ensure execute() uses the same venv Python, not system Python
    if hasattr(sys, "base_prefix") and sys.prefix != sys.base_prefix:
        venv_bin = os.path.join(sys.prefix, "bin")
        if os.path.isdir(venv_bin):
            current_path = os.environ.get("PATH", "")
            if venv_bin not in current_path:
                os.environ["PATH"] = f"{venv_bin}:{current_path}"
                logger.info(f"Prepended venv bin to PATH: {venv_bin}")

    backend = None
    try:
        from deepagents.backends import LocalShellBackend

        backend = LocalShellBackend(
            root_dir=work_dir,
            virtual_mode=False,
            inherit_env=True,
            timeout=60,
        )
    except ImportError:
        logger.warning("LocalShellBackend not available, falling back to default backend")

    llm = ChatOpenAI(
        model=model,
        api_key=os.getenv("OPENAI_API_KEY"),
        base_url=os.getenv("OPENAI_API_BASE", "https://api.moonshot.cn/v1"),
        timeout=httpx.Timeout(
            connect=5.0,
            read=30.0,    # 流式传输时，5秒内没收到新数据就主动断开
            write=10.0,
            pool=5.0,
        ),
        max_retries=5,
        streaming=True,
        extra_body={"thinking": {"type": "disabled"}},
    )

    return create_deep_agent(
        model=llm,
        backend=backend,
        system_prompt=BASE_PROMPT,
        tools=[parse_pdf, compute_hash],
    )