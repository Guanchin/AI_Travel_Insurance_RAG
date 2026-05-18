# AI 旅平險專員：文件檢索系統

## 專案簡介
本專案建立一個基於 RAG 的旅平險文件檢索與問答系統，讓使用者能針對旅平險條款、理賠範圍、除外責任與班機延誤等問題進行查詢。

## 系統功能
- 上傳或讀取旅平險 PDF 文件
- PDF 文字解析與資料清理
- 文件 Chunking 分塊
- Embedding 向量化
- 向量資料庫檢索
- 根據檢索結果生成回答
- 顯示引用來源
- 與 NotebookLM 結果進行比較分析

## 使用技術
- Python
- LangChain 或 LlamaIndex
- FAISS / Chroma
- OpenAI API 或其他 LLM
- NotebookLM
- Google Colab / VS Code

## 系統流程
1. 資料收集
2. PDF 解析
3. 文字清理
4. 文件分塊
5. Embedding 建立
6. 向量資料庫儲存
7. 使用者提問
8. 相似度檢索
9. LLM 生成回答
10. 正確性驗證

## 測試問題與驗證結果
放上你們的測試表格。

## 結論
說明系統優點、限制與未來改進方向。