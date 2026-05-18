import fitz
from pathlib import Path

# 專案根目錄
BASE_DIR = Path(__file__).resolve().parent.parent

# 原始 PDF 資料夾
RAW_DIR = BASE_DIR / "data" / "raw"

# 處理後文字輸出資料夾
PROCESSED_DIR = BASE_DIR / "data" / "processed"

# 如果 processed 資料夾不存在，就自動建立
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def extract_text_from_pdf(pdf_path):
    """
    讀取單一 PDF，並將每一頁文字抽出來
    """
    doc = fitz.open(pdf_path)
    all_text = []

    for page_index, page in enumerate(doc, start=1):
        text = page.get_text()

        page_text = f"\n\n===== Page {page_index} =====\n\n{text}"
        all_text.append(page_text)

    doc.close()

    return "\n".join(all_text)


def main():
    pdf_files = list(RAW_DIR.glob("*.pdf"))

    if not pdf_files:
        print("找不到 PDF，請確認 data/raw 裡面有放 PDF 檔案。")
        return

    for pdf_path in pdf_files:
        print(f"正在處理：{pdf_path.name}")

        text = extract_text_from_pdf(pdf_path)

        output_filename = pdf_path.stem + ".txt"
        output_path = PROCESSED_DIR / output_filename

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"完成輸出：{output_path}")

    print("全部 PDF 轉文字完成！")


if __name__ == "__main__":
    main()