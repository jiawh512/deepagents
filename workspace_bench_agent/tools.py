"""Custom tools for workspace-bench tasks."""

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

    from pathlib import Path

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
