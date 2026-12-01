"""第 2 步：把长文本切成小块。

用法：
    python 02_chunk.py              # 默认读 ESP32.pdf
    python 02_chunk.py AFE78101.pdf
"""

import sys
from chunking import extract_pages,chunk_text
from pathlib import Path
import sys
DATA_DIR = Path("data")
CHUNK_SIZE = 500
OVERLAP = 50

def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else "ESP32.pdf"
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