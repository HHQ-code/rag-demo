"""第 1 步：把 PDF 读成文字，看看质量如何。

用法：
    python 01_read_pdf.py              # 默认读 ESP32.pdf
    python 01_read_pdf.py AFE78101.pdf    # 读指定文件
"""

import sys
from pathlib import Path

from pypdf import PdfReader

DATA_DIR = Path("data")

filename = sys.argv[1] if len(sys.argv) > 1 else "ESP32.pdf"
pdf_path = DATA_DIR / filename

if not pdf_path.exists():
    available = [p.name for p in DATA_DIR.glob("*.pdf")]
    raise SystemExit(f"找不到 {pdf_path}\n可用的文件：{available}")

print(f"=== {pdf_path.name} ===")
reader = PdfReader(pdf_path)

total = len(reader.pages)
print(f"总页数: {total}")

for page_no in [0, 4, 19]:
    if page_no >= total:
        continue
    text = reader.pages[page_no].extract_text() or ""
    print(f"\n{'─' * 60}")
    print(f"第 {page_no + 1} 页（{len(text)} 字符）")
    print(f"{'─' * 60}")
    print(text[:800])