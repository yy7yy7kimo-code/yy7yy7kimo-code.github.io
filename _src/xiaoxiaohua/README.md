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
