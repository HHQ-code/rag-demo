# RAG Demo

基于芯片手册（datasheet）的检索增强问答系统。

不依赖现成的 RAG 框架，从 PDF 解析开始逐步搭建：解析 → 分块 → 向量化 → 检索 → 生成 → 评估。

## 数据

PDF 原文件不入库，运行前请自行下载芯片手册放到 `data/` 目录。

## 目录

- `chunking.py` — PDF 解析与文本分块的公共函数
- `01_read_pdf.py` — 提取 PDF 文字，检查解析质量
- `02_chunk.py` — 文本分块，支持指定大小与重叠
- `03_embed.py` — 调用 embedding 模型，把文本块向量化并存入 Chroma
- `04_search.py` — 把问题向量化，检索最相关的片段

## 安装

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

需要设置两个 API Key：

```powershell
$env:SILICONFLOW_API_KEY = "sk-..."    # 调 embedding 模型（硅基流动）
$env:LLM_API_KEY = "sk-..."            # 调对话模型（DeepSeek，后续步骤用）
```

## 使用

**① 检查 PDF 解析质量**

```powershell
python 01_read_pdf.py               # 默认读 ESP32.pdf
python 01_read_pdf.py AFE78101.pdf  # 读指定文件
```

**② 分块并查看统计**

```powershell
python 02_chunk.py
```

**③ 向量化并入库**

```powershell
python 03_embed.py
```

执行后生成本地向量库 `chroma_db/`（约 5 MB，已加入 `.gitignore`）。

**④ 检索相关片段**

```powershell
python 04_search.py
python 04_search.py "功耗是多少"
```

输出每个结果的余弦距离、来源文件和页码。

## 技术要点

- **解析**：`pypdf` 提取文字，跳过空白页；扫描件需 OCR（未支持）
- **分块**：固定长度滑动窗口，`chunk_size=500`、`overlap=50`，防止关键句被切断
- **向量化**：`BAAI/bge-m3`（1024 维，多语言），分 32 条一批调用硅基流动 API
- **存储**：Chroma 持久化向量库，`hnsw:space=cosine`，每条记录带 `source` / `page` 元数据
- **检索**：问题向量 → 余弦相似度 top-k，支持中文问题检索英文文档

## 进度

- [x] PDF 文字提取
- [x] 分块（chunking）
- [x] 向量化
- [x] 检索（相似度搜索）
- [ ] 接入生成
- [ ] 评估