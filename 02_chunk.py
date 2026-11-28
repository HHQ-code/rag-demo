"""第 2 步：把长文本切成小块。

用法：
    python 02_chunk.py              # 默认读 STM32.pdf
    python 02_chunk.py ESP32.pdf
"""

import sys
from pathlib import Path

from pypdf import PdfReader

DATA_DIR = Path("data")

CHUNK_SIZE = 500
OVERLAP = 50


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


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "STM32.pdf"
    pdf_path = DATA_DIR / filename

    if not pdf_path.exists():
        raise SystemExit(f"找不到 {pdf_path}")

    pages = extract_pages(pdf_path)
    print(f"{pdf_path.name}: {len(pages)} 页有文字")

    total = sum(len(chunk_text(t, CHUNK_SIZE, OVERLAP)) for _, t in pages)
    print(f"每块 {CHUNK_SIZE} 字符，重叠 {OVERLAP}")
    print(f"共 {total} 块，平均每页 {total / len(pages):.1f} 块")

    print("\n" + "=" * 70)
    for idx, chunk in enumerate(chunk_text(pages[0][1], CHUNK_SIZE, OVERLAP)[:2]):
        print(f"\n--- 第 {idx + 1} 块（{len(chunk)} 字符）---")
        print(chunk)


if __name__ == "__main__":
    main()