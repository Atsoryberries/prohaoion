# Prohaoion｜日語學習平台（可部署整合版）

## 已整合功能
- 現有粉色手機優先介面及原本學習功能。
- JLPT N5～N1 四類練習：文字詞彙、文法、閱讀、聽力。
- 單元練習、模擬測驗、答案解析、錯題重練、成績統計。
- 本機 localStorage 保存及 JSON 匯出備份。
- Supabase 電郵註冊／登入、雲端 JSON 學習狀態同步（需依下方步驟設定）。
- 語音：優先呼叫安全的 Vercel `/api/tts` 神經語音端點；未設定 API 時自動退回瀏覽器日語 SpeechSynthesis。

## 重要：題庫規模與版權
此版本包含 40 道原創 JLPT 風格示範題（五級各 8 題，涵蓋四類題型），用於完整驗證練習流程；**不是完整考試規模的 N5～N1 題庫，也不是官方歷屆題**。完整 JLPT 題庫需要持續編寫、日語教師校對、題目難度標註與授權確認。不可將此 40 題宣稱為完整題庫。

## 1. 設定 Supabase 雲端登入與同步
1. 建立 Supabase 專案： https://supabase.com/dashboard
2. 在 SQL Editor 執行 `supabase/cloud-sync.sql`。
3. 到 Project Settings → API，複製 Project URL 與 anon/publishable key。
4. 編輯根目錄 `config.js`，替換 `YOUR_PROJECT_ID` 與 `YOUR_SUPABASE_ANON_OR_PUBLISHABLE_KEY`。
5. Authentication → URL Configuration，將你的 Vercel 網址加入 Site URL 及 Redirect URLs，例如 `https://你的專案.vercel.app/**`。
6. 依需求決定是否啟用 Confirm email。若啟用，註冊後須先收信確認。
7. 部署後進入「我的」→「雲端帳號與同步」註冊／登入。登入時會載入該帳號的雲端資料；本機變更會延遲約 1.2 秒自動同步，也可按「立即同步」。

安全：前端只能使用 anon/publishable key；**絕不可把 service_role key 放進 config.js 或任何前端檔案**。RLS 限制每個帳號只能讀寫自己的狀態。這個 MVP 將整份學習狀態存在單一 JSON row，若日後用戶量大，建議拆分為標準化資料表。

## 2. 啟用神經語音（ElevenLabs，可選）
1. 建立 ElevenLabs 帳號並確認日語、多語模型與商用授權／費用符合需求。
2. 在 Vercel 專案 Settings → Environment Variables 加入：
   - `ELEVENLABS_API_KEY`：你的 API key
   - `ELEVENLABS_VOICE_ID`：選定日語聲線的 Voice ID
3. 確認 `api/tts.js` 已隨專案部署，重新部署 Vercel。
4. 在網站「我的」→「日語語音設定」測試。API 未設定或不可用時會退回裝置日語語音。

神經語音服務通常有免費額度／用量限制及可能的付費；費用依供應商當前方案而定。不要把 API key 寫進 `config.js`。

## 3. 部署到 Vercel
- 將 `prohaoion-site` 資料夾內的所有內容（包括 `api/`、`config.js`、`supabase/`）上傳到 GitHub repository 根目錄。
- Vercel Import 該 repository；Framework Preset 選 Other，Build Command 留空，Output Directory 設 `.`。
- 部署成功後測試題庫、註冊登入、跨裝置同步、語音。

## 4. 首次使用／資料安全
- 登入雲端前，先在舊裝置匯出 JSON 備份。
- 登入時若雲端已有狀態，會以雲端狀態載入目前裝置；若雲端沒有資料，會將目前本機狀態上傳。
- 不同裝置同時編輯時，這個簡化版採最後一次同步覆蓋；正式多人產品應增加版本控制／衝突合併。
- 使用 Vercel HTTPS 網址，勿以 file:// 直接開啟，否則登入與 API 路由不會正常運作。

## 目錄
- `index.html`：網站前端
- `config.js`：Supabase 公開設定（需自行填入）
- `api/tts.js`：Vercel 神經語音代理端點
- `supabase/cloud-sync.sql`：雲端同步資料表與 RLS
- `supabase/schema.sql`：早期詞彙資料 schema（非本次雲端 JSON 同步必需）


## 40,000 詞典整合（資料匯入就緒）

本版加入詞典搜尋、假名／羅馬拼音顯示、發音及加入生詞池功能，已收錄 40,000 筆繁體中文詞條。資料選取優先保留常用詞、JLPT 社群標籤詞彙及高頻詞；未有可靠 JLPT 標籤者標為「未分級」。

新詞學習會混合抽選漢字＋假名（如「食べる」）和假名書寫詞，避免只靠漢字猜中文；選擇題優先使用相同 JLPT 等級、詞性的近似詞義作干擾選項。

間隔複習採階段式 1／2／4／7／15／30／45／60／90／120／150／180 天排程：答對進到下一階段，完成半年（180 天）複習後標記掌握；答錯退回第一階段，並安排隔天再複習。掌握後仍會在 7、30、90 天抽檢，之後每 90 天抽檢；抽檢答錯會回到近期加強。開始新詞前會先清完所有到期複習；每日複習目標只作規劃參考，不會截斷到期詞。舊進度會自動遷移。

首頁及「詞彙」頁會顯示個人詞彙級別（共 30 級）、已掌握詞數、學習中、待複習及尚未學習的數量。級別按已掌握詞數計算，依 40,000 詞平均切分，每級約 1,333～1,334 詞。

學習模組另有日文鍵盤默寫與例句填空，輸入支援漢字、假名及詞條提供的羅馬音。填空卡顯示中文句意、日文挖空句及來源；答對後高亮完整句子的目標詞，並展開假名、羅馬音、詞性、中文釋義、發音和已提供的聲調資料，複習標籤會顯示下次複習時間。輸入錯誤可重試或查看答案。收藏狀態隨個人進度保存。句子組合題會打亂詞塊順序，答對後顯示句子成分拆解。詞庫沒有語料頻率排名，因此練習抽選暫以 JLPT N5／N4 詞彙作常用詞近似權重，不代表精確頻率；長期抽檢和句子填空會優先抽到錯題及這些級別的詞。例句題只使用詞條本身附有的例句。

### 匯入完整詞庫
1. 取得可合法再散布、完成繁體中文校訂的日語詞庫。
2. 依 `data/README.md` 格式整理成 `data/vocabulary-40000.json`。
3. 執行 `python scripts/validate-vocabulary.py` 檢查必填欄位、重複詞及級別。
4. 將 JSON 一併上傳 GitHub，Vercel 重新部署後即可載入。

未有可靠 JLPT 標籤的詞條請標為「未分級」。請保留 `DATA-LICENSES.md` 的來源與授權聲明。`config.js` 請沿用你自己的 Supabase 設定，不要用 ZIP 內的示範設定覆蓋。

### 詞條例句
詞庫支援選填的 `exampleJa` 與 `exampleZh`；詞典搜尋和學習卡片會顯示有提供的日文例句、繁體中文翻譯及例句播放按鈕。沒有例句的詞條會明確標示尚無資料。**目前 40,000 筆 Tomoshi 詞條沒有附例句**，不要把其他來源或自行編寫的句子標示為 Tomoshi 內容。新增例句時，請依 `DATA-LICENSES.md` 記錄來源與授權。

目前已為 7,853 筆詞條加入 Tatoeba 例句與繁體中文翻譯（約占詞庫 19.6%）；翻譯來源會明確標示為 Tatoeba 中譯、英文轉接譯文、人工審校或機器翻譯。中文資料由簡體轉為繁體，並保留 Tatoeba 句子 ID 供查核。這是另外整合的資料，不是 Tomoshi 原有內容；其餘詞條仍須有可核實的例句與譯文來源，不能自動杜撰。
