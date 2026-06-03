"""Custom tools for workspace-bench tasks."""

import hashlib
from pathlib import Path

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
def compute_hash(path: str, algorithm: str = "md5") -> str:
    """Compute the hash of a file. Useful for duplicate detection and file integrity checks.

    Use this to identify duplicate files by comparing their hashes.

    Args:
        path: Path to the file (relative to current directory).
        algorithm: Hash algorithm to use. Supports 'md5', 'sha256', 'sha1'. Default 'md5'.
    """
    p = Path(path)
    if not p.exists():
        return f"Error: File not found: {path}"

    algorithm = algorithm.lower().replace("-", "")
    if algorithm not in ("md5", "sha256", "sha1"):
        return (
            f"Error: Unsupported algorithm '{algorithm}'. Use md5, sha256, or sha1."
        )

    try:
        h = hashlib.new(algorithm)
        with open(p, "rb") as f:
            # Read in chunks to handle large files
            for chunk in iter(lambda: f.read(65536), b""):
                h.update(chunk)
        hex_digest = h.hexdigest()
        size = p.stat().st_size
        return f"{algorithm}:{hex_digest}\nsize:{size}"
    except Exception as e:
        return f"Error computing hash: {e}"