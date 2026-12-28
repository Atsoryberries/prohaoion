# 四萬詞庫資料檔

請把經授權、完成繁體中文校訂的詞彙資料放在本資料夾，檔名固定為 `vocabulary-40000.json`。網站會在啟動時讀取此檔，最多載入 40,000 筆。

JSON 可為陣列，或 `{ "words": [...] }`。每筆物件格式：

```json
{"ja":"学校","kana":"がっこう","romaji":"gakkou","zh":"學校","level":"N5","pos":"名詞","exampleJa":"学校へ行きます。","exampleZh":"我去學校。","exampleSentenceId":"123456","exampleTranslationSource":"tatoeba_direct","exampleTranslationStatus":"direct","pitchAccent":"0"}
```

`ja` 與 `zh` 必填；`exampleJa`、`exampleZh` 為選填，建議成對提供。`exampleSentenceId`、`exampleTranslationSource`、`exampleTranslationStatus` 用於例句署名和翻譯來源標記。`level` 可填 N5/N4/N3/N2/N1 或「未分級」。`pitchAccent`、`audioUrl` 為可選欄位：只在有可靠聲調資料或可合法使用的音檔網址時提供；未提供音檔網址時，網站使用日語語音播放。學習卡會顯示漢字、假名、羅馬音、詞性、中文釋義、例句和來源。若沒有可核實且可合法使用的例句或翻譯，請留空，不要杜撰或把其他語言的翻譯當作繁體中文翻譯。

也支援陣列格式：`[日文, 繁體中文釋義, 日文例句, JLPT, 假名, 羅馬拼音, 詞性, 繁體中文例句翻譯, 例句 ID, 翻譯來源, 翻譯狀態, 聲調, 音檔網址]`。

目前收錄的 40,000 筆 Tomoshi 詞條原本沒有例句欄位；Tomoshi 開放資料庫不包含這些例句。已配對的例句透過 Tatoeba 日文詞形索引和 Oboe-Japanese 的 Tatoeba 翻譯資料整理；繁體中文由原中文譯文或英文轉接／機器翻譯再轉換字形而來。程式會核對句子 ID 及日文原句，不符合者略過。示範詞彙的例句僅作介面示範，不能視為 Tomoshi 提供。請在 `DATA-LICENSES.md` 保留來源與授權。

要重新產生詞庫，從 Tatoeba 下載 `jpn_indices.tar.bz2`，並下載 [Oboe-Japanese 中文翻譯 JSONL](https://raw.githubusercontent.com/RicardoZh4346/Oboe-Japanese/e1112d6b3fc272fe456343270a5bc347e08efbca/Scripts/JLPTData/example-translations-zh.jsonl)，安裝 OpenCC 後執行：

```sh
python scripts/enrich-vocabulary-examples.py \
  --jpn-indices-tar /path/to/jpn_indices.tar.bz2 \
  --translations /path/to/example-translations-zh.jsonl
```

此步驟會更新 `data/vocabulary-40000.json`；程式以索引中的詞典形比對詞條，只採用句子 ID 和日文原句都能核對的配對，並用 OpenCC `s2twp` 轉成繁體中文。
