# 詞庫來源與授權注意事項

本專案的 40,000 筆詞條來自 Tomoshi 開放資料層：JMdict 衍生詞條及繁體中文釋義。上游 README 說明約 217,000 詞條及繁體中文 gloss，常用約 41,000 詞條經逐義校訂。多數資料為 CC BY-SA 4.0，需署名 EDRDG 與 Tomoshi (Y1Z)，衍生資料須遵守相同或相容的 ShareAlike 條款。

JLPT 標籤是社群估計，非 JLPT 官方詞彙清單。Tomoshi 開放資料庫不包含例句；本專案的 40,000 筆詞條因此沒有例句欄位。網站內建的少量示範例句只用於介面示範，不是 Tomoshi 資料。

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

網站可顯示詞條自帶的 `exampleJa` 日文例句及 `exampleZh` 繁體中文翻譯，並提供例句語音播放。匯入其他來源的例句前，須確認可再散布及翻譯的授權，並記錄每批資料的來源、授權和署名；不可將外部或自行撰寫的例句歸於 Tomoshi。

## Tatoeba 例句與繁體中文翻譯

- 例句資料：Tatoeba 日文詞形索引 `jpn_indices` 用於比對詞條；Tatoeba 句子 ID 與 Oboe-Japanese 的翻譯資料用於取得可核實的日文句子／中文譯文配對。每筆保留 `exampleSentenceId`，連到 Tatoeba 句子與貢獻者頁面。
- Tatoeba 句子授權：CC BY 2.0 FR；署名 Tatoeba contributors，並保留句子 ID／來源連結。
- 配對與翻譯整理：Oboe-Japanese，由 RicardoZh4346 維護；`Scripts/JLPTData/example-translations-zh.jsonl`，資料版本 `2026-09-21`，來源提交 `e1112d6b3fc272fe456343270a5bc347e08efbca`。此衍生資料以 CC BY-SA 4.0 發布，需署名並採相同方式分享。
- 衍生詞條／譯文資料：OpenJLPT by evanclan 與 Oboe-Japanese，依各自 CC BY-SA 4.0 聲明署名並遵守相同方式分享。
- 翻譯來源保留在 `exampleTranslationSource` 和 `exampleTranslationStatus`：包括 Tatoeba 直接中譯、Tatoeba 英文轉接中譯、人工審校，以及 Helsinki-NLP OPUS-MT 英翻中機器翻譯。機器翻譯未經逐句人工校對，網站會明確標示。
- 繁體字轉換：使用 OpenCC `s2twp` 將來源簡體中文轉為繁體中文；此為字形／用語轉換，不代表另行人工校訂。
- 模型資訊：英文轉中文翻譯使用 Helsinki-NLP `opus-mt-en-zh`，Apache-2.0；來源版本與模型雜湊記錄於 Oboe-Japanese 翻譯資料 metadata。
- 翻譯資料檔 SHA-256：`b175ead4fda3e611776a07b9961b3d926a2e1a7e14c9e4d71b49d091506dc23f`。

本詞庫的衍生資料遵守 CC BY-SA 4.0；再散布時需保留上述署名與授權。來源不是 Tomoshi，且機器翻譯內容可能有誤。

目前詞庫有 7,853 筆含例句詞條；覆蓋率受可核實的句子配對與詞形索引範圍限制，未匹配的詞條刻意保留空白。
