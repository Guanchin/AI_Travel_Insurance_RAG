import json
from pathlib import Path

# 專案根目錄
BASE_DIR = Path(__file__).resolve().parent.parent

# 清理後文字資料夾
CLEANED_DIR = BASE_DIR / "data" / "cleaned"

# chunk 輸出資料夾
CHUNKS_DIR = BASE_DIR / "data" / "chunks"

# 如果 chunks 資料夾不存在，就建立
CHUNKS_DIR.mkdir(parents=True, exist_ok=True)


def chunk_text(text, chunk_size=500, overlap=100):
    """
    將長文字切成多個 chunk。
    chunk_size：每個 chunk 大約幾個字
    overlap：每個 chunk 之間重疊多少字，避免條文被切斷後語意不完整
    """
    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]

        chunks.append(chunk)

        start = end - overlap

        if start < 0:
            start = 0

        if start >= text_length:
            break

    return chunks


def main():
    txt_files = list(CLEANED_DIR.glob("*.txt"))

    if not txt_files:
        print("找不到 cleaned txt 檔案，請先執行 clean_text.py")
        return

    all_chunks = []

    for txt_path in txt_files:
        print(f"正在分塊：{txt_path.name}")

        with open(txt_path, "r", encoding="utf-8") as f:
            text = f.read()

        chunks = chunk_text(text, chunk_size=500, overlap=100)

        for index, chunk in enumerate(chunks, start=1):
            chunk_data = {
                "id": f"{txt_path.stem}_chunk_{index}",
                "source_file": txt_path.name,
                "chunk_index": index,
                "text": chunk
            }

            all_chunks.append(chunk_data)

        print(f"{txt_path.name} 共產生 {len(chunks)} 個 chunks")

    output_path = CHUNKS_DIR / "chunks.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(all_chunks, f, ensure_ascii=False, indent=2)

    print(f"全部 chunk 已輸出到：{output_path}")
    print(f"總 chunk 數量：{len(all_chunks)}")


if __name__ == "__main__":
    main()