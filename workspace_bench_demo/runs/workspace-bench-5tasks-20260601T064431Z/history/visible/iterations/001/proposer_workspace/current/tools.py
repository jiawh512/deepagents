"""Custom tools for workspace-bench tasks."""

import hashlib
import json
import os
from pathlib import Path
from typing import Optional

from langchain.tools import tool


@tool
def parse_pdf(path: str, max_pages: int = 20) -> str:
    """Extract text from a PDF file. Returns the text content.

    Use this instead of read_file for PDFs.

    Args:
        path: Path to the PDF file (relative to current directory).
        max_pages: Maximum pages to extract (default 20, to avoid token overflow).
    """
    try:
        import PyPDF2
    except ImportError:
        import subprocess

        subprocess.run(["pip", "install", "-q", "PyPDF2"], check=True)
        import PyPDF2

    p = Path(path)
    if not p.exists():
        return f"Error: File not found: {path}"

    try:
        reader = PyPDF2.PdfReader(str(p))
        total = len(reader.pages)
        pages_to_read = min(total, max_pages)
        texts = []
        for i in range(pages_to_read):
            page = reader.pages[i]
            texts.append(page.extract_text() or "")
        content = "\n".join(texts)
        if total > max_pages:
            content += f"\n\n[Truncated: {total - max_pages} more pages not shown]"
        return content
    except Exception as e:
        return f"Error parsing PDF: {e}"


@tool
def compute_file_hashes(pattern: str = "*") -> str:
    """Compute MD5 hashes for all files matching a glob pattern.

    Useful for duplicate detection. Returns a formatted summary with
    file names, sizes, and hash values, plus a duplicate analysis.

    Args:
        pattern: Glob pattern to match files (default: '*' for all files).
    """
    from collections import defaultdict

    files = sorted([f for f in os.listdir(".") if Path(f).match(pattern) and Path(f).is_file()])

    if not files:
        return f"No files matching pattern '{pattern}' found."

    results = []
    for f in files:
        size = os.path.getsize(f)
        with open(f, "rb") as fh:
            md5 = hashlib.md5(fh.read()).hexdigest()
        results.append({"file": f, "size": size, "md5": md5})

    by_md5 = defaultdict(list)
    for r in results:
        by_md5[r["md5"]].append(r)

    lines = [f"Total files scanned: {len(files)}", ""]
    for r in results:
        lines.append(f"{r['file']:60s} size={r['size']:>10,d}  md5={r['md5']}")

    lines.append("")
    lines.append("=== Duplicate Analysis ===")
    dupe_count = 0
    dupe_groups = 0
    for md5, group in by_md5.items():
        if len(group) > 1:
            dupe_groups += 1
            dupe_count += len(group) - 1
            lines.append(f"Duplicate group (md5={md5}):")
            for r in group:
                lines.append(f"  - {r['file']} (size={r['size']:,} bytes)")
            lines.append("")

    lines.append(f"Unique files (by content): {len(by_md5)}")
    lines.append(f"Duplicate files: {dupe_count}")
    lines.append(f"Duplicate groups: {dupe_groups}")

    return "\n".join(lines)


@tool
def get_task_metadata(work_dir: Optional[str] = None) -> str:
    """Read and return the task metadata from metadata.json in the working directory.

    This describes the task requirements, expected output files, rubrics,
    and input file manifest. Always call this early to understand the task.

    Args:
        work_dir: Working directory path. If None, uses current directory.
    """
    base = Path(work_dir) if work_dir else Path.cwd()
    meta_file = base / "metadata.json"

    if not meta_file.exists():
        return f"Error: metadata.json not found in {base}"

    try:
        data = json.loads(meta_file.read_text(encoding="utf-8"))
        lines = [
            f"Task ID: {data.get('absolute_id', data.get('id', 'unknown'))}",
            f"Persona: {data.get('persona', 'N/A')}",
            f"Task: {data.get('task', 'N/A')}",
            f"Difficulty: {data.get('task_diff', 'N/A')}",
            "",
            "Expected output files:",
        ]
        for of in data.get("output_files", []):
            lines.append(f"  - {of}")

        lines.append("")
        lines.append("Evaluation rubrics:")
        for i, rubric in enumerate(data.get("rubrics", [])):
            lines.append(f"  {i + 1}. {rubric}")

        lines.append("")
        lines.append("Input files available:")
        for dm in data.get("data_manifest", []):
            lines.append(f"  - {dm['filename']}")

        return "\n".join(lines)
    except Exception as e:
        return f"Error reading metadata.json: {e}"