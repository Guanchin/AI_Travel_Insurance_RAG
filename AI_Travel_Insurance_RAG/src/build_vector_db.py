import json
import pickle
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# 專案根目錄
BASE_DIR = Path(__file__).resolve().parent.parent

# chunk 檔案位置
CHUNKS_PATH = BASE_DIR / "data" / "chunks" / "chunks.json"

# 向量資料庫輸出資料夾
VECTOR_DB_DIR = BASE_DIR / "data" / "vector_db"
VECTOR_DB_DIR.mkdir(parents=True, exist_ok=True)

# FAISS index 輸出位置
INDEX_PATH = VECTOR_DB_DIR / "faiss.index"

# chunk metadata 輸出位置
METADATA_PATH = VECTOR_DB_DIR / "metadata.pkl"


def main():
    if not CHUNKS_PATH.exists():
        print("找不到 chunks.json，請先執行 chunk_text.py")
        return

    print("正在讀取 chunks.json...")

    with open(CHUNKS_PATH, "r", encoding="utf-8") as f:
        chunks = json.load(f)

    texts = [item["text"] for item in chunks]

    print(f"總共有 {len(texts)} 個 chunks 需要向量化")

    print("正在載入 Embedding 模型...")
    model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

    print("正在將文字轉成向量，第一次執行會比較久...")
    embeddings = model.encode(
        texts,
        show_progress_bar=True,
        convert_to_numpy=True
    )

    # 轉成 float32，FAISS 需要這個格式
    embeddings = np.array(embeddings).astype("float32")

    # 建立 FAISS index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)

    print("正在建立向量資料庫...")
    index.add(embeddings)

    # 儲存 FAISS index
    faiss.write_index(index, str(INDEX_PATH))

    # 儲存 metadata，保留每個 chunk 的文字與來源
    with open(METADATA_PATH, "wb") as f:
        pickle.dump(chunks, f)

    print("向量資料庫建立完成！")
    print(f"FAISS index 已儲存到：{INDEX_PATH}")
    print(f"Metadata 已儲存到：{METADATA_PATH}")
    print(f"向量維度：{dimension}")
    print(f"資料筆數：{index.ntotal}")


if __name__ == "__main__":
    main()