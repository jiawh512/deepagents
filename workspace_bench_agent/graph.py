"""Agent graph setup for workspace-bench tasks."""
import logging
import os

from dotenv import load_dotenv

load_dotenv()

from deepagents import create_deep_agent
from langchain_openai import ChatOpenAI

from workspace_bench_agent.tools import parse_pdf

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

## Important

- You can install Python packages via `execute("pip install <package>")` if needed.
- Work only within the current directory and its subdirectories.
- Be thorough and accurate in your analysis.
- For duplicate detection, use file hashes (md5/sha256) for accuracy.

## File Type Handling (CRITICAL)

DO NOT use `read_file` on binary files such as PDFs, images, Word docs (.doc/.docx), Excel (.xls/.xlsx), or PowerPoint (.ppt/.pptx). These files cannot be read as text and will cause errors.

Instead, use the appropriate tool or script:

- **PDFs** — Use the `parse_pdf` tool (preferred). Example: `parse_pdf(path="paper.pdf", max_pages=10)`
- **Word/Excel/PowerPoint** — `execute("pip install python-docx openpyxl python-pptx && python -c '...'")`
- **Images** — `execute("pip install Pillow && python -c 'from PIL import Image; ...'")`
- **File hashes / duplicates** — `execute("python -c 'import hashlib; ...'")`

Always extract the text or metadata you need via Python, then analyze that extracted text.
"""


def build_agent(model: str = "deepseek-v4-flash"):
    """Build and return the agent for workspace-bench tasks.

    The work directory is read from WB_TASK_WORK_DIR env var, falling back to cwd.
    """
    work_dir = os.environ.get("WB_TASK_WORK_DIR", os.getcwd())
    logger.info(f"Building agent with work_dir: {work_dir}")

    backend = None
    try:
        from deepagents.backends import LocalShellBackend

        backend = LocalShellBackend(
            root_dir=work_dir,
            virtual_mode=True,
            inherit_env=True,
            timeout=120,
        )
    except ImportError:
        logger.warning("LocalShellBackend not available, falling back to default backend")

    llm = ChatOpenAI(
        model=model,
        api_key=os.getenv("OPENAI_API_KEY"),
        base_url=os.getenv("OPENAI_API_BASE", "https://api.deepseek.com"),
        extra_body={"thinking": {"type": "disabled"}},
    )

    return create_deep_agent(
        model=llm,
        backend=backend,
        system_prompt=BASE_PROMPT,
        tools=[parse_pdf],
    )
