"""第 1 步：把 PDF 读成文字，看看质量如何。"""

from pathlib import Path

from pypdf import PdfReader

DATA_DIR = Path("data")

pdf_files = list(DATA_DIR.glob("*.pdf"))

if not pdf_files:
    raise SystemExit("data/ 目录里没有 PDF，先放几个进去")

for pdf_path in pdf_files[:1]:
    print(f"=== {pdf_path.name} ===")

    reader = PdfReader(pdf_path)
    print(f"总页数: {len(reader.pages)}")

    first_page = reader.pages[0]
    text = first_page.extract_text()

    print(f"第 1 页字符数: {len(text)}")
    print("-" * 60)
    print(text[:1500])