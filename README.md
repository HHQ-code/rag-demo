# RAG Demo

基于芯片手册（datasheet）的检索增强问答系统。

不依赖现成的 RAG 框架，从 PDF 解析开始逐步搭建：解析 → 分块 → 向量化 → 检索 → 生成 → 评估。

## 数据

PDF 原文件不入库，运行前请自行下载芯片手册放到 `data/` 目录。
## 目录

- `01_read_pdf.py` — 提取 PDF 文字，检查解析质量
- `02_chunk.py` — 文本分块，支持指定大小与重叠

## 运行

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install pypdf

python 01_read_pdf.py               # 默认读 STM32.pdf
python 01_read_pdf.py ESP32.pdf     # 读指定文件
```

## 进度

- [x] PDF 文字提取
- [x] 分块（chunking）
- [ ] 向量化与检索
- [ ] 接入生成
- [ ] 评估