"""PDF 解析与文本分块的公共函数。"""

from pathlib import Path

from pypdf import PdfReader


def extract_pages(pdf_path: Path) -> list[tuple[int, str]]:
    """提取每页文字，返回 [(页码, 文本), ...]，跳过空页。"""
    reader = PdfReader(pdf_path)
    pages = []
    for i, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        if text.strip():
            pages.append((i + 1, text))
    return pages


def chunk_text(text: str, size: int, overlap: int) -> list[str]:
    """把文本切成 size 大小的块，相邻块重叠 overlap 个字符。"""
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        if end >= len(text):
            break
        start = end - overlap
    return chunks