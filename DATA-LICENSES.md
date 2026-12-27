# 詞庫來源與授權注意事項

本 ZIP 不包含 40,000 筆第三方字典資料本體。可研究的來源為 Tomoshi 開放資料層：JMdict 衍生詞條及繁體中文釋義，README 說明約 217,000 詞條及繁體中文 gloss，常用約 41,000 詞條經逐義校訂。多數資料為 CC BY-SA 4.0，需署名 EDRDG 與 Tomoshi (Y1Z)，衍生資料須遵守相同或相容的 ShareAlike 條款。

JLPT 標籤是社群估計，非 JLPT 官方詞彙清單。Tomoshi 開放資料不包含例句；請另行取得可再散布且有繁體中文翻譯的例句，否則先留空。

來源：https://github.com/tomoshi-app/tomoshi-dict-data 及 https://github.com/tomoshi-app/tomoshi-dict-data/releases

部署時請保留來源、授權聲明、修改說明及資料版本。

## 本詞庫匯出資料

- 匯出檔案：`data/vocabulary-40000.json`
- 字典來源：Tomoshi open data layer（JMdict 衍生詞條）
- 繁體中文來源：Tomoshi zh-TW layer（`zh_defs_zhtw`）
- JLPT：來自 Tomoshi `vocab_jlpt` 社群標籤（`waller`），不是官方 JLPT 詞彙清單
- 詞庫規模：40,000 筆不重複詞頭
- 授權：相關詞條與釋義依 Tomoshi 資料表的 CC BY-SA 4.0 條款散布；需保留署名與 ShareAlike 聲明
- 修改：為 Prohaoion JSON 格式重新整理欄位、假名及羅馬拼音；來源例句未收錄
