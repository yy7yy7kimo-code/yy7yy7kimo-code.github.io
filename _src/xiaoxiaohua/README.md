# 小小花網站產生程式

`python3 _src/xiaoxiaohua/build.py` 會重新產生 `xiaoxiaohua/` 裡的所有頁面、sitemap.xml、llms.txt。
新文章：在 build.py 的 `ARTICLES` 最前面加一筆（slug、date、title、desc、img、body），img 用 `xiaoxiaohua/images/` 裡已有的圖。
這個資料夾以底線開頭，GitHub Pages 不會發佈它。

SEO 相關（2026-11-25）：
- robots.txt 放在 repo 根目錄（網域根目錄才有效），build.py 不再產生。
- 改到全站版型或商品資料時，更新 build.py 的 `SITE_UPDATED`，sitemap 的 lastmod 才會跟著變。
- 文章內文第一次提到商品名稱會自動連到商品頁；文章底下會自動列出「文中提到的點心」和「延伸閱讀」。
- 文章可加 `updated="YYYY-MM-DD"`（改過內容時）和 `img_alt="..."`（封面圖說明）。
- 執行 build.py 要用 Python 3.12 以上（例如 `~/.local/bin/python3.12`）；系統內建 3.9 會出現 f-string 語法錯誤。
- 文章頁的 `about` 只用 `@id` 指向商品頁的 Product（`.../products/xxx.html#product`）。不要在文章頁放沒有價格的 Product，否則 Search Console 會報「產品摘要」錯誤（2026-12-06 修正）。

## 定期文章排程的做法（2026-12-09 更新，每次執行都要照做）

每月 1 號、15 號的排程輪流做兩種工作：
- **1 號：寫一篇新文章**（照排程指令的步驟 2～8）。
- **15 號：改寫一篇舊文章**，不寫新文章。從 Search Console「成效」挑「有曝光、但平均排名在 10 名以後」的查詢字詞，找出對應的舊文章或商品頁，針對那個字詞補內容（新增小標、份量或預算試算、常見問題），並加上 `updated="今天"`。改寫完一樣 build、push、到 Search Console 對那一頁按「要求建立索引」。
  - 目前（12/8）可優先處理：「過年送禮時間」（第 51 名，lunar-new-year-gift-guide）、「台中牛軋餅」（第 30 名，products/nougat-cracker）。
  - 12/12 已改寫 lunar-new-year-gift-guide（過年送禮時間）和 how-to-store-handmade-cookies（手工餅乾保存期限，第 6 名但沒人點）的標題、描述和開頭。下一次改寫先做「台中牛軋餅」。
  - 12/15 改寫 christmas-gift-exchange-ideas：Search Console「300元交換禮物」排第 77、「200-300禮物」第 22，標題改成「交換禮物 300 元送什麼？」並補 200 元、300 元的組合金額。下一次改寫還是「台中牛軋餅」（第 30 名）。
  - 12/15 牛軋餅商品頁：H1 改成「台中牛軋餅」，加 3 段問答（16/24/40 片怎麼選、可以放多久、在哪裡買）。商品頁可用 h1=、qa=[(問題, [段落])] 這兩個欄位。下一次 1 號改寫，看「台中牛軋餅」名次有沒有往前，沒有再改寫文章角度。

新文章和改寫都要做到：
1. **標題**：關鍵字放最前面，有地區的寫「台中」，例如「台中伴手禮怎麼挑？…」。標題 32 字以內。
2. **延伸閱讀**：在 build.py 的 `RELATED` 幫新文章加一筆（3 篇相關文章），並挑 2 篇相關的舊文章，把新文章的 slug 放進它們的 `RELATED` 清單第一個，讓舊文章連到新文章（Google 才找得到新頁）。
3. **商品頁有改**時，在 `LASTMOD` 更新那一頁的日期。
4. 執行 `~/.local/bin/python3.12 _src/xiaoxiaohua/build.py`（沒有就用 python3.12 以上），確認 `xiaoxiaohua/sitemap.xml` 和 `xiaoxiaohua/sitemap.txt` 都有新網址。
5. **出貨與日期的說法**：只能寫「下單後 3 天內出貨」，不可以承諾送達日。年節文章要寫清楚除夕日期（2027 除夕是 2/5）。
6. 不要寫任何折扣、優惠券、活動內容，除非 build.py 裡已經有。

題目庫（已寫過的不要再寫）：
- 已寫過：聖誕交換禮物、企業年終禮盒、過年送禮時間、手工餅乾保存、挑伴手禮 4 點、辦公室團購、婚禮小物。
- 建議下一篇依序：拜訪客戶伴手禮禮儀（年底與過年走春）、牛軋餅和牛軋糖差在哪、彌月禮怎麼挑、台中伴手禮推薦（依預算）、夏威夷豆塔是什麼口味、下午茶點心搭配、母親節／父親節／中秋送禮（節日前 1 個月再寫）。

## 商品影片（2026-12-10）
- 商品資料可加 `video=dict(src, poster, w, h, h2, name, desc, date, dur)`，build 會自動產生影片區塊、VideoObject 結構化資料和影片 sitemap。
- 牛軋餅、鹽牛軋餅的影片是 AI 生成（檔案內有 C2PA 標記）。標題和說明一定要寫「AI 示意影片／實際商品以照片為準」，不可說成實拍或製作過程。
