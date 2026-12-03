"""第 4 步：用问题检索相关片段。

用法：
    python 04_search.py
    python 04_search.py "ESP32 的主频是多少"
"""

import os
import sys

import chromadb
from openai import OpenAI

DB_DIR = "chroma_db"
COLLECTION_NAME = "datasheets"
EMBED_MODEL = "BAAI/bge-m3"
TOP_K = 3

api_key = os.getenv("SILICONFLOW_API_KEY")
if not api_key:
    raise SystemExit('请先设置 $env:SILICONFLOW_API_KEY="sk-..."')

llm = OpenAI(api_key=api_key, base_url="https://api.siliconflow.cn/v1")
chroma = chromadb.PersistentClient(path=DB_DIR)
collection = chroma.get_collection(COLLECTION_NAME)


def search(query: str, k: int = TOP_K) -> dict:
    """把问题向量化，检索最相关的 k 个块。"""
    resp = llm.embeddings.create(model=EMBED_MODEL, input=[query])
    query_vec = resp.data[0].embedding

    return collection.query(
        query_embeddings=[query_vec],
        n_results=k,
    )


def main():
    query = sys.argv[1] if len(sys.argv) > 1 else "ESP32 的主频是多少"
    print(f"问题: {query}\n")

    result = search(query)

    for i in range(len(result["ids"][0])):
        doc = result["documents"][0][i]
        meta = result["metadatas"][0][i]
        dist = result["distances"][0][i]

        print(f"--- 结果 {i + 1} | 距离 {dist:.4f} | "
              f"{meta['source']} 第 {meta['page']} 页 ---")
        print(doc[:300].strip())
        print()


if __name__ == "__main__":
    main()