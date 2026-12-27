# 四萬詞庫資料檔

請把經授權、完成繁體中文校訂的詞彙資料放在本資料夾，檔名固定為 `vocabulary-40000.json`。網站會在啟動時讀取此檔，最多載入 40,000 筆。

JSON 可為陣列，或 `{ "words": [...] }`。每筆物件格式：

```json
{"ja":"学校","kana":"がっこう","romaji":"gakkou","zh":"學校","level":"N5","pos":"名詞","exampleJa":"学校へ行きます。","exampleZh":"我去學校。","exampleSentenceId":"123456","exampleTranslationSource":"tatoeba_direct","exampleTranslationStatus":"direct"}
```

`ja` 與 `zh` 必填；`exampleJa`、`exampleZh` 為選填，建議成對提供。`exampleSentenceId`、`exampleTranslationSource`、`exampleTranslationStatus` 用於例句署名和翻譯來源標記。`level` 可填 N5/N4/N3/N2/N1 或「未分級」。網站會在詞典搜尋及學習卡片顯示例句，並提供日文例句語音播放。若沒有可核實且可合法使用的例句或翻譯，請留空，不要杜撰或把其他語言的翻譯當作繁體中文翻譯。

也支援陣列格式：`[日文, 繁體中文釋義, 日文例句, JLPT, 假名, 羅馬拼音, 詞性, 繁體中文例句翻譯]`。

目前收錄的 40,000 筆 Tomoshi 詞條原本沒有例句欄位；Tomoshi 開放資料庫不包含這些例句。已配對的例句來自 OpenJLPT／Oboe-Japanese 彙整的 Tatoeba 資料，繁體中文由原中文譯文或英文轉接／機器翻譯再轉換字形而來。示範詞彙的例句僅作介面示範，不能視為 Tomoshi 提供。請在 `DATA-LICENSES.md` 保留來源與授權。

要重新產生詞庫，可下載 [OpenJLPT 資料包](https://github.com/evanclan/OpenJLPT/releases/download/v0.3.0/openjlpt-data.zip) 和 [Oboe-Japanese 中文翻譯 JSONL](https://raw.githubusercontent.com/RicardoZh4346/Oboe-Japanese/e1112d6b3fc272fe456343270a5bc347e08efbca/Scripts/JLPTData/example-translations-zh.jsonl)，安裝 OpenCC 後執行：

```sh
python scripts/enrich-vocabulary-examples.py \
  --openjlpt-zip /path/to/openjlpt-data.zip \
  --translations /path/to/example-translations-zh.jsonl
```

此步驟會更新 `data/vocabulary-40000.json`；程式會核對 Tatoeba 句子 ID 與日文原句，並用 OpenCC `s2twp` 轉成繁體中文。
