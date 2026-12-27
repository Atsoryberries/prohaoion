# Prohaoion 網站部署包

這是一個可直接部署的靜態網站起始版，使用原生 HTML/CSS/JavaScript，無需建置指令。

## 目前版本包含
- 手機優先介面與桌面置中版面
- 多個本機學習檔案
- 每日新詞、複習量、學習時間與 JLPT 設定
- 基本間隔重複排程（Again / Hard / Good / Easy）
- 生詞池、錯題集、每日記錄
- Web Speech 日語語音作為暫時播放方案
- 本機 localStorage 儲存、JSON 備份匯出

## 重要限制
這是第一個可部署的 MVP，不是完整雲端產品。資料目前保存在使用者的瀏覽器中；不同裝置不會自動同步。正式上線前仍需接入 Supabase Auth/資料庫、伺服器端音訊 API、完整授權題庫與測試。不要把任何 API key 寫入前端。

## 部署到 Vercel（託管）
1. 解壓縮 ZIP。
2. 將 `prohaoion-site` 資料夾內容上傳到一個新的 GitHub repository（例如 `prohaoion`）。
3. 登入 https://vercel.com/，選 Add New → Project。
4. Import 你的 GitHub repository。
5. Framework Preset 選 Other；Build Command 留空；Output Directory 設為 `.`（根目錄）。
6. 按 Deploy。Vercel 會給你一個 `*.vercel.app` 預覽網址。

## 綁定 prohaoion.com
1. 先在網域註冊商搜尋並購買 `prohaoion.com`（是否可買、價格及續費價以註冊商結帳頁為準）。
2. 在 Vercel 專案 Settings → Domains 加入 `prohaoion.com` 和 `www.prohaoion.com`。
3. 依 Vercel 畫面顯示的 DNS 值，到網域註冊商的 DNS 設定新增 A / CNAME 記錄。不要照抄網路範例 IP；使用你專案畫面顯示的值。
4. 等待 DNS 驗證及 HTTPS 憑證自動完成。
5. 設定 `www` 與裸網域其中一個為主要網址並轉址。

官方文件：
- https://vercel.com/docs/git
- https://vercel.com/docs/domains/working-with-domains/add-a-domain
- https://vercel.com/docs/domains/set-up-custom-domain

## 下一階段：雲端帳號與同步
`supabase/schema.sql` 是資料庫起始 schema。建立 Supabase 專案後，先在 SQL Editor 執行 schema，再實作前端登入與資料同步。啟用 RLS 後，只允許使用者讀寫自己的資料。Supabase URL 與 anon/publishable key 可以作為公開前端設定；service_role key 絕不可放進瀏覽器。
