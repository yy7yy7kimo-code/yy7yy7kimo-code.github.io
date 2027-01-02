"""產生小小花品牌網站的所有頁面：這裡放標題、描述、結構化資料、商品和文章，外觀在 design/。改完執行 python3 build.py。"""
import json
from pathlib import Path

# 放在 repo 的 _src/xiaoxiaohua/ 時，輸出到 repo 的 xiaoxiaohua/；單獨放時輸出到同一個資料夾。
_here = Path(__file__).resolve().parent
ROOT = _here.parents[1] / "xiaoxiaohua" if _here.parent.name == "_src" else _here
SITE = "https://yy7yy7kimo-code.github.io/xiaoxiaohua"   # 上線時換成實際網址（不含結尾斜線）
SHOP = "https://shopee.tw/yy7yy7kimo"
def sp(pid): return f"https://shopee.tw/product/12494/{pid}"

REVIEWS = [  # 來源：FB 粉專評論（2026-12-01 擷取，100% 推薦、27 則）；只引用與現有商品相關的句子
  ("夏威夷豆塔，又便宜還豆子滿滿。……杏仁船型餅也香酥脆。", "FB 粉專評論・2019"),
  ("想到豆塔就想到小花，非常好吃。", "FB 粉專評論・2021"),
  ("夏威夷豆塔好吃，推薦。", "FB 粉專評論・2021"),
]
FB_URL = "https://www.facebook.com/yy7yy7kimo/reviews"
def reviews_html(pre=""):
    items = "".join(f'<figure class="rv"><blockquote>「{q}」</blockquote><figcaption>{c}</figcaption></figure>' for q, c in REVIEWS)
    return f"""<section class="wrap reviews" aria-labelledby="rv-h">
  <h2 id="rv-h" class="sec-h">吃過的人怎麼說</h2>
  <p class="small">Facebook 粉絲專頁 100% 推薦（27 則評論）。以下節錄自真實評論。</p>
  <div class="rv-list">{items}</div>
  <p class="more-link"><a class="text-link" href="{FB_URL}" rel="noopener">看 Facebook 上的全部評論</a></p>
</section>
"""
SOCIAL = [("蝦皮賣場", SHOP), ("Facebook", "https://www.facebook.com/yy7yy7kimo"),
          ("Instagram", "https://www.instagram.com/xiaoxian9681/"),
          ("Threads", "https://www.threads.com/@xiaoxian9681"),
          ("YouTube", "https://www.youtube.com/@littleflowerbakery")]

NAV = [("index.html", "首頁"), ("menu.html", "今日出爐"), ("gifts.html", "送禮指南"),
       ("journal.html", "烘焙日誌"), ("about.html", "關於小小花"), ("faq.html", "常見問題")]

# ---- 商品資料（價格照蝦皮 2026/11/09 售價） ----
PRODUCTS = [
  dict(slug="macadamia-tart", name="夏威夷豆塔", tagline="整顆夏威夷豆，一顆一顆排上塔皮",
       img="tart-board.jpg", gallery=["hero.jpg", "tart-box.jpg", "tart-12.jpg", "box24.jpg"],
       intro="酥脆塔皮的下層鋪杏仁條和蔓越莓乾，最上面一顆一顆排滿整顆夏威夷豆，再淋上焦糖烤到微微金黃。單顆約 30 克，一口咬下是堅果香、蔓越莓的微酸和塔皮的酥。",
       detail=["塔皮與內餡每天手工製作，小量出爐。",
               "禮盒有粉色提盒與粉綠色禮盒兩種，送人不用再另外包裝。",
               "單顆獨立包裝也有，適合先試吃、婚禮小物或團購分送。"],
       buy=sp(134098),  # 文章導流用：10入/4入這個賣場頁評價最多、3 天內出貨（豪華提盒 51524156 備貨 15 天，不導這頁）
       options=[("10 入粉色提盒", 390, sp(134098)), ("12 入禮盒", 499, sp(134073)),
                ("24 入豪華提盒", 999, sp(51524156)), ("單顆獨立包裝", 39, sp(1665727))],
       keep="常溫可以放 15 天。放在陰涼乾燥處，避免陽光直射。", shelf="15 天",  # 15 天：Georg 2027-01-02
       good_for="拜訪長輩、節日送禮、彌月、企業贈禮",
       h1="夏威夷豆塔禮盒",
       qa=[("夏威夷豆塔是什麼口味？",
            ["塔皮下層是杏仁條和蔓越莓乾，最上面排滿整顆夏威夷豆，再淋一層焦糖烤香。吃起來是焦糖和堅果的香，蔓越莓帶一點微酸，塔皮酥脆，單顆約 30 克。"]),
           ("10 入、12 入、24 入怎麼選？",
            ["10 入粉色提盒 NT$390，適合拜訪長輩、一個家庭分著吃；12 入禮盒 NT$499，外盒比較正式，適合送客戶；24 入豪華提盒 NT$999，份量最大，適合特別要道謝的對象，準備時間比較長，要指定日期請先在蝦皮聊聊確認。想先嚐嚐看，可以買單顆 NT$39。"]),
           ("夏威夷豆塔可以放多久？",
            ["常溫可以放 15 天。放在陰涼乾燥處，避開陽光直射和高溫的車內，送禮記得把收到的日期算進去。"]),
           ("在哪裡買小小花的夏威夷豆塔？",
            ["請到蝦皮賣場「小小花手工烘焙」下單。小小花在台中手工製作，下單後 3 天內出貨。24 入豪華提盒可以預購、指定出貨日，請先用蝦皮聊聊說。"])],
       seo_title="夏威夷豆塔禮盒｜台中手工堅果塔伴手禮 10入・12入・24入",
       seo_desc="台中手工夏威夷豆塔：塔皮下層杏仁條、蔓越莓乾，上面排滿整顆夏威夷豆再淋焦糖，單顆約 30 克。10 入提盒 NT$390、12 入禮盒 NT$499、24 入豪華提盒 NT$999，常溫可以放 15 天，送禮不用另外包裝，蝦皮下單 3 天內出貨。",
       video=dict(src="media/tart-cafe.mp4", poster="tart-video-poster.jpg", name="小小花夏威夷豆塔：一顆一顆手工排上夏威夷豆",
                  desc="小小花手工烘焙坊的夏威夷豆塔，酥脆塔皮上一顆一顆排上整顆夏威夷豆。", date="2026-11-13", dur="PT14S")),
  dict(slug="nougat-cracker", name="牛軋餅", tagline="蔥香餅皮夾 Q 軟牛軋",
       img="nougat.jpg", gallery=["nougat-close.jpg", "nougat-box.jpg"],
       intro="鹹香的蔥餅皮，夾進軟 Q 的牛軋糖，甜鹹剛好，一片接一片。每片單獨密封，再用紙盒排好。",
       detail=["單片密封，放在辦公桌、包包裡都方便。",
               "16、24、40 片三種規格，40 片有禮盒附提袋。",
               "成份：麵粉、奶油、海藻糖、奶粉、蛋白霜、麥芽糖、蔥。"],
       options=[("16 片", 192, sp(2547801)), ("24 片", 288, sp(2547801)), ("40 片禮盒附提袋", 480, sp(2547801))],
       keep="保存期限 15 天。收到後請放在陰涼乾燥處，開封後盡快食用。",
       good_for="辦公室分享、團購、拜訪親友",
       soldout=True,  # 蝦皮 2547801 未上架（2026-12-27），重新上架時刪掉這行
       h1="台中牛軋餅",
       qa=[("牛軋餅 16、24、40 片怎麼選？",
            ["三種規格每片都是 NT$12，差在份量和包裝。16 片 NT$192，適合自己吃、小家庭，或 200 元內的交換禮物；24 片 NT$288，適合帶到辦公室和同事分著吃；40 片 NT$480 附禮盒和提袋，拜訪親友、送禮不用再另外包裝。"]),
           ("台中牛軋餅可以放多久？",
            ["牛軋餅保存期限 15 天，常溫保存，收到後放在陰涼乾燥處，避開陽光直射，開封後盡快吃完。每片單獨密封，分送出去也不怕受潮。"]),
],
       seo_title="台中牛軋餅｜蔥香餅皮夾牛軋・單片密封 16・24・40 片",
       seo_desc="台中手工牛軋餅：鹹香蔥餅皮夾 Q 軟牛軋糖，甜鹹剛好、單片密封。16 片 NT$192、24 片 NT$288、40 片禮盒附提袋 NT$480，保存期限 15 天。台中手工現烤，蝦皮下單 3 天內出貨。",
       video=dict(src="media/nougat-cracker-promo.mp4", poster="nougat-promo-poster.jpg", w=1080, h=1920, h2="牛軋餅介紹影片",
                  name="台中牛軋餅：蔥香餅皮夾 Q 軟牛軋，16／24／40 片怎麼選（AI 示意影片）",
                  desc="AI 製作的牛軋餅示意影片：鹹香蔥餅皮夾進軟 Q 牛軋，甜鹹剛好；16 片 NT$192、24 片 NT$288、40 片禮盒附提袋 NT$480。實際商品外觀以上方照片與包裝為準。",
                  date="2026-12-12", dur="PT13S")),
  dict(slug="almond-boat", name="杏仁船餅", tagline="焦糖杏仁片鋪滿小船",
       img="almond-photo.jpg", gallery=["almond.jpg"],
       intro="船型的餅乾底，鋪上滿滿焦糖杏仁片，烤到香脆。單片獨立包裝，配一杯熱茶剛好。",
       detail=["單片獨立包裝，方便分送。", "買 40 片以上每片 NT$14，40 片一盒 NT$560，附禮盒。", "適合下午茶、茶點盤、團購點心與年節伴手禮。"],
       options=[("單片", 18, sp(1138396690)), ("40 片附禮盒（每片 NT$14）", 560, sp(1138396690))],
       keep="收到後請放在陰涼乾燥處，開封後盡快食用。實際保存期限以包裝標示為準。",
       good_for="下午茶、團購分送、年節伴手禮",
       seo_title="台中杏仁船餅｜焦糖杏仁片・單片包裝・40 片禮盒",
       seo_desc="杏仁船餅：船型餅乾底鋪滿焦糖杏仁片，烤到香脆，單片獨立包裝 NT$18；買 40 片以上每片 NT$14，40 片一盒 NT$560 附禮盒。台中手工現烤，蝦皮下單 3 天內出貨。"),
  dict(slug="salted-nougat", name="鹽牛軋餅", tagline="帶一點鹽香的牛軋夾心",
       img="salt-nougat.jpg", gallery=[],
       intro="酥香餅乾夾入牛軋糖，帶一點鹽香，不會太甜。單片獨立包裝。",
       detail=["單片獨立包裝。", "份量試算：50 份 NT$600、100 份 NT$1,200（每片 NT$12）。", "想一次嚐多種口味，可以和杏仁船餅、單顆豆塔一起搭配。"],
       options=[("單片", 12, sp(1005122348))],
       keep="收到後請放在陰涼乾燥處，開封後盡快食用。實際保存期限以包裝標示為準。",
       good_for="婚禮小物、團購分送",
       soldout=True,  # 蝦皮 1005122348 未上架（2026-12-27），重新上架時刪掉這行
       seo_title="台中鹽牛軋餅｜單片包裝・婚禮小物與團購",
       seo_desc="鹽牛軋餅：酥香餅乾夾牛軋糖，帶一點鹽香不會太甜，單片獨立包裝 NT$12。適合婚禮小物、團購分送。台中手工現烤，蝦皮下單 3 天內出貨。",
       video=dict(src="media/salted-nougat-promo.mp4", poster="salt-nougat-promo-poster.jpg", w=1080, h=1920, h2="鹽牛軋餅介紹影片",
                  name="台中鹽牛軋餅：酥香餅乾夾牛軋，單片 NT$12 婚禮小物（AI 示意影片）",
                  desc="AI 製作的鹽牛軋餅示意影片：酥香餅乾夾入牛軋，帶一點鹽香、不會太甜；單片獨立包裝 NT$12，50 份 NT$600、100 份 NT$1,200。實際商品外觀以上方照片與包裝為準。",
                  date="2026-12-12", dur="PT13S")),
]

FAQ = [
  ("要去哪裡買？", "請到蝦皮賣場「小小花手工烘焙」下單，我們從台中手工現烤後寄出，下單後 3 天內出貨。"),
  ("下單後多久出貨？", "蝦皮下單後 3 天內出貨。需要指定日期，請在訂單備註寫明。"),
  ("可以大量訂購嗎？公司贈禮、團購怎麼訂？", "可以。請在蝦皮聊聊告訴我們品項、數量和希望收到的日期，確認產能後會回覆可以出貨的時間。"),
  ("運費怎麼算？", "運費依蝦皮結帳時選的物流方式計算，例如萊爾富取貨 NT$50、7-ELEVEN 取貨 NT$60，宅配依重量計價，實際金額以蝦皮結帳畫面為準。"),
  ("收到不滿意可以退貨嗎？", "可以。收到商品覺得不滿意，只要在保存期限內把商品寄回，我們直接退款。"),
  ("禮盒需要另外包裝嗎？", "不用。夏威夷豆塔有粉色提盒、禮盒和豪華提盒，杏仁船餅 40 片附禮盒，收到就能直接送人。"),
  ("有哪些商品？價格多少？", "夏威夷豆塔 10 入粉色提盒 NT$390、12 入禮盒 NT$499、24 入豪華提盒 NT$999、單顆 NT$39；杏仁船餅單片 NT$18、40 片附禮盒 NT$560。價格以蝦皮賣場頁面為準。"),
  ("可以先買單顆試吃嗎？", "可以。夏威夷豆塔有單顆獨立包裝 NT$39，杏仁船餅單片 NT$18，可以各買幾個先嚐再決定送禮的份量。"),
  ("婚禮小物推薦哪一款？", "推薦單片或單顆獨立包裝的品項：杏仁船餅 40 片以上每片 NT$14、夏威夷豆塔單顆 NT$39。拿了就能走，不用另外分裝。100 份杏仁船餅約 NT$1,400。鹽牛軋餅目前暫時售完。"),
  ("杏仁船餅買多少比較划算？", "買 40 片以上每片 NT$14，40 片一盒 NT$560 附禮盒；單買一片是 NT$18。"),
  ("夏威夷豆塔可以放多久？", "常溫可以放 15 天。放在陰涼乾燥處，避開陽光直射。"),
  ("過年送禮什麼時候要訂？", "2027 除夕是 2/5（星期五），春節連假 2/4～2/10。蝦皮下單後 3 天內出貨，送客戶的禮盒最好在 1/21～1/28 送到。想晚一點再出貨，可以先用蝦皮聊聊問。"),
  ("台中有什麼適合送禮的伴手禮？", "如果要送長輩或拜訪親友，夏威夷豆塔提盒最體面；送同事、辦公室分享，單片包裝的杏仁船餅或單顆豆塔最方便。兩種都是小小花在台中手工做的。"),
]

ARTICLES = [
  dict(slug="lunar-new-year-gift-box-budget", date="2027-01-01", title="過年禮盒 300 元、500 元、1000 元送什麼？2027 年節禮盒預算一張表",
       desc="年節禮盒 500 元、過年禮盒 300 元送什麼？依預算整理送長輩、回娘家、送客戶的選法：單顆夏威夷豆塔 7 顆 NT$273、10 入提盒 NT$390、12 入禮盒 NT$499、24 入豪華提盒 NT$999，一張表看完。",
       img="box24.jpg", img_alt="24 入夏威夷豆塔豪華提盒，每顆單獨包裝，適合過年送長輩的年節禮盒",
       body=[("p", "一句話回答：過年禮盒先定預算，再看送誰。300 元以內選單顆包裝湊一份，500 元以內選有提盒或禮盒的 10～12 入，1000 元左右選 24 入豪華提盒，送長輩、送重要客戶都拿得出手。"),
             ("h2", "過年禮盒預算對照表"),
             ("table", [["預算", "推薦", "價格", "適合送誰"],
                        ["300 元以內", "單顆夏威夷豆塔 7 顆", "NT$273", "同事、朋友、小聚會"],
                        ["300 元以內", "杏仁船餅 16 片", "NT$288", "辦公室分著吃"],
                        ["500 元以內", "夏威夷豆塔 10 入粉色提盒", "NT$390", "拜訪長輩、回娘家"],
                        ["500 元以內", "夏威夷豆塔 12 入禮盒", "NT$499", "客戶、合作廠商"],
                        ["1000 元以內", "杏仁船餅 40 片附禮盒", "NT$560", "大家庭、公司團拜"],
                        ["1000 元以內", "夏威夷豆塔 24 入豪華提盒", "NT$999", "特別要道謝的長輩、重要客戶"]]),
             ("p", "表上是商品價格，實際以蝦皮賣場頁面為準。"),
             ("h2", "300 元以內：小份量、好分送"),
             ("p", "過年禮盒 300 元以內，最怕看起來太小。用單顆獨立包裝的夏威夷豆塔湊一份最體面：每顆 NT$39，7 顆 NT$273，每顆都有自己的包裝，拿去公司或朋友家，一人一顆剛好。想要份量多一點、配茶吃，杏仁船餅 16 片 NT$288，焦糖杏仁片烤得香脆。"),
             ("h2", "500 元以內：最多人選的年節禮盒預算"),
             ("p", "年節禮盒 500 元是最常見的預算。夏威夷豆塔 10 入粉色提盒 NT$390，提著就能出門拜年，一個家庭吃剛好；12 入禮盒 NT$499，外盒比較正式，送客戶、合作廠商更得體。兩種都不用再另外包裝。"),
             ("h2", "1000 元以內：送長輩、送重要的人"),
             ("p", "要送特別想道謝的長輩或重要客戶，夏威夷豆塔 24 入豪華提盒 NT$999，份量最大，一打開整盒排得整整齊齊。大家庭或公司團拜要很多人分，杏仁船餅 40 片附禮盒 NT$560，每片單獨包裝，發起來最方便。"),
             ("h2", "送長輩、回娘家、送客戶，各看什麼"),
             ("ul", ["送長輩：選有提盒、打開就看得到料的，份量抓一家人吃得完", "回娘家：10 入或 12 入剛好，太大盒反而吃不完", "送客戶：外盒要正式，12 入禮盒或 24 入豪華提盒", "辦公室、團拜：單片或單顆包裝，分起來方便也衛生"]),
             ("h2", "為什麼堅果塔適合當過年禮盒"),
             ("p", "堅果塔一顆一顆獨立，一盒打開就能分給全家，不用切。小小花的夏威夷豆塔，塔皮下層鋪杏仁條和蔓越莓乾，最上面排滿整顆夏威夷豆，再淋上焦糖烤香，單顆約 30 克，看得見料，送的人和收的人都放心。"),
             ("h2", "什麼時候下單"),
             ("p", "2027 年除夕是 2/5。小小花在台中手工製作，蝦皮下單後 3 天內出貨；24 入豪華提盒也可以預購、指定出貨日，先用蝦皮聊聊說。想在拜年前收到，記得把出貨和配送的天數一起算進去，完整時程可以看<a href=\"lunar-new-year-gift-guide.html\">2027 過年送禮時程表</a>，還在猶豫怎麼挑，可以看<a href=\"lunar-new-year-gift-box-guide.html\">過年禮盒 5 個挑選重點</a>。"),
             ("p", "決定好預算，就到蝦皮賣場「小小花手工烘焙」挑一盒吧。")]),
  dict(slug="lunar-new-year-gift-box-guide", date="2026-12-28", title="過年禮盒怎麼挑？送長輩、送客戶的堅果塔禮盒 5 個重點",
       desc="過年禮盒怎麼挑？先看送誰、份量、外盒、保存期限和到貨時間。堅果塔禮盒好分又體面：夏威夷豆塔 10 入 NT$390、12 入 NT$499、24 入 NT$999，一張表看送長輩、客戶、辦公室怎麼選。",
       img="tart-12.jpg", img_alt="夏威夷豆塔 12 入粉綠色禮盒，過年送客戶的堅果塔禮盒",
       body=[("p", "一句話回答：挑過年禮盒，先決定送誰，再看份量、外盒、保存期限和到貨時間。送長輩、送客戶，一盒排得整整齊齊的堅果塔禮盒，打開就看得到料，拿得出手，也好分給一家人。"),
             ("h2", "過年禮盒怎麼挑：5 個重點"),
             ("ol", ["先看送誰：長輩家人、客戶、辦公室，要的份量和外盒都不一樣", "份量抓一家人吃得完：一個家庭 10～12 入剛好", "外盒要能直接送：有提盒、禮盒的，不用再另外包裝", "看保存期限：從收到到拜年那天，要放得住", "算好到貨時間：2027 除夕是 2/5，連假從 2/4 開始，別讓禮盒在放假時送到"]),
             ("h2", "為什麼很多人選堅果塔當過年禮盒"),
             ("p", "堅果塔一顆一顆獨立，一盒打開就能分給全家，不用切。堅果看得見，送的人和收的人都知道裡面放了什麼。小小花的夏威夷豆塔是堅果塔的一種：塔皮下層鋪杏仁條和蔓越莓乾，最上面排滿整顆夏威夷豆，再淋焦糖烤香，單顆約 30 克。"),
             ("h2", "送誰選哪一盒"),
             ("table", [["送誰", "推薦", "價格"],
                        ["長輩、家人", "夏威夷豆塔 10 入粉色提盒", "NT$390"],
                        ["客戶、合作廠商", "夏威夷豆塔 12 入禮盒", "NT$499"],
                        ["重要客戶", "夏威夷豆塔 24 入豪華提盒", "NT$999"],
                        ["辦公室開工", "杏仁船餅 40 片附禮盒", "NT$560"],
                        ["先試吃", "單顆夏威夷豆塔", "NT$39"]]),
             ("p", "價格以蝦皮賣場頁面為準，不含運費。24 入豪華提盒準備時間比較長，一次要訂很多盒，請先在蝦皮聊聊確認出貨日。"),
             ("h2", "過年禮盒什麼時候訂"),
             ("p", "蝦皮下單後 3 天內出貨。送客戶最好 1/21～1/28 送到，回家拜年要用的 2/3 前收到。每個對象什麼時候送，可以看<a href=\"lunar-new-year-gift-guide.html\">過年送禮時程表</a>。"),
             ("h2", "常見問題"),
             ("h3", "過年禮盒和年節禮盒一樣嗎？"),
             ("p", "一樣，都是過年前送人的禮盒，只是說法不同。挑法也一樣：先看送誰，再看份量、外盒和到貨時間。"),
             ("h3", "堅果塔禮盒可以放多久？"),
             ("p", "小小花的夏威夷豆塔常溫可以放 15 天，放在陰涼乾燥處，避開陽光直射和高溫的車內。離拜年還有一段時間，就在備註指定出貨日。"),
             ("h3", "夏威夷豆塔是什麼口味？"),
             ("p", "焦糖和堅果的香，加一點蔓越莓的微酸。內餡怎麼疊、怎麼吃最好吃，看<a href=\"macadamia-tart-flavor-guide.html\">夏威夷豆塔是什麼口味</a>。"),
             ("h3", "在哪裡買？"),
             ("p", "請到蝦皮賣場「小小花手工烘焙」下單。小小花在台中手工製作，下單後 3 天內出貨。")]),
  dict(slug="macadamia-tart-flavor-guide", date="2026-12-27", title="夏威夷豆塔是什麼口味？內餡、吃法和禮盒怎麼選",
       desc="夏威夷豆塔是什麼口味？小小花的豆塔下層杏仁條、蔓越莓乾，上面排滿整顆夏威夷豆再淋焦糖，單顆約 30 克。一張表看 10 入、12 入、24 入、單顆的價格和適合對象。",
       img="tart-board.jpg", img_alt="木砧板上的夏威夷豆塔，整顆夏威夷豆鋪滿塔皮",
       body=[("p", "一句話回答：小小花的夏威夷豆塔，是酥脆塔皮裡先鋪杏仁條和蔓越莓乾，最上面一顆一顆排滿整顆夏威夷豆，再淋上焦糖烤香，吃起來是堅果香、焦糖香，加一點蔓越莓的微酸。"),
             ("h2", "夏威夷豆塔的內餡有哪幾層"),
             ("ol", ["塔皮：手工做的酥脆塔殼，撐住整顆豆塔", "下層：杏仁條和蔓越莓乾，杏仁條增加香脆，蔓越莓乾帶出微酸", "上層：整顆夏威夷豆一顆一顆排滿，不是切碎的豆子", "最後：淋上焦糖，烤到表面微微金黃"]),
             ("p", "單顆約 30 克，大約兩三口吃完。整顆夏威夷豆咬下去是脆的，焦糖把豆子和塔皮黏在一起，不會一咬就散。"),
             ("h2", "吃起來是什麼味道"),
             ("ul", ["香：夏威夷豆和杏仁條烤過的堅果香，加上焦糖香", "酸：蔓越莓乾的微酸，讓整顆吃起來不膩", "口感：豆子脆、焦糖微黏、塔皮酥，三種口感一起"]),
             ("h2", "怎麼吃最好吃"),
             ("ul", ["配無糖的熱茶或黑咖啡，焦糖香更明顯", "放常溫吃就好，不用冰；冰過焦糖會變硬", "天氣熱或剛從車上拿下來，先放在陰涼處一下再拆"]),
             ("h2", "10 入、12 入、24 入、單顆怎麼選"),
             ("table", [["規格", "價格", "適合"],
                        ["單顆獨立包裝", "NT$39", "先試吃、婚禮小物、湊交換禮物"],
                        ["10 入粉色提盒", "NT$390", "拜訪長輩、一個家庭分著吃"],
                        ["12 入禮盒", "NT$499", "送客戶、比較正式的場合"],
                        ["24 入豪華提盒", "NT$999", "重要客戶、特別要道謝的對象"]]),
             ("p", "價格以蝦皮賣場頁面為準，不含運費。24 入豪華提盒準備時間比較長，要在特定日期送到，請先在蝦皮聊聊確認出貨日。"),
             ("h2", "過年送夏威夷豆塔，什麼時候要訂"),
             ("p", "2027 年除夕是 2/5，春節連假 2/4～2/10。蝦皮下單後 3 天內出貨，送客戶最好 1/21～1/28 送到，拜訪長輩 2/3 前收到。完整時程可以看<a href=\"lunar-new-year-gift-guide.html\">過年送禮時程表</a>。"),
             ("h2", "常見問題"),
             ("h3", "夏威夷豆塔可以放多久？"),
             ("p", "常溫可以放 15 天，放在陰涼乾燥處，避開陽光直射。送禮記得把收到的日期算進去。"),
             ("h3", "有原味或其他口味嗎？"),
             ("p", "目前小小花的夏威夷豆塔就是這一種：杏仁條、蔓越莓乾、整顆夏威夷豆和焦糖。想先確認喜不喜歡，可以先買幾顆單顆的試吃。"),
             ("h3", "在哪裡買？"),
             ("p", "請到蝦皮賣場「小小花手工烘焙」下單。小小花在台中手工製作，下單後 3 天內出貨。")]),
  dict(slug="wedding-favor-snack-budget", date="2026-12-02", updated="2026-12-29", title="婚禮小物、迎賓點心怎麼挑？單片包裝 14～39 元的預算算法",
       desc="婚禮小物、迎賓點心、喜宴桌上小禮，送單片包裝的手工點心最省事。杏仁船餅 40 片以上每片 14 元、單顆夏威夷豆塔 39 元，算出 50 人、100 人各要多少預算。",
       img="almond-photo.jpg", img_alt="木盤上的杏仁船餅，焦糖杏仁片鋪滿船型餅乾，可單片分送的婚禮小物",
       body=[("h2", "婚禮小物，為什麼挑單片包裝的點心"),
             ("p", "婚禮小物要發給很多人，最怕分裝麻煩、賓客拿了不知道怎麼處理。單片或單顆獨立包裝的點心，拿了就能走，也不用另外裝袋，現場發放、擺在迎賓桌或每個座位上都方便。"),
             ("h2", "兩種點心，先選預算"),
             ("ul", ["杏仁船餅，40 片以上每片 NT$14（單買一片 NT$18）：焦糖杏仁片鋪滿船型餅乾，烤到香脆，單片獨立包裝", "單顆夏威夷豆塔 NT$39：塔皮下層是杏仁條和蔓越莓乾，最上面鋪整顆夏威夷豆，單顆約 30 克，獨立包裝"]),
             ("h2", "50 人、100 人各要多少預算"),
             ("p", "以每位賓客一份計算，只算點心的錢，不含運費："),
             ("ul", ["50 人，每人 1 片杏仁船餅：買 40 片以上每片 NT$14，50 × 14 = NT$700", "50 人，每人 1 顆夏威夷豆塔：50 × 39 = NT$1,950", "100 人，每人 1 片杏仁船餅：100 × 14 = NT$1,400", "100 人，每人杏仁船餅 1 片加夏威夷豆塔 1 顆：100 × (14 + 39) = NT$5,300"]),
             ("p", "預算抓緊一點，每人一片杏仁船餅；想讓賓客覺得豐富，再各加一顆夏威夷豆塔。長輩桌、主桌也可以單獨換成豆塔。"),
             ("h2", "多備一點比較安心"),
             ("p", "婚禮常有臨時加人，或小朋友多拿一份。建議在統計人數之外，多訂 5～10 份備用。多出來的點心，新人自己也吃得到。"),
             ("h2", "什麼時候下單"),
             ("p", "小小花在台中手工製作，蝦皮下單後 3 天內出貨。婚禮日期固定，請提早在蝦皮聊聊告訴我們品項、數量和希望收到的日期，確認產能後會回覆可以出貨的時間，下單時在備註寫上日期。建議婚禮前一週左右收到，留時間檢查數量和分裝。"),
             ("h2", "收到後怎麼放"),
             ("p", "放在陰涼乾燥處，避開陽光直射和高溫的車內。保存期限以包裝標示為準，婚禮前太早收到的話，可以在備註指定出貨日。"),
             ("h2", "也可以搭配其他規格"),
             ("p", "親友長輩想要一份比較有份量的，可以另外挑夏威夷豆塔提盒，或看<a href=\"../gifts.html\">送禮指南</a>依對象挑選。分給賓客的小物，則用單片包裝最方便。")]),
  dict(slug="christmas-gift-exchange-ideas", date="2026-12-01", updated="2026-12-27", title="交換禮物 300 元送什麼？尾牙、聖誕 200～500 元點心選法",
       desc="交換禮物 300 元、200 元送什麼？尾牙、聖誕都適用：整理 200～300 元、500 元的手工點心組合和實際金額，牛軋餅 24 片 NT$288、單顆豆塔湊一份也行，再看包裝、保存和什麼時候下單。",
       img="tart-box.jpg", img_alt="粉色提盒裝的夏威夷豆塔，適合當聖誕交換禮物",
       body=[("p", "這篇的預算算法，1 月公司尾牙交換禮物一樣適用。要準備過年禮盒，可以直接看<a href=\"lunar-new-year-gift-guide.html\">2027 過年送禮時程表</a>；想知道夏威夷豆塔是什麼口味、禮盒怎麼選，看<a href=\"macadamia-tart-flavor-guide.html\">這篇介紹</a>。"),
             ("h2", "交換禮物為什麼適合送點心"),
             ("p", "聖誕節、尾牙交換禮物，最怕抽到的人用不到。點心是大家都能吃、吃完不佔空間的選擇，不用猜對方喜好，也不用擔心尺寸、顏色。挑單片包裝、外盒好看的手工點心，拆開那一刻就有過節的感覺。"),
             ("h2", "先看預算：交換禮物常見的三種金額"),
             ("h3", "200 元交換禮物：小型聚會、同學朋友"),
             ("p", "牛軋餅 16 片 NT$192，剛好在 200 元內。鹹香蔥餅皮夾 Q 軟牛軋糖，甜鹹剛好，每片單獨密封，抽到的人可以帶回家慢慢吃，也可以分給家人。"),
             ("p", "200 元左右還可以這樣湊（金額是商品價格，不含運費）："),
             ("ul", ["單顆夏威夷豆塔 5 顆：NT$195", "單顆夏威夷豆塔 3 顆＋杏仁船餅 3 片＋鹽牛軋餅 2 片：NT$195", "牛軋餅 16 片：NT$192"]),
             ("h3", "300 元交換禮物：公司部門、社團聚會"),
             ("p", "交換禮物 300 元最常見。牛軋餅 24 片 NT$288，份量多一點，抽到的人拿回辦公室還能分同事。如果想要比較有「禮物感」的外觀，可以用單顆獨立包裝的夏威夷豆塔（每顆 NT$39）湊成一份。"),
             ("p", "300 元以內的幾種組合（金額是商品價格，不含運費）："),
             ("ul", ["牛軋餅 24 片：NT$288，份量最多、可以分著吃", "單顆夏威夷豆塔 7 顆：NT$273，每顆約 30 克，看起來最像禮物", "杏仁船餅 16 片：NT$288，焦糖杏仁片香脆，配茶剛好", "綜合一份：單顆夏威夷豆塔 4 顆＋杏仁船餅 5 片＋鹽牛軋餅 4 片，NT$294，三種口味都吃得到"]),
             ("h3", "500 元交換禮物：公司尾牙、年終交換"),
             ("p", "夏威夷豆塔 10 入粉色提盒 NT$390，或 12 入禮盒 NT$499，外盒就很體面，不用再另外包裝。想要份量大、全家都能吃，牛軋餅 40 片禮盒附提袋 NT$480 也很適合。"),
             ("h2", "自己湊一份小禮物"),
             ("p", "預算比較彈性、想讓禮物看起來豐富，可以用單片包裝的點心混搭："),
             ("ul", ["單顆夏威夷豆塔 NT$39：整顆夏威夷豆鋪在塔皮上，單顆約 30 克", "杏仁船餅 NT$18：焦糖杏仁片鋪滿小船，烤到香脆", "鹽牛軋餅 NT$12：帶一點鹽香，不會太甜", "放進自己準備的聖誕紙袋或小盒子，綁上緞帶就完成"]),
             ("h2", "挑選時注意這三件事"),
             ("ol", ["看保存期限：交換禮物通常會放幾天才拆，豆塔和牛軋餅常溫 15 天，其他品項以包裝標示為準", "選單片或單顆包裝：抽到的人分給別人比較方便，也比較衛生", "外盒要好看：豆塔提盒、禮盒和牛軋餅 40 片禮盒，收到就能直接當禮物"]),
             ("h2", "什麼時候下單比較好"),
             ("p", "聖誕節多在 12/24、12/25 前後交換禮物；公司尾牙多半排在 1 月，2027 年除夕是 2/5，尾牙大多落在 1 月中下旬。小小花在台中手工製作，蝦皮下單後 3 天內出貨。十二月是送禮旺季，建議交換禮物或尾牙前一週左右下單，再加上運送時間比較保險。需要在指定日期收到，請在訂單備註寫明；一次要訂很多份，先在蝦皮聊聊告訴我們品項、數量和日期，確認產能後會回覆可以出貨的時間。"),
             ("h2", "收到後怎麼放"),
             ("p", "放在陰涼乾燥處，避開陽光直射和暖氣出風口，不要放在高溫的車內。交換禮物就到蝦皮賣場「小小花手工烘焙」挑一份吧，收到如果不滿意，在保存期限內寄回就直接退款。")]),
  dict(slug="year-end-corporate-gift-box", date="2026-11-15", updated="2026-12-31", title="年終禮盒怎麼挑？企業送客戶的預算、份量與下單時程一次看",
       desc="年終禮盒怎麼挑？送一般客戶每份 NT$390～499，重要客戶每份 NT$999，一家一盒再多訂一兩盒備用。台中手工夏威夷豆塔禮盒，依預算、份量和下單時程整理，大量訂購先聊聊排日期。",
       img="tart-12.jpg", img_alt="夏威夷豆塔 12 入禮盒，企業送客戶的年終禮盒",
       body=[("p", "一句話回答：年終禮盒依對象分兩級就好。一般客戶、合作廠商每份 NT$390～499（夏威夷豆塔 10 入粉色提盒或 12 入禮盒），重要客戶每份 NT$999（24 入豪華提盒）。一家送一盒，再多訂一兩盒備用。"),
             ("table", [["送給誰", "年終禮盒", "每份價格"],
                        ["一般客戶、合作廠商", "夏威夷豆塔 10 入粉色提盒／12 入禮盒", "NT$390～499"],
                        ["重要客戶、長期合作夥伴", "夏威夷豆塔 24 入豪華提盒", "NT$999"],
                        ["對方公司人多", "杏仁船餅 40 片附禮盒", "NT$560"]]),
             ("h2", "年終送禮，先排好時間"),
             ("p", "十二月到過年前，是公司送客戶、謝謝合作廠商最集中的時候。手工點心每天能烤的數量固定，一次要訂幾十盒，最好先問、再排日期。小小花一般是蝦皮下單後 3 天內出貨；數量多或要指定日期，請先在蝦皮聊聊說明品項、數量和希望收到的日子，確認產能後會回覆可以出貨的時間。"),
             ("h2", "年終禮盒依預算怎麼挑"),
             ("h3", "每份 500 元以內：一般客戶、合作廠商"),
             ("p", "夏威夷豆塔 10 入粉色提盒 NT$390、12 入禮盒 NT$499，外盒就很體面，收到直接送不用另外包裝。份量剛好一個辦公室或一個家庭分著吃。"),
             ("h3", "每份 1000 元左右：重要客戶、長期合作夥伴"),
             ("p", "夏威夷豆塔 24 入豪華提盒 NT$999，份量大、拿出來有份量感，適合送給要特別道謝的對象。"),
             ("h3", "送整個團隊：對方公司人多"),
             ("p", "如果客戶公司人數多，杏仁船餅 40 片附禮盒 NT$560 很實用。每片單獨包裝，對方放在茶水間大家自己拿，不用再分裝。"),
             ("p", "每份只想花 200～300 元，送同事或交換禮物用，可以看<a href=\"christmas-gift-exchange-ideas.html\">交換禮物 300 元送什麼</a>這篇的組合。"),
             ("h2", "份量怎麼算"),
             ("ul", ["先列出名單，分成「重要客戶」和「一般客戶」兩級", "重要客戶一家一盒 24 入豪華提盒", "一般客戶一家一盒 10 入或 12 入", "對方人多再加一盒杏仁船餅 40 片，讓整個部門都吃得到", "多訂一兩盒備用，臨時想到要送的人才不會少"]),
             ("h2", "送禮時要注意的小地方"),
             ("ul", ["避開對方最忙的月底結帳日，提前一兩週送到最好", "附一張手寫卡片，寫上一句謝謝今年的合作", "收到後放陰涼乾燥處，不要放在高溫的車內", "保存期限以包裝標示為準，別太早買好放著"]),
             ("h2", "大量訂購的步驟"),
             ("ol", ["整理名單和每家要送的品項、數量", "到蝦皮賣場「小小花手工烘焙」用聊聊告訴我們數量和希望收到的日期", "確認可以出貨的時間後下單，在備註寫上日期", "收到後檢查數量，再依名單送出"]),
             ("p", "年底訂單多，越早聊聊越好排。收到後如果不滿意，在保存期限內寄回就直接退款，送禮比較安心。")]),
  dict(slug="lunar-new-year-gift-guide", date="2026-11-11", updated="2026-12-28", title="過年送禮時間怎麼抓？2027 除夕 2/5 送禮時程表",
       desc="過年送禮時間：送客戶 1/21～1/28 送到、拜訪長輩 2/3 前收到、開工點心連假前收到。2027 除夕 2/5，連假 2/4～2/10，蝦皮下單後 3 天內出貨。",
       img="box24.jpg",
       body=[("h2", "過年送禮時間，先看這三個日子"),
             ("p", "2027 年除夕是 2 月 5 日（星期五），春節連假從 2/4 放到 2/10。送禮時間依對象不同，簡單記三個日子就好："),
             ("ul", ["送客戶、合作廠商：1/21～1/28 送到，對方還在上班", "回家過年、拜訪長輩：2/3 前收到，除夕和初一到初五帶著走", "辦公室開工：連假前先收到，放辦公室"]),
             ("h2", "手工點心，過年前要提早訂"),
             ("p", "小小花蝦皮下單後 3 天內出貨。往回推送禮的日子，再加上超商或宅配的運送時間就好。24 入豪華提盒可以預購、指定出貨日，請先用蝦皮聊聊說。"),
             ("h2", "2027 過年日期一次看"),
             ("ul", ["除夕：2027 年 2 月 5 日（星期五）", "春節連假：2/4（四）～2/10（三），共 7 天", "開工：2/11（四）"]),
             ("h2", "2027 年節送禮時程表"),
             ("ul", ["1/21～1/28：送客戶、合作廠商的禮盒最好在這段時間送到，對方還沒放假", "2/3 前：回家過年、拜訪長輩要用的禮盒收到手", "2/11 開工：開工點心連假前先收到放辦公室，避免連假期間送到沒人收"]),
             ("h2", "過年送禮時間怎麼抓"),
             ("p", "不同對象，習慣送禮的時間不太一樣。先想好什麼時候要送，再往前推訂購日。"),
             ("ul", ["送客戶、合作廠商：過年放假前一到兩週送到，對方還在上班，收得到也來得及分享", "回家過年、拜訪長輩：除夕前收到就好，初一到初五拜年時帶著走", "辦公室開工：開工第一天帶進辦公室，記得避開放假期間到貨"]),
             ("p", "超商取貨有取件期限，放假期間沒人收就容易錯過。在訂單備註寫上希望收到的日期，比較不會撲空。"),
             ("h2", "依送禮對象挑選"),
             ("h3", "回家過年、拜訪長輩"),
             ("p", "選拿出來體面、口感不會太硬的禮盒。小小花的夏威夷豆塔 10 入粉色提盒、12 入禮盒，提著就能出門。"),
             ("h3", "公司年終、送客戶"),
             ("p", "一次要送很多份，選規格一致、外觀大方的禮盒。24 入豪華提盒適合重要客戶；數量多時請先在蝦皮聊聊確認出貨日。"),
             ("h3", "辦公室開工、團拜"),
             ("p", "開工第一天帶點心進辦公室，選單片包裝、大家拿了就走的。杏仁船餅 40 片附禮盒 NT$560，或幾顆單顆夏威夷豆塔，都好分。"),
             ("h2", "份量怎麼抓"),
             ("ul", ["一個家庭：豆塔 10～12 入一盒", "重要客戶：24 入豪華提盒", "20 人左右辦公室：杏仁船餅 40 片附禮盒", "想多種口味：單顆豆塔、杏仁船餅混搭"]),
             ("h2", "過年送禮要提前多久訂？"),
             ("p", "小小花是蝦皮下單後 3 天內出貨。數量多、或想晚一點再出貨，可以先用蝦皮聊聊問。"),
             ("h2", "收到後怎麼放"),
             ("p", "放在陰涼乾燥處，避免陽光直射和高溫的車內。保存期限以包裝標示為準。離送禮日還有一段時間，就在備註指定出貨日，收到時最新鮮。")]),
  dict(slug="how-to-store-handmade-cookies", date="2026-11-11", updated="2026-12-31", title="手工餅乾保存期限多久？常溫 2～3 週、冷凍更久，一張表看懂",
       desc="手工餅乾密封放常溫大約 2～3 週，冷凍可以放 8～12 個月，冷藏最容易變軟。買來的看包裝標示。開封後怎麼放、受潮怎麼救、送人怎麼算日子，一張表看懂。",
       img="tart-single.jpg",
       body=[("h2", "一張表看懂：手工餅乾可以放幾天"),
             ("table", [["怎麼放", "大約可以放多久", "要注意"],
                        ["常溫、密封", "2～3 週", "放陰涼乾燥處，台灣潮濕，越早吃越脆"],
                        ["冷藏", "不建議", "拿出來會反潮，餅乾變軟"],
                        ["冷凍、密封", "8～12 個月", "分小包，吃之前整包放到回溫再打開"],
                        ["夾鮮奶油、新鮮水果", "當天冷藏，盡快吃完", "水分多，不能用一般餅乾的天數算"]]),
             ("p", "天數是一般烤乾的餅乾，參考<a href=\"https://www.ndsu.edu/agriculture/extension/publications/food-storage-guide-answers-question\" rel=\"noopener\">美國北達科他州立大學的食物保存指南</a>。買來的點心，一律以包裝標示為準。"),
             ("h2", "自己做的餅乾可以放多久？"),
             ("p", "烤到乾、放到全涼再密封，常溫大約 2～3 週。還有餘溫就蓋起來，水氣會悶在裡面，隔天就軟了。軟餅乾水分比較多，建議幾天內吃完，吃不完就先冷凍。"),
             ("h2", "買來的手工餅乾，保存期限怎麼看？"),
             ("p", "看包裝上的有效日期，每一款都不一樣。以小小花為例，夏威夷豆塔、牛軋餅是 15 天，杏仁船餅請看包裝標示，全部常溫放就好。"),
             ("h2", "手工餅乾要冰嗎？"),
             ("p", "不用冰冷藏。從冰箱拿出來，溫差會讓表面結水氣，口感變軟。真的吃不完，直接冷凍比冷藏好。"),
             ("h2", "開封後怎麼放？"),
             ("p", "單片包裝的，拆一片吃一片，沒拆的繼續放盒子裡。整盒開過的，放進密封袋擠出空氣，越早吃完越脆。"),
             ("h2", "餅乾受潮變軟，怎麼救？"),
             ("p", "用烤箱低溫烤 2～3 分鐘，拿出來放涼，酥脆感會回來一些。有牛軋夾心的不要回烤，會融化。有怪味或發霉就直接丟掉。"),
             ("h2", "這些地方不要放"),
             ("ul", ["夏天的車內：溫度很高，塔皮會出油", "浴室或水槽旁：濕氣重，餅皮容易受潮", "窗邊和電器散熱口旁：忽冷忽熱，容易反潮"]),
             ("h2", "要送人，保存期限怎麼算？"),
             ("p", "從對方收到那天往後算，至少留一週給他慢慢吃。過年要送的，先看<a href=\"lunar-new-year-gift-guide.html\">過年送禮時間表</a>，再決定哪一天下單。")]),
  dict(slug="how-to-choose-taichung-gift", date="2026-11-09", updated="2026-12-01", title="挑伴手禮前先看這 4 點：份量、包裝、保存期限與到貨日",
       desc="伴手禮好不好送，常常不是口味，而是份量不對、包裝不夠、放太久或來不及到。整理挑選前要確認的 4 件事。",
       img="tart-box.jpg",
       body=[("p", "挑伴手禮時，大家通常先想口味。但真正讓人送得安心的，往往是這 4 件小事。依送禮對象怎麼挑，可以看<a href=\"../gifts.html\">送禮指南</a>。"),
             ("h2", "1. 份量：夠分、又不會吃不完"),
             ("p", "送一個家庭，一盒 10～12 顆剛好；辦公室分享，大約每人一到兩片，16～40 片依人數挑。人多時寧可多一點，最怕有人拿不到。"),
             ("h2", "2. 包裝：拿出來體面、分送方便"),
             ("p", "親自拜訪選有提盒的，提著就能出門，不用另外包裝；分給很多人選單片密封的，拿了就走也比較衛生。小小花的夏威夷豆塔附提盒或禮盒，杏仁船餅和單顆豆塔都是單片、單顆包裝。"),
             ("h2", "3. 保存期限：算好送出去的時間"),
             ("p", "手工點心的保存期限通常比較短，小小花的豆塔常溫可以放 15 天，杏仁船餅以包裝標示為準。送禮前先算好見面那天，還在期限內就好。"),
             ("h2", "4. 到貨日：手工點心要提早訂"),
             ("p", "手工點心每天產量有限，小小花一般下單後 3 天內出貨。要送禮或大量訂購，建議至少提前一週在蝦皮聊聊確認，並在訂單備註寫上希望收到的日期。"),
             ("h2", "小小花的建議組合"),
             ("ul", ["送長輩：夏威夷豆塔 10 入粉色提盒", "送同事：杏仁船餅 40 片附禮盒", "送客戶：夏威夷豆塔 12 入禮盒或 24 入豪華提盒", "先試吃：單顆豆塔 + 杏仁船餅"])]),
  dict(slug="office-group-order-guide", date="2026-11-09", updated="2026-12-28", title="辦公室團購點心怎麼訂？10～40 人份量與每片預算試算",
       desc="辦公室團購點心最怕數量算錯、到貨日不對。依 10、20、40 人整理該訂多少，杏仁船餅 40 片每片 NT$14、單顆夏威夷豆塔 NT$39，加上指定到貨日的下單步驟。",
       img="almond-photo.jpg", img_alt="單片獨立包裝的杏仁船餅，適合辦公室團購分送",
       body=[("h2", "先統計人數，再決定規格"),
             ("p", "每人一到兩片是最常見的份量。20 人左右的辦公室，杏仁船餅 40 片就夠每人兩片；想吃好一點，可以加單顆夏威夷豆塔。"),
             ("h2", "依人數挑份量"),
             ("ul", ["10 人左右：杏仁船餅 20 片 NT$360（單片 NT$18），每人兩片",
                     "20 人左右：杏仁船餅 40 片附禮盒 NT$560，每人兩片",
                     "40 人左右：杏仁船餅 40 片附禮盒 NT$560，每人一片；想豐富一點再加幾顆單顆夏威夷豆塔",
                     "想吃好一點：每人一顆單顆夏威夷豆塔，20 人 NT$780"]),
             ("h2", "每片預算怎麼算"),
             ("p", "團購常常要平均分攤，先算每片多少錢最清楚。以下用蝦皮售價計算，實際以蝦皮賣場頁面為準。"),
             ("ul", ["杏仁船餅：單片 NT$18，買 40 片以上每片 NT$14（40 片 NT$560 附禮盒）",
                     "夏威夷豆塔：單顆 NT$39，適合想吃好一點、人數較少的時候",
                     "夏威夷豆塔 10 入粉色提盒：NT$390，每顆 NT$39，直接放在會議桌上分"]),
             ("p", "部分口味目前暫時售完，重新上架會再更新這篇。"),
             ("h2", "選單片包裝"),
             ("p", "單片包裝的點心不用拆分，拿了就走，也比較衛生。小小花的杏仁船餅、單顆夏威夷豆塔都是單片或單顆獨立包裝。"),
             ("h2", "提早說好到貨日"),
             ("p", "小小花一般下單後 3 天內出貨。數量多或指定日期，請先在蝦皮聊聊告訴我們品項、數量和日期，確認產能後回覆。"),
             ("h2", "下單步驟"),
             ("ol", ["到蝦皮賣場「小小花手工烘焙」", "用聊聊告訴我們品項、數量、希望收到的日期", "確認出貨日後下單，備註寫上日期", "收到後放陰涼乾燥處，盡早分享"]),
             ("h2", "收到後怎麼放"),
             ("p", "放在茶水間陰涼乾燥的地方，避開窗邊陽光和電器旁的熱氣。保存期限以包裝標示為準；單片包裝，拆開一片不影響其他片。")]),
]

# ------------------------------------------------------------------
CSS_V = "14"

SITE_UPDATED = "2027-01-02"  # 改動全站版型或商品資料時更新這個日期（sitemap 用）

OG_SIZE = '\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">'

def head(title, desc, path, extra_ld=None, og_img="og-tart.jpg", og_type="website", published=None, modified=None):
    url = f"{SITE}/{'' if path=='index.html' else path}"
    ld = ""
    if extra_ld:
        ld = '<script type="application/ld+json">' + json.dumps(extra_ld, ensure_ascii=False) + "</script>"
    depth = path.count("/")
    pre = "../" * depth
    return f"""<!doctype html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="zh_TW">
<meta property="og:site_name" content="小小花手工烘焙坊">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/{og_img}">
<meta property="og:image:alt" content="{title}">{OG_SIZE if og_img=="og-tart.jpg" else ""}{f"""
<meta property="article:published_time" content="{published}">
<meta property="article:modified_time" content="{modified or published}">""" if published else ""}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2A3530">
<link rel="icon" type="image/png" sizes="192x192" href="{pre}images/icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<script>addEventListener("load",function(){{var l=document.createElement("link");l.rel="stylesheet";l.href="https://fonts.googleapis.com/css2?family=LXGW+WenKai+TC:wght@400;700&display=swap";document.head.appendChild(l)}})</script>
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=LXGW+WenKai+TC:wght@400;700&display=swap"></noscript>
<link rel="stylesheet" href="{pre}style.css?v={CSS_V}">
{ld}
</head>
<body>
<a class="skip" href="#main">跳到主要內容</a>
"""

def header(path):
    depth = path.count("/"); pre = "../" * depth
    cur = path if depth == 0 else ("menu.html" if path.startswith("products/") else "journal.html")
    links = "".join(
        f'<a href="{pre}{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a>' for h, t in NAV[1:])
    return f"""<header class="site-head">
  <div class="wrap head-row">
    <a class="logo" href="{pre}index.html"><img src="{pre}images/logo.jpg" alt="" width="64" height="30"><span>小小花手工烘焙坊</span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">選單</button>
    <nav id="site-nav" class="site-nav">{links}<a class="nav-shop" href="{SHOP}" rel="noopener">蝦皮選購</a></nav>
  </div>
</header>
<main id="main">
"""

def footer(path):
    pre = "../" * path.count("/")
    soc = "".join(f'<li><a href="{u}" rel="noopener">{t}</a></li>' for t, u in SOCIAL)
    pages = "".join(f'<li><a href="{pre}{h}">{t}</a></li>' for h, t in NAV)
    return f"""</main>
<div class="buy-dock"><span class="buy-dock-t">夏威夷豆塔禮盒<b>10 入提盒 NT$390</b></span><a class="btn btn-sm" href="{sp(134098)}" rel="noopener">到蝦皮買</a></div>
<footer class="site-foot">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <p class="foot-name">小小花手工烘焙坊</p>
      <p>台中手工烘焙<br>蝦皮下單，3 天內出貨。</p>
      <a class="btn btn-light" href="{SHOP}" rel="noopener">到蝦皮賣場下單</a>
    </div>
    <div><p class="foot-h">網站</p><ul>{pages}</ul></div>
    <div><p class="foot-h">找到我們</p><ul>{soc}</ul></div>
  </div>
  <p class="wrap foot-note">© 2026 小小花手工烘焙坊</p>
</footer>
<script>
const b=document.querySelector('.nav-toggle'),n=document.getElementById('site-nav');
b.addEventListener('click',()=>{{const o=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!o));n.classList.toggle('open',!o);}});
</script>
</body>
</html>
"""

BRAND_LD = {
  "@type": ["Organization", "Brand"], "@id": f"{SITE}/#brand", "name": "小小花手工烘焙坊",
  "alternateName": ["小小花手工烘焙", "Little Flower Bakery", "小小花烘焙"],
  "url": f"{SITE}/", "logo": f"{SITE}/images/logo.jpg",
  "description": "台中的手工烘焙品牌，網路販售。招牌是夏威夷豆塔禮盒，另有杏仁船餅，在蝦皮賣場「小小花手工烘焙」下單，下單後 3 天內出貨。",
  "address": {"@type": "PostalAddress", "addressLocality": "台中市", "addressCountry": "TW"},
  "areaServed": {"@type": "Country", "name": "台灣"},
  "sameAs": [u for _, u in SOCIAL],
  "knowsAbout": ["夏威夷豆塔", "堅果塔", "杏仁船餅", "過年禮盒", "台中伴手禮", "手工餅乾"]}

# 運費：蝦皮後台物流設定顯示的超商取貨運費（2026-11-13）；宅配依重量另計，不列入。
SHIPPING = [{"@type": "OfferShippingDetails", "shippingLabel": label,
             "shippingRate": {"@type": "MonetaryAmount", "value": str(fee), "currency": "TWD"},
             "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "TW"}}
            for label, fee in [("萊爾富取貨", 50), ("7-ELEVEN 取貨", 60)]]
# 退貨：店家說明「不滿意在保存期限內寄回直接退款」；保存期限 15 天，以 15 天為退貨期間上限。
RETURNS = {"@type": "MerchantReturnPolicy", "applicableCountry": "TW",
           "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
           "merchantReturnDays": 15, "returnMethod": "https://schema.org/ReturnByMail"}

def product_ld(p):
    prices = [o[1] for o in p["options"]]
    offer = ({"@type": "Offer", "price": str(prices[0])} if len(prices) == 1 else
             {"@type": "AggregateOffer", "lowPrice": str(min(prices)), "highPrice": str(max(prices)), "offerCount": len(prices),
              # 每種盒型各自的價格和賣場連結，讓搜尋和 AI 不會把價格配錯盒型
              "offers": [{"@type": "Offer", "name": f"{p['name']} {n}", "price": str(pr), "priceCurrency": "TWD", "url": u,
                          "availability": "https://schema.org/OutOfStock" if p.get("soldout") else "https://schema.org/InStock"} for n, pr, u in p["options"]]})
    offer.update({"priceCurrency": "TWD", "availability": "https://schema.org/OutOfStock" if p.get("soldout") else "https://schema.org/InStock", "url": p["options"][0][2],
                  "shippingDetails": SHIPPING, "hasMerchantReturnPolicy": RETURNS})
    return {"@type": "Product", "@id": f"{SITE}/products/{p['slug']}.html#product", "name": p["name"], "description": p["intro"],
            "image": [f"{SITE}/images/{p['img']}"] + [f"{SITE}/images/{g}" for g in p["gallery"]],
            "brand": {"@type": "Brand", "name": "小小花手工烘焙坊"}, "offers": offer,
            "url": f"{SITE}/products/{p['slug']}.html",
            **({"additionalProperty": [{"@type": "PropertyValue", "name": "保存期限", "value": f"常溫 {p['shelf']}"}]} if p.get("shelf") else {})}

def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE}/{u}"} for i, (n, u) in enumerate(items)]}

def graph(*nodes): return {"@context": "https://schema.org", "@graph": list(nodes)}

def price_txt(p):
    ps = [o[1] for o in p["options"]]
    return f"NT${min(ps)}" if len(ps) == 1 else f"NT${min(ps)} 起"

def menu_board(pre, heading_level="h2"):
    rows = []
    for p in PRODUCTS:
        opts = "".join(f'<li><span class="m-opt">{n}</span><span class="m-dots" aria-hidden="true"></span><span class="m-price">NT${pr}</span></li>' for n, pr, _ in p["options"])
        rows.append(f"""<div class="m-item">
      <{heading_level} class="m-name"><a href="{pre}products/{p['slug']}.html">{p['name']}</a></{heading_level}>
      <p class="m-tag">{p['tagline']}</p>
      <ul class="m-opts">{opts}</ul>
    </div>""")
    return "\n".join(rows)

pages = {}

# 一張表比較 4 種點心（2026-12-21）：讓搜尋和 AI 助理能直接引用的比較表，資料全部來自 PRODUCTS。
CMP = {"macadamia-tart": ("單顆獨立包裝，也有 10、12、24 入提盒禮盒", "約 NT$39～42"),
       "nougat-cracker": ("單片密封，16、24 片紙盒，40 片禮盒附提袋", "NT$12"),
       "almond-boat": ("單片獨立包裝，40 片附禮盒", "NT$14～18"),
       "salted-nougat": ("單片獨立包裝", "NT$12")}
def compare_table():
    rows = "".join(f"""<tr><th scope="row"><a href="products/{p['slug']}.html">{p['name']}</a></th><td>{p['tagline']}</td><td>{CMP[p['slug']][0]}</td><td>{price_txt(p)}</td><td>{CMP[p['slug']][1]}</td><td>{'15 天' if p['slug'] == 'nougat-cracker' else p.get('shelf', '以包裝標示為準')}</td><td>{p['good_for']}</td></tr>""" for p in PRODUCTS)
    return f"""<section class="wrap cmp" aria-labelledby="cmp-h">
  <h2 id="cmp-h" class="sec-h">4 種點心怎麼選？一張表比較</h2>
  <div class="cmp-scroll"><table>
    <thead><tr><th scope="col">點心</th><th scope="col">口味</th><th scope="col">包裝</th><th scope="col">價格</th><th scope="col">每片／每顆約</th><th scope="col">保存期限</th><th scope="col">適合</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <p class="small">全部常溫保存，台中手工製作，蝦皮下單後 3 天內出貨。價格以蝦皮賣場頁面為準。</p>
</section>"""

# 每張照片實際拍到什麼（2026-12-21 依照片內容寫）。商品卡、圖庫用這裡的說明，不再只寫商品名。
IMG_ALT = {
    "hero.jpg": "木砧板上剛出爐的夏威夷豆塔，整顆夏威夷豆鋪滿塔皮",
    "tart-board.jpg": "木砧板上的夏威夷豆塔，整顆夏威夷豆鋪滿塔皮",
    "almond.jpg": "杏仁船餅和粉綠色禮盒",
    "almond-photo.jpg": "木盤上的杏仁船餅，焦糖杏仁片鋪滿船型餅乾",
    "nougat.jpg": "盤子上的牛軋餅，蔥花餅皮夾白色牛軋",
    "nougat-close.jpg": "牛軋餅近拍，蔥花餅皮夾 Q 軟牛軋夾心",
    "salt-nougat.jpg": "白盤上的鹽牛軋餅，酥香餅乾夾牛軋",
    "tart-box.jpg": "夏威夷豆塔 10 入粉色提盒",
    "tart-12.jpg": "夏威夷豆塔 12 入粉綠色禮盒",
    "box24.jpg": "夏威夷豆塔 24 入豪華提盒",
    "nougat-box.jpg": "單片密封的牛軋餅放在紅色紙盒",
}
def alt_of(img, fallback): return IMG_ALT.get(img, fallback)

SHORT = {"macadamia-tart": "夏威夷豆塔", "nougat-cracker": "牛軋餅", "almond-boat": "杏仁船餅", "salted-nougat": "鹽牛軋餅"}
def body_text(a): return "".join(v if isinstance(v, str) else "".join(x if isinstance(x, str) else "".join(x) for x in v) for _, v in a["body"])
import re
def name_re(slug): return re.compile(("(?<!鹽)" if slug == "nougat-cracker" else "") + re.escape(SHORT[slug]))
# 每篇文章底下「延伸閱讀」要推薦哪幾篇：依主題手動配對，讓每篇都有其他文章連進來。
# 新文章沒列在這裡時，會自動補上最新的幾篇。
RELATED = {
    "lunar-new-year-gift-box-budget": ["lunar-new-year-gift-box-guide", "lunar-new-year-gift-guide", "macadamia-tart-flavor-guide"],
    "macadamia-tart-flavor-guide": ["lunar-new-year-gift-guide", "how-to-choose-taichung-gift", "how-to-store-handmade-cookies"],
    "christmas-gift-exchange-ideas": ["lunar-new-year-gift-box-budget", "macadamia-tart-flavor-guide", "lunar-new-year-gift-guide"],
    "year-end-corporate-gift-box": ["lunar-new-year-gift-box-guide", "lunar-new-year-gift-guide", "how-to-choose-taichung-gift"],
    "lunar-new-year-gift-box-guide": ["lunar-new-year-gift-box-budget", "lunar-new-year-gift-guide", "macadamia-tart-flavor-guide"],
    "lunar-new-year-gift-guide": ["lunar-new-year-gift-box-budget", "lunar-new-year-gift-box-guide", "macadamia-tart-flavor-guide"],
    "how-to-store-handmade-cookies": ["how-to-choose-taichung-gift", "lunar-new-year-gift-guide", "christmas-gift-exchange-ideas"],
    "how-to-choose-taichung-gift": ["how-to-store-handmade-cookies", "year-end-corporate-gift-box", "wedding-favor-snack-budget"],
    "office-group-order-guide": ["christmas-gift-exchange-ideas", "wedding-favor-snack-budget", "how-to-store-handmade-cookies"],
    "wedding-favor-snack-budget": ["office-group-order-guide", "how-to-choose-taichung-gift", "how-to-store-handmade-cookies"],
}

def related(a, n=3):
    by_slug = {o["slug"]: o for o in ARTICLES}
    picks = [by_slug[s] for s in RELATED.get(a["slug"], []) if s in by_slug]
    picks += [o for o in ARTICLES if o is not a and o not in picks]
    return picks[:n]

def read_more(slugs, pre=""):
    by = {a["slug"]: a for a in ARTICLES}
    picks = [by[s] for s in slugs if s in by]
    return '<section class="wrap journal-teaser"><h2 class="sec-h">延伸閱讀</h2><div class="jt-list">' + "".join(
        card(f"{pre}journal/{a['slug']}.html", f"{pre}images/{a['img']}", a['title'], a['desc'], a.get('img_alt')) for a in picks) + '</div></section>\n'
def mentions(a): return [p for p in PRODUCTS if name_re(p["slug"]).search(body_text(a)) or name_re(p["slug"]).search(a["title"])]
def card(href, img, title, desc, alt=None):
    return f'<a class="jt" href="{href}"><img src="{img}" alt="{alt or title}" loading="lazy" width="600" height="600"><span class="jt-title">{title}</span><span class="jt-desc">{desc}</span></a>'

# 文章頁導流：開頭一行直接連到蝦皮商品頁，文末商品卡下方加「到蝦皮買」（2026-12-19）
def buy_bar(rel):
    rel = [p for p in rel if not p.get("soldout")]
    if not rel: return ""
    links = "・".join(f'<a href="{p.get("buy", p["options"][0][2])}" rel="noopener">{p["name"]}</a>' for p in rel)
    return f'    <p class="post-buy">文中提到的點心，蝦皮直接買：{links}</p>'
def buy_card(p):
    return (f'<div class="jt-wrap">' + card(f"../products/{p['slug']}.html", f"../images/{p['img']}", p['name'], f"{p['tagline']}・{price_txt(p)}", alt_of(p['img'], p['name']))
            + (f'<a class="btn jt-buy" href="../products/macadamia-tart.html">{p["name"]}暫時售完，看夏威夷豆塔</a></div>' if p.get("soldout") else
               f'<a class="btn jt-buy" href="{p.get("buy", p["options"][0][2])}" rel="noopener">到蝦皮買{p["name"]}</a></div>'))

# ---------------- 首頁 ----------------
pre = ""
home = head("小小花手工烘焙坊｜台中伴手禮・夏威夷豆塔・牛軋餅",
            "台中的手工烘焙坊。夏威夷豆塔禮盒、杏仁船餅，送長輩、辦公室分享、企業贈禮都適合。網路販售，蝦皮下單 3 天內出貨。",
            "index.html", graph(BRAND_LD, {"@type": "WebSite", "@id": "https://yy7yy7kimo-code.github.io/#website", "url": "https://yy7yy7kimo-code.github.io/", "name": "小小花手工烘焙坊", "inLanguage": "zh-Hant-TW", "publisher": {"@id": f"{SITE}/#brand"}}))
home += header("index.html")
home += f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1><span class="hero-place">台中手工烘焙坊・夏威夷豆塔禮盒</span>今天的豆塔，<br>剛出爐。</h1>
      <p class="hero-lead">塔皮下層鋪杏仁條和蔓越莓乾，上面排滿整顆夏威夷豆，再淋焦糖烤香。小小花每天手工現烤，烤多少、賣多少。</p>
      <div class="hero-cta">
        <a class="btn" href="{sp(134098)}" rel="noopener">買夏威夷豆塔禮盒</a>
        <a class="btn btn-line" href="{SHOP}" rel="noopener">逛蝦皮賣場</a>
      </div>
    </div>
    <figure class="hero-photo">
      <img src="images/hero.jpg" srcset="images/hero-640.jpg 640w, images/hero.jpg 1000w" sizes="(max-width: 900px) 92vw, 520px" alt="木砧板上剛出爐的夏威夷豆塔，整顆夏威夷豆鋪滿塔皮" width="1000" height="979" fetchpriority="high">
      <figcaption>夏威夷豆塔，單顆約 30 克</figcaption>
    </figure>
  </div>
</section>

<section class="board" aria-labelledby="board-h">
  <div class="wrap">
    <div class="board-head">
      <h2 id="board-h">今日出爐</h2>
      <p>蝦皮下單後 3 天內出貨</p>
    </div>
    <div class="menu-grid">
{menu_board(pre, "h3")}
    </div>
    <p class="board-foot"><a href="menu.html">看每一款的介紹與保存方式</a></p>
  </div>
</section>

<section class="occasions wrap" aria-labelledby="occ-h">
  <h2 id="occ-h" class="sec-h">送給誰，挑哪一盒</h2>
  <div class="occ">
    <figure class="occ-img"><img src="images/tart-box.jpg" alt="粉色提盒裝的夏威夷豆塔禮盒" loading="lazy" width="800" height="800"></figure>
    <div class="occ-text">
      <h3>拜訪長輩、親友</h3>
      <p>夏威夷豆塔 10 入粉色提盒。提著就能出門，打開來整齊漂亮，不用再另外包裝。</p>
      <a class="text-link" href="products/macadamia-tart.html">夏威夷豆塔介紹</a>
    </div>
  </div>
  <div class="occ occ-rev">
    <figure class="occ-img"><img src="images/almond-photo.jpg" alt="木盤上的杏仁船餅，單片包裝適合辦公室分享" loading="lazy" width="1000" height="1000"></figure>
    <div class="occ-text">
      <h3>辦公室分享、團購</h3>
      <p>杏仁船餅、夏威夷豆塔都是單片或單顆包裝，大家各拿一片不用分。杏仁船餅 40 片附禮盒，每片 NT$14。</p>
      <a class="text-link" href="journal/office-group-order-guide.html">辦公室團購怎麼訂</a>
    </div>
  </div>
  <div class="occ">
    <figure class="occ-img"><img src="images/box24.jpg" alt="夏威夷豆塔 24 入豪華提盒" loading="lazy" width="800" height="800"></figure>
    <div class="occ-text">
      <h3>公司送客戶、企業贈禮</h3>
      <p>12 入禮盒或 24 入豪華提盒。數量多請先聊聊，我們確認產能後回覆出貨日。</p>
      <a class="text-link" href="gifts.html">看送禮指南</a>
    </div>
  </div>
</section>

<section class="note-band">
  <div class="wrap note">
    <p class="note-big">烤多少，<br>賣多少。</p>
    <p>小小花在台中，小量手工製作，每天出爐的數量有限。把心力放在烤箱前，點心烤好、包好，就準時寄出。想吃的時候，到蝦皮賣場下單就好。</p>
  </div>
</section>

""" + reviews_html() + """
<section class="wrap journal-teaser" aria-labelledby="jt-h">
  <h2 id="jt-h" class="sec-h">烘焙日誌</h2>
  <div class="jt-list">
""" + "".join(f"""    <a class="jt" href="journal/{a['slug']}.html">
      <img src="images/{a['img']}" alt="{a.get('img_alt', a['title'])}" loading="lazy" width="600" height="600">
      <span class="jt-title">{a['title']}</span>
      <span class="jt-desc">{a['desc']}</span>
    </a>
""" for a in ARTICLES[:4]) + """  </div>
  <p class="more-link"><a class="text-link" href="journal.html">看全部文章</a></p>
</section>
"""
home += footer("index.html")
pages["index.html"] = home

# ---------------- 今日出爐（商品總覽） ----------------
pre = ""
mp = head("菜單與價格｜夏威夷豆塔・牛軋餅・杏仁船餅｜小小花手工烘焙坊",
          "小小花手工烘焙坊全部商品：夏威夷豆塔（10入、12入、24入、單顆）、牛軋餅（16、24、40片）、杏仁船餅、鹽牛軋餅。價格與蝦皮購買連結。",
          "menu.html", graph(BRAND_LD, {"@type": "ItemList", "name": "小小花手工烘焙坊 商品",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": product_ld(p)} for i, p in enumerate(PRODUCTS)]},
            crumbs_ld([("首頁", ""), ("今日出爐", "menu.html")])))
mp += header("menu.html")
mp += f"""
<section class="page-head wrap">
  <h1>今日出爐</h1>
  <p>點商品名稱看介紹與保存方式，點價格旁的按鈕到蝦皮下單。</p>
</section>
<section class="board board-page">
  <div class="wrap menu-grid">
{menu_board(pre)}
  </div>
</section>
{compare_table()}
<section class="wrap prod-list">
""" + "".join(f"""  <article class="prod">
    <a href="products/{p['slug']}.html" class="prod-img"><img src="images/{p['img']}" alt="{alt_of(p['img'], p['name'])}" loading="lazy" width="800" height="800"></a>
    <div class="prod-text">
      <h2><a href="products/{p['slug']}.html">{p['name']}</a></h2>
      <p class="prod-tag">{p['tagline']}</p>
      <p>{p['intro']}</p>
      <p class="prod-meta">適合：{p['good_for']}・{price_txt(p)}</p>
      <div class="prod-cta">{'<span class="m-soldout">暫時售完</span>' if p.get('soldout') else f'<a class="btn btn-sm" href="{p["options"][0][2]}" rel="noopener">蝦皮購買</a>'}<a class="text-link" href="products/{p['slug']}.html">完整介紹</a></div>
    </div>
  </article>
""" for p in PRODUCTS) + "</section>\n"
mp += footer("menu.html")
pages["menu.html"] = mp

# ---------------- 商品頁 ----------------
for p in PRODUCTS:
    path = f"products/{p['slug']}.html"; pre = "../"
    v = p.get("video")
    v_ld = [{"@type": "VideoObject", "name": v["name"], "description": v["desc"], "uploadDate": v["date"] + "T09:00:00+08:00",
             "duration": v["dur"], "thumbnailUrl": f"{SITE}/images/{v['poster']}", "contentUrl": f"{SITE}/{v['src']}",
             "embedUrl": f"{SITE}/{path}"}] if v else []
    h = head(f"{p['seo_title']}｜小小花手工烘焙坊", p["seo_desc"],
             path, graph(product_ld(p), crumbs_ld([("首頁", ""), ("今日出爐", "menu.html"), (p['name'], path)]), *v_ld), og_img='og-tart.jpg' if p['slug']=='macadamia-tart' else p['img'])
    h += header(path)
    gal = "".join(f'<img src="../images/{g}" alt="{alt_of(g, p["name"])}" loading="lazy" width="600" height="600">' for g in p["gallery"])
    opts = "".join(f'<li><span class="m-opt">{n}</span><span class="m-dots" aria-hidden="true"></span><span class="m-price">NT${pr}</span>'
                   + ('<span class="m-soldout">暫時售完</span>' if p.get("soldout") else f'<a class="btn btn-sm" href="{u}" rel="noopener">購買</a>') + '</li>' for n, pr, u in p["options"])
    if p.get("soldout"):
        opts += '<li class="m-note">這款目前暫時售完。<a href="macadamia-tart.html">先看夏威夷豆塔</a>，單顆和 10、12 入禮盒都有。</li>'
    others = "".join(f'<a class="jt" href="{o["slug"]}.html"><img src="../images/{o["img"]}" alt="{alt_of(o["img"], o["name"])}" loading="lazy" width="600" height="600"><span class="jt-title">{o["name"]}</span><span class="jt-desc">{o["tagline"]}</span></a>' for o in PRODUCTS if o is not p)
    h += f"""
<nav class="crumbs wrap" aria-label="目前位置"><a href="../index.html">首頁</a> / <a href="../menu.html">今日出爐</a> / <span>{p['name']}</span></nav>
<section class="wrap pd">
  <figure class="pd-photo"><img src="../images/{p['img']}" alt="{p['name']}，{p['tagline']}" width="900" height="900"></figure>
  <div class="pd-text">
    <h1>{p.get('h1', p['name'])}</h1>
    <p class="pd-tag">{p['tagline']}</p>
    <p class="pd-intro">{p['intro']}</p>
    <ul class="pd-points">{''.join(f'<li>{d}</li>' for d in p['detail'])}</ul>
    <div class="pd-buy">
      <h2>規格與價格</h2>
      <ul class="m-opts m-opts-buy">{opts}</ul>
      <p class="small">價格以蝦皮賣場頁面為準。數量多或指定日期，請先在蝦皮聊聊詢問。</p>
    </div>
  </div>
</section>
<section class="wrap pd-more">
  <div><h2>適合的場合</h2><p>{p['good_for']}</p></div>
  <div><h2>保存方式</h2><p>{p['keep']}</p></div>
  <div><h2>出貨</h2><p>蝦皮下單後 3 天內出貨。需要指定日期請在訂單備註寫明。</p></div>
</section>
{''.join(f'<section class="wrap pd-qa"><h2 class="sec-h">{q}</h2>' + ''.join(f'<p>{t}</p>' for t in ans) + '</section>' for q, ans in p.get('qa', []))}{f'<section class="wrap pd-gal">{gal}</section>' if gal else ''}
{f"""<section class="wrap pd-video"><h2 class="sec-h">{v.get('h2', '看看怎麼做')}</h2><video{' class="wide"' if v.get('w', 540) > v.get('h', 960) else ''} controls playsinline preload="none" poster="../images/{v['poster']}" width="{v.get('w', 540)}" height="{v.get('h', 960)}"><source src="../{v['src']}" type="video/mp4"></video><p class="small">{v['desc']}</p></section>""" if v else ''}
{(lambda rel: f'<section class="wrap journal-teaser"><h2 class="sec-h">延伸閱讀</h2><div class="jt-list">' + "".join(card(f"../journal/{a['slug']}.html", f"../images/{a['img']}", a['title'], a['desc'], a.get('img_alt')) for a in rel) + '</div></section>' if rel else '')([a for a in ARTICLES if p in mentions(a)][:3])}
<section class="wrap journal-teaser"><h2 class="sec-h">也可以搭配</h2><div class="jt-list">{others}</div></section>
"""
    h += footer(path)
    pages[path] = h

# ---------------- 送禮指南 ----------------
pre = ""
g = head("台中伴手禮禮盒推薦與價格｜送長輩、同事、客戶怎麼挑｜小小花手工烘焙坊",
         "台中伴手禮禮盒多少錢？夏威夷豆塔 10 入提盒 NT$390、12 入禮盒 NT$499、24 入豪華提盒 NT$999，杏仁船餅 40 片附禮盒 NT$560、單顆豆塔 NT$39。依送長輩、同事、客戶整理份量建議與訂購方式。",
         "gifts.html", graph(BRAND_LD, crumbs_ld([("首頁", ""), ("送禮指南", "gifts.html")])))
g += header("gifts.html")
rows = [("拜訪長輩、親友", "夏威夷豆塔 10 入粉色提盒", "NT$390", "macadamia-tart", "tart-box.jpg", "提盒拿著好看，豆塔一顆約 30 克，長輩吃也不會太大塊。"),
        ("辦公室分享（10～20 人）", "單顆夏威夷豆塔，一人一顆", "NT$39 起", "macadamia-tart", "tart-board.jpg", "每顆單獨包裝，一人拿一顆不用分。10 人約 NT$390，也可以直接選 10 入提盒。"),
        ("辦公室分享（20～40 人）", "杏仁船餅 40 片附禮盒", "NT$560", "almond-boat", "almond.jpg", "每片單獨包裝，每片 NT$14。放在茶水間大家自己拿，40 人每人一片、20 人每人兩片。"),
        ("公司送客戶", "夏威夷豆塔 12 入禮盒", "NT$499", "macadamia-tart", "tart-12.jpg", "粉綠色禮盒，正式又不俗氣。數量多請提早一週聊聊確認出貨。"),
        ("重要客戶、大型聚會", "夏威夷豆塔 24 入豪華提盒", "NT$999", "macadamia-tart", "box24.jpg", "最大份量的提盒，適合多人分享或重要場合。"),
        ("想先試吃、婚禮小物", "單顆豆塔、杏仁船餅", "NT$18 起", "almond-boat", "almond-photo.jpg", "都是單片或單顆包裝，可以各買幾個先嚐，也適合當小物分送。")]
g += """
<section class="page-head wrap">
  <h1>送禮指南</h1>
  <p>同樣是伴手禮，送長輩、送同事、送客戶，適合的點心不一樣。依對象和人數，挑一盒剛好的。</p>
</section>
<section class="wrap gift-table">
""" + "".join(f"""  <article class="gift">
    <img src="images/{im}" alt="{alt_of(im, pick)}" loading="lazy" width="600" height="600">
    <div>
      <h2>{who}</h2>
      <p class="gift-pick"><a href="products/{slug}.html">{pick}</a><span>{price}{"（暫時售完）" if any(x["slug"] == slug and x.get("soldout") for x in PRODUCTS) else ""}</span></p>
      <p>{why}</p>
    </div>
  </article>
""" for who, pick, price, slug, im, why in rows) + f"""</section>
<section class="board board-page" aria-labelledby="price-h">
  <div class="wrap">
    <div class="board-head"><h2 id="price-h">全部禮盒與價格一覽</h2><p>價格以蝦皮賣場頁面為準</p></div>
    <div class="menu-grid">
{menu_board(pre, "h3")}
    </div>
  </div>
</section>
<section class="wrap pd-more">
  <div><h2>平常送禮：提早 3 天</h2><p>蝦皮下單後 3 天內出貨。送禮日前至少 3 天下單，再加上運送時間。</p></div>
  <div><h2>數量多：提早一週</h2><p>公司送客戶、團購一次訂幾十盒，建議提早一週在蝦皮聊聊，確認產能和出貨日。</p></div>
  <div><h2>過年送禮</h2><p>2027 除夕是 2/5，蝦皮下單後 3 天內出貨。<a class="text-link" href="journal/lunar-new-year-gift-guide.html">看過年送禮時程表</a></p></div>
</section>
<section class="note-band">
  <div class="wrap note">
    <p class="note-big">數量多？<br>先聊聊再下單。</p>
    <div><p>手工點心每天產量有限。公司贈禮、團購需要一次訂比較多，請在蝦皮聊聊告訴我們品項、數量和希望收到的日期，確認產能後回覆出貨時間。</p>
    <a class="btn" href="{SHOP}" rel="noopener">到蝦皮聊聊</a></div>
  </div>
</section>
"""
g += read_more(["how-to-choose-taichung-gift", "year-end-corporate-gift-box", "office-group-order-guide"])
g += footer("gifts.html")
pages["gifts.html"] = g

# ---------------- 日誌列表與文章 ----------------
j = head("烘焙日誌｜伴手禮挑選與團購小知識｜小小花手工烘焙坊",
         "小小花手工烘焙坊的烘焙日誌：" + "、".join(a["title"].split("？")[0].split("｜")[0] for a in ARTICLES[:4]) + "等送禮、團購與保存小知識。", "journal.html",
         graph(BRAND_LD, crumbs_ld([("首頁", ""), ("烘焙日誌", "journal.html")])))
j += header("journal.html")
j += """<section class="page-head wrap"><h1>烘焙日誌</h1><p>送禮、團購、保存，烤箱旁邊想到的事，寫下來給你參考。</p></section>
<section class="wrap journal-teaser"><div class="jt-list">""" + "".join(f"""
  <a class="jt" href="journal/{a['slug']}.html"><img src="images/{a['img']}" alt="{a.get('img_alt', a['title'])}" loading="lazy" width="600" height="600"><span class="jt-title">{a['title']}</span><span class="jt-desc">{a['desc']}</span></a>""" for a in ARTICLES) + "</div></section>\n"
j += footer("journal.html")
pages["journal.html"] = j

def render_body(body, link_pre="../"):
    """內文第一次提到商品名稱時，自動連到商品頁（標題不加連結）。"""
    done = set()
    def link(t):
        for p in PRODUCTS:
            nm = SHORT[p["slug"]]
            if p["slug"] not in done and name_re(p["slug"]).search(t):
                t = name_re(p["slug"]).sub(f'<a href="{link_pre}products/{p["slug"]}.html">{nm}</a>', t, count=1); done.add(p["slug"])
        return t
    out = []
    for kind, val in body:
        if kind in ("h2", "h3"): out.append(f"<{kind}>{val}</{kind}>")
        elif kind == "p": out.append(f"<p>{link(val)}</p>")
        elif kind == "table":
            hd, *rows = val
            out.append('<div class="cmp-scroll"><table class="post-table"><thead><tr>' + "".join(f'<th scope="col">{c}</th>' for c in hd) + '</tr></thead><tbody>'
                       + "".join('<tr><th scope="row">' + r[0] + '</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>')
        else: out.append(f"<{kind}>" + "".join(f"<li>{link(x)}</li>" for x in val) + f"</{kind}>")
    return "\n".join(out)

for a in ARTICLES:
    path = f"journal/{a['slug']}.html"
    mod = a.get("updated", a["date"])
    h = head(f"{a['title']}｜小小花手工烘焙坊", a["desc"], path,
             graph({"@type": "BlogPosting", "headline": a["title"], "description": a["desc"],
                    "image": f"{SITE}/images/{a['img']}", "inLanguage": "zh-Hant-TW",
                    "datePublished": a["date"] + "T09:00:00+08:00", "dateModified": mod + "T09:00:00+08:00",
                    "author": {"@type": "Organization", "name": "小小花手工烘焙坊", "url": f"{SITE}/about.html"},
                    "publisher": {"@id": f"{SITE}/#brand"},
                    # 只用 @id 指向商品頁的 Product，避免文章頁出現缺價格的 Product（Search Console 會報「產品摘要」錯誤）
                    "about": [{"@id": f"{SITE}/products/{p['slug']}.html#product"} for p in mentions(a)],
                    "mainEntityOfPage": f"{SITE}/{path}"},
                   BRAND_LD,
                   crumbs_ld([("首頁", ""), ("烘焙日誌", "journal.html"), (a["title"], path)])),
             og_img=a["img"], og_type="article", published=a["date"], modified=mod)
    h += header(path)
    h += f"""
<nav class="crumbs wrap" aria-label="目前位置"><a href="../index.html">首頁</a> / <a href="../journal.html">烘焙日誌</a> / <span>{a['title']}</span></nav>
<article class="post">
  <header class="post-head wrap-narrow">
    <h1>{a['title']}</h1>
    <p class="post-lead">{a['desc']}</p>
    <p class="post-date">{int(a['date'][:4])} 年 {int(a['date'][5:7])} 月 {int(a['date'][8:])} 日</p>
{buy_bar(mentions(a))}
  </header>
  <figure class="post-photo wrap-narrow"><img src="../images/{a['img']}" alt="{a.get('img_alt', a['title'])}" width="900" height="900" fetchpriority="high"></figure>
  <div class="post-body wrap-narrow">
{render_body(a['body'])}
    <p class="post-cta"><a class="btn" href="{SHOP}" rel="noopener">到蝦皮賣場看看</a></p>
  </div>
</article>
{(lambda rel: f'<section class="wrap journal-teaser"><h2 class="sec-h">文中提到的點心</h2><div class="jt-list">' + "".join(buy_card(p) for p in rel) + '</div></section>' if rel else '')(mentions(a))}
<section class="wrap journal-teaser"><h2 class="sec-h">延伸閱讀</h2><div class="jt-list">{"".join(card(f"{o['slug']}.html", f"../images/{o['img']}", o['title'], o['desc'], o.get('img_alt')) for o in related(a))}</div></section>
"""
    h += footer(path)
    pages[path] = h

# ---------------- 關於 ----------------
ab = head("關於小小花手工烘焙坊｜台中的手工烘焙小店", "小小花手工烘焙坊在台中，塔皮、內餡、餅皮都自己做，小量手工製作。招牌夏威夷豆塔，在蝦皮賣場「小小花手工烘焙」販售。",
          "about.html", graph(BRAND_LD, crumbs_ld([("首頁", ""), ("關於小小花", "about.html")])))
ab += header("about.html")
ab += f"""
<section class="page-head wrap"><h1>關於小小花</h1></section>
<section class="wrap about">
  <figure><img src="images/tart-board.jpg" alt="剛出爐的夏威夷豆塔" width="800" height="520"></figure>
  <div class="about-text">
    <p class="note-big">手工的，就慢慢來。</p>
    <p>小小花手工烘焙坊在台中，是一間小小的手工烘焙坊。塔皮、內餡、餅皮都自己做，每天小量出爐，所以每日限量。</p>
    <p>每一批都在烤箱前看著出爐，再仔細包裝、準時寄出。想吃的時候，到蝦皮賣場「小小花手工烘焙」下單就好。</p>
    <p>我們相信一盒好吃的點心，就是最直接的心意：送長輩、謝謝同事，或是犒賞努力了一整天的自己。</p>
    <p>從 2016 年起，就陸續有吃過的朋友在 Facebook 粉絲專頁留下評價，目前 27 則評論、100% 推薦。很多人第一次認識小小花，就是從一顆夏威夷豆塔開始。</p>
  </div>
</section>
<section class="wrap pd-more">
  <div><h2>我們做的點心</h2><p>招牌是夏威夷豆塔：整顆夏威夷豆鋪滿酥脆塔皮，有 10 入提盒、12 入禮盒、24 入豪華提盒和單顆。另有單片密封的牛軋餅、杏仁船餅和鹽牛軋餅，適合辦公室分享和團購。<a class="text-link" href="menu.html">看全部商品</a></p></div>
  <div><h2>在哪裡買</h2><p>請到蝦皮賣場「小小花手工烘焙」下單，我們從台中手工現烤後寄出，下單後 3 天內出貨，可選 7-ELEVEN 或萊爾富超商取貨。</p></div>
  <div><h2>聯絡我們</h2><p>大量訂購、指定日期或任何問題，歡迎在蝦皮聊聊或 Facebook 粉絲專頁私訊我們。</p></div>
</section>
<section class="wrap pd-more">
  <div><h2>每天手工現烤</h2><p>小量製作，新鮮出爐後包裝寄出，下單後 3 天內出貨。</p></div>
  <div><h2>送禮不用再包</h2><p>夏威夷豆塔附提盒或禮盒，牛軋餅 40 片附禮盒和提袋。</p></div>
  <div><h2>大量訂購先聊聊</h2><p>公司贈禮、團購請先在蝦皮聊聊，確認產能後回覆出貨日。</p></div>
</section>
""" + reviews_html()
ab += footer("about.html")
pages["about.html"] = ab

# ---------------- 常見問題 ----------------
fq = head("常見問題｜價格、出貨、保存、大量訂購｜小小花手工烘焙坊", "小小花手工烘焙坊常見問題：商品價格、在哪裡買、多久出貨、可以試吃嗎、婚禮小物推薦、過年送禮什麼時候訂、牛軋餅保存多久、運費與退貨。",
          "faq.html", graph(faq_ld(FAQ), crumbs_ld([("首頁", ""), ("常見問題", "faq.html")])))
fq += header("faq.html")
fq += """<section class="page-head wrap"><h1>常見問題</h1><p>找不到答案，歡迎在蝦皮聊聊或 Facebook 粉絲頁私訊。</p></section>
<section class="wrap-narrow faq">""" + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ) + "</section>\n" + read_more(["lunar-new-year-gift-guide", "how-to-store-handmade-cookies", "wedding-favor-snack-budget"])
fq += footer("faq.html")
pages["faq.html"] = fq

# ---------------- 輸出 ----------------
_newest = max(a["date"] for a in ARTICLES)
_base = max(_newest, SITE_UPDATED)
LASTMOD = {"index.html": _base, "journal.html": _base,
           # 個別頁面內容有改時，在這裡記日期
           "gifts.html": "2026-12-31", "faq.html": "2026-12-31", "products/salted-nougat.html": "2026-12-10",
           "products/nougat-cracker.html": "2026-12-15", "products/almond-boat.html": "2026-12-08"}
LASTMOD.update({f"journal/{a['slug']}.html": a.get("updated", a["date"]) for a in ARTICLES})
# 2027-01-01 起，頁面外觀由 design/ 產生：這裡的 pages 只提供每頁的標題、描述、分享標記和結構化資料。
import re, sys
sys.path.insert(0, str(_here / "design"))
sys.dont_write_bytecode = True
import live
OUT = ROOT
pages = live.render(globals())
def _imgs(html):
    seen = []
    for m in re.findall(r'<img [^>]*?src="(?:\.\./)*((?:img|images)/[^"]+)"', html):
        if not re.search(r"logo|-s\.webp|/m\d\.webp", m) and m not in seen: seen.append(m)
    return seen
from html import escape as _esc
def _vids(path):
    for pr in PRODUCTS:
        v = pr.get("video")
        if v and path == f"products/{pr['slug']}.html":
            return (f"<video:video><video:thumbnail_loc>{SITE}/images/{v['poster']}</video:thumbnail_loc><video:title>{_esc(v['name'])}</video:title>"
                    f"<video:description>{_esc(v['desc'])}</video:description><video:content_loc>{SITE}/{v['src']}</video:content_loc>"
                    f"<video:duration>{int(v['dur'][2:-1])}</video:duration><video:publication_date>{v['date']}T09:00:00+08:00</video:publication_date></video:video>")
    return ""
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n' +
    "".join(f"  <url><loc>{SITE}/{'' if p=='index.html' else p}</loc><lastmod>{max(LASTMOD.get(p, SITE_UPDATED), SITE_UPDATED) if not p.startswith('journal/') else LASTMOD[p]}</lastmod>"
            + "".join(f"<image:image><image:loc>{SITE}/{i}</image:loc></image:image>" for i in _imgs(html)[:10]) + _vids(p) + "</url>\n"
            for p, html in pages.items()) + "</urlset>\n", encoding="utf-8")
# sitemap.txt：純文字版網址清單（每行一個網址）。Search Console 對 sitemap.xml 一直顯示「無法擷取」，
# 多交一份最簡單的格式當備案。
(ROOT / "sitemap.txt").write_text("".join(f"{SITE}/{'' if p=='index.html' else p}\n" for p in pages), encoding="utf-8")
# robots.txt 放在 repo 根目錄（網域根目錄才有效），這裡不再產生。

# llms.txt：給 ChatGPT、Perplexity 等 AI 搜尋讀的網站摘要（https://llmstxt.org 格式）
def _price(o): return f"NT${o[1]:,}"
llms = ["# 小小花手工烘焙坊", "",
        f"> 台中的手工烘焙坊，網路販售。主打{'、'.join(x['name'] for x in PRODUCTS if not x.get('soldout'))}，在蝦皮賣場「小小花手工烘焙」下單，下單後 3 天內出貨。適合送長輩、辦公室分享、團購與企業贈禮。", "",
        f"- 蝦皮賣場：{SHOP}", "- 大量訂購、指定日期：請在蝦皮聊聊或 Facebook 粉絲頁私訊", "",
        "## 商品"]
for pr in PRODUCTS:
    llms.append(f"- [{pr['name']}{'（暫時售完）' if pr.get('soldout') else ''}]({SITE}/products/{pr['slug']}.html)：{pr['tagline']}。規格：" + "、".join(f"{o[0]} {_price(o)}" for o in pr["options"]) + (f"。保存：常溫 {pr['shelf']}" if pr.get("shelf") else "") + f"。適合：{pr['good_for']}。")
llms += ["", "## 頁面",
         f"- [全部點心與價格]({SITE}/menu.html)", f"- [送禮挑選]({SITE}/gifts.html)", f"- [企業與大量訂購]({SITE}/bulk.html)",
         f"- [訂購與保存]({SITE}/order.html)", f"- [客人怎麼說]({SITE}/reviews.html)",
         f"- [常見問題]({SITE}/faq.html)", f"- [品牌故事]({SITE}/about.html)", "", "## 烘焙日誌"]
llms += [f"- [{a['title']}]({SITE}/journal/{a['slug']}.html)：{a['desc']}" for a in ARTICLES]
llms += ["", "## 常見問題"] + [f"- {q} {a}" for q, a in FAQ]
(ROOT / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")

# ---------------- ChatGPT 商品資料檔（OpenAI Business Hub 用，2027-01-01） ----------------
# 規格：https://developers.openai.com/commerce/specs/file-upload/products 。售完的不列。網址要在官網網域，所以連商品頁，商品頁再到蝦皮。
import csv, io
FEED_IMG = {("macadamia-tart", 0): "tart-box.jpg", ("macadamia-tart", 1): "tart-12.jpg", ("macadamia-tart", 2): "box24.jpg",
            ("macadamia-tart", 3): "tart-single.jpg", ("almond-boat", 0): "almond-photo.jpg", ("almond-boat", 1): "almond-photo.jpg"}
_f = io.StringIO()
_w = csv.writer(_f, lineterminator="\n")
_w.writerow("item_id title description url brand seller_name image_url availability price target_countries group_id listing_has_variations variant_dict condition product_category".split())
for pr in PRODUCTS:
    if pr.get("soldout"): continue
    for i, (n, price, _) in enumerate(pr["options"]):
        _w.writerow([f"{pr['slug']}-{i+1}", f"小小花 {pr['name']} {n}", f"{pr['intro']}規格：{n}。{'常溫可以放 ' + pr['shelf'] if pr.get('shelf') else '常溫保存'}，{'含堅果、麩質、奶、蛋' if pr['slug'] == 'macadamia-tart' else '含堅果'}。在蝦皮賣場「小小花手工烘焙」下單，下單後 3 天內出貨。",
                     f"{SITE}/products/{pr['slug']}.html", "小小花手工烘焙坊", "小小花手工烘焙坊", f"{SITE}/images/{FEED_IMG[(pr['slug'], i)]}",
                     "in_stock", f"{price}.00 TWD", '["TW"]', pr["slug"], "true", json.dumps({"規格": n}, ensure_ascii=False), "new", "食品 > 烘焙點心 > 禮盒"])
(ROOT / "chatgpt-products.csv").write_text(_f.getvalue(), encoding="utf-8")
print("built", len(pages), "pages")
