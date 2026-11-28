# RAG Demo

基于芯片手册（datasheet）的检索增强问答系统。

## 数据

`data/` 下放了 3 份芯片手册：STM32、ESP32、AFE78101。

## 运行

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install pypdf
python 01_read_pdf.py