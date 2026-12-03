"""第 3 步：文本块 → 向量，存入 Chroma。"""

import os
from pathlib import Path

import chromadb
from openai import OpenAI

from chunking import chunk_text, extract_pages

DATA_DIR = Path("data")
DB_DIR = "chroma_db"
COLLECTION_NAME = "datasheets"

EMBED_MODEL = "BAAI/bge-m3"
CHUNK_SIZE = 500
OVERLAP = 50
BATCH = 32

api_key = os.getenv("SILICONFLOW_API_KEY")
if not api_key:
    raise SystemExit('请先设置 $env:SILICONFLOW_API_KEY="sk-..."')

llm = OpenAI(api_key=api_key, base_url="https://api.siliconflow.cn/v1")
chroma = chromadb.PersistentClient(path=DB_DIR)


def embed(texts: list[str]) -> list[list[float]]:
    """调用 embedding 模型，把一批文本变成向量。"""
    resp = llm.embeddings.create(model=EMBED_MODEL, input=texts)
    return [d.embedding for d in resp.data]


def main():
    # 重建 collection，避免重复入库
    try:
        chroma.delete_collection(COLLECTION_NAME)
    except Exception:
        pass
    collection = chroma.create_collection(
    COLLECTION_NAME,
    metadata={"hnsw:space": "cosine"},
)

    ids, docs, metas = [], [], []

    for pdf_path in sorted(DATA_DIR.glob("*.pdf")):
        pages = extract_pages(pdf_path)
        print(f"{pdf_path.name}: {len(pages)} 页")

        for page_no, text in pages:
            for i, chunk in enumerate(chunk_text(text, CHUNK_SIZE, OVERLAP)):
                ids.append(f"{pdf_path.stem}-p{page_no}-c{i}")
                docs.append(chunk)
                metas.append({"source": pdf_path.name, "page": page_no})

    print(f"共 {len(ids)} 块，开始向量化...")

    vectors = []
    for start in range(0, len(ids), BATCH):
        vectors.extend(embed(docs[start:start + BATCH]))
        print(f"  {min(start + BATCH, len(ids))}/{len(ids)}")

    collection.add(
        ids=ids, documents=docs, metadatas=metas, embeddings=vectors
    )
    print(f"入库完成，共 {collection.count()} 条")


if __name__ == "__main__":
    main()