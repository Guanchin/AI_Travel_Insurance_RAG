import pickle
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parent.parent

VECTOR_DB_DIR = BASE_DIR / "data" / "vector_db"
INDEX_PATH = VECTOR_DB_DIR / "faiss.index"
METADATA_PATH = VECTOR_DB_DIR / "metadata.pkl"


def load_vector_db():
    if not INDEX_PATH.exists():
        raise FileNotFoundError("找不到 faiss.index，請先執行 build_vector_db.py")

    if not METADATA_PATH.exists():
        raise FileNotFoundError("找不到 metadata.pkl，請先執行 build_vector_db.py")

    index = faiss.read_index(str(INDEX_PATH))

    with open(METADATA_PATH, "rb") as f:
        metadata = pickle.load(f)

    return index, metadata


def search(query, top_k=3):
    print("正在載入向量資料庫...")
    index, metadata = load_vector_db()

    print("正在載入 Embedding 模型...")
    model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

    print("正在搜尋最相關條款...")
    query_embedding = model.encode([query], convert_to_numpy=True)
    query_embedding = np.array(query_embedding).astype("float32")

    distances, indices = index.search(query_embedding, top_k)

    print("\n==============================")
    print(f"問題：{query}")
    print("==============================\n")

    for rank, idx in enumerate(indices[0], start=1):
        item = metadata[idx]

        print(f"【第 {rank} 筆結果】")
        print(f"來源檔案：{item['source_file']}")
        print(f"Chunk ID：{item['id']}")
        print(f"相似距離：{distances[0][rank - 1]}")
        print("內容：")
        print(item["text"])
        print("\n------------------------------\n")


def main():
    print("=== AI 旅平險文件檢索測試 ===")
    print("輸入 q 可以離開程式")

    while True:
        query = input("\n請輸入問題：")

        if query.lower() == "q":
            print("程式結束")
            break

        if query.strip() == "":
            print("請輸入問題，不要空白。")
            continue

        search(query, top_k=3)


if __name__ == "__main__":
    main()