import re
from pathlib import Path

# 專案根目錄
BASE_DIR = Path(__file__).resolve().parent.parent

# PDF 轉出的原始文字資料夾
PROCESSED_DIR = BASE_DIR / "data" / "processed"

# 清理後文字輸出資料夾
CLEANED_DIR = BASE_DIR / "data" / "cleaned"

# 如果 cleaned 資料夾不存在，就建立
CLEANED_DIR.mkdir(parents=True, exist_ok=True)


def clean_text(text):
    """
    清理 PDF 轉出來的文字內容
    """

    # 移除像「第 1 頁，共 20 頁」這類頁碼
    text = re.sub(r"第\s*\d+\s*頁\s*[，,]\s*共\s*\d+\s*頁", "", text)

    # 移除免費申訴電話這類重複資訊
    text = re.sub(r"免費申訴電話\s*\d{4}-\d{3}-\d{3}", "", text)

    # 移除網址
    text = re.sub(r"http[s]?://\S+", "", text)

    # 把多個空白整理成一個空白
    text = re.sub(r"[ \t]+", " ", text)

    # 把太多換行整理成最多兩行
    text = re.sub(r"\n{3,}", "\n\n", text)

    # 每一行去除前後空白
    lines = text.splitlines()
    lines = [line.strip() for line in lines if line.strip()]

    return "\n".join(lines)


def main():
    txt_files = list(PROCESSED_DIR.glob("*.txt"))

    if not txt_files:
        print("找不到 txt 檔案，請先執行 extract_pdf_text.py")
        return

    for txt_path in txt_files:
        print(f"正在清理：{txt_path.name}")

        with open(txt_path, "r", encoding="utf-8") as f:
            text = f.read()

        cleaned = clean_text(text)

        output_path = CLEANED_DIR / txt_path.name

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(cleaned)

        print(f"完成輸出：{output_path}")

    print("全部文字清理完成！")


if __name__ == "__main__":
    main()