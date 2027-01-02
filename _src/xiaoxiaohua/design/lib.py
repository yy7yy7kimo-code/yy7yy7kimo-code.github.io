# -*- coding: utf-8 -*-
DATA={}  # live.py 會放進 build.py 的資料
SH='https://shopee.tw/product/12494/'
SHOP='https://shopee.tw/yy7yy7kimo';FB='https://www.facebook.com/yy7yy7kimo'
L=dict(s1=SH+'1665727',s10=SH+'134098',s12=SH+'134073',s24=SH+'51524156',boat=SH+'1138396690')
NAV=[('menu.html','全部點心'),('gifts.html','送禮挑選'),('bulk.html','企業訂購'),('about.html','品牌故事'),('journal.html','烘焙日誌')]
NAV2=[('reviews.html','客人怎麼說'),('order.html','訂購與保存'),('faq.html','常見問題')]
def buy(label,price,url,cls=''): return f'<a class="buy {cls}" href="{url}"><span>{label}</span><b>NT${price:,}</b></a>'
def head(title,desc,cur,root,home=False,cls=''):
    c=lambda u:' aria-current="page"' if u==cur else ''
    a=lambda l:''.join(f'<a href="{root}{u}"{c(u)}>{t}</a>' for u,t in l)
    return f'''<!doctype html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
@@HEAD@@
<link rel="stylesheet" href="{root}site.css?v=@@V@@">
</head>
<body class="{'home' if home else 'inner'} {cls}">
<script>document.documentElement.classList.add('js')</script>
<a class="skip" href="#main">跳到主要內容</a>
<header class="top" id="top">
  <button class="burger" type="button" aria-expanded="false" aria-controls="nav">選單</button>
  <nav id="nav" aria-label="主選單"><div class="n1">{a(NAV)}</div><div class="n2">{a(NAV2)}</div></nav>
  <a class="logo" href="{root}index.html" aria-label="小小花手工烘焙坊首頁"><img src="{root}img/logo.webp" alt="小小花 Little Flower" width="318" height="147"></a>
  <a class="shop" href="{SHOP}">到蝦皮選購</a>
</header>
<main id="main">
'''
def foot(root,dock=True):
    g=lambda l:'<div>'+''.join(f'<a href="{root+u}">{t}</a>' for u,t in l)+'</div>'
    w=lambda l:''.join(f'<a href="{u}">{t}</a>' for u,t in l)
    return f'''</main>
<footer class="end">
  <p class="motto"><span>小小花，</span><span>替你把幸福帶回家。</span></p>
  <nav aria-label="頁尾">{g([('products/macadamia-tart.html','夏威夷豆塔'),('products/almond-boat.html','杏仁船餅'),('menu.html','全部點心與價格'),('gifts.html','送禮挑選'),('bulk.html','企業與大量訂購')])}{g([('about.html','品牌故事'),('reviews.html','客人怎麼說'),('journal.html','烘焙日誌'),('order.html','訂購與保存'),('faq.html','常見問題')])}</nav>
  <p class="social">{w([(SHOP,'蝦皮賣場'),(FB,'Facebook'),('https://www.instagram.com/xiaoxian9681/','Instagram'),('https://www.threads.com/@xiaoxian9681','Threads'),('https://www.youtube.com/@littleflowerbakery','YouTube')])}</p>
  <small>© 小小花手工烘焙坊，台中<a class="pv" href="{root}privacy.html">隱私說明</a></small>
</footer>
'''+(f'<a class="dock" href="{root}index.html#box"><span>夏威夷豆塔禮盒</span><b>NT$390 起</b></a>\n' if dock else '')+f'<script src="{root}site.js?v=@@V@@"></script>\n</body>\n</html>\n'
def ph(cap,h1,lead='',extra=''):
    return f'<header class="ph"><h1>{h1}</h1>'+(f'<p class="lead">{lead}</p>' if lead else '')+extra+'</header>\n'
def crumbs(root,mid,cur): return f'<nav class="crumb" aria-label="目前位置"><a href="{root}index.html">首頁</a>'+''.join(f'<a href="{root}{u}">{t}</a>' for u,t in mid)+f'<span>{cur}</span></nav>\n'
ROWS=dict(s1=1,s10=10,s12=12,s24=24)
import json as _json, os as _os, datetime as _dt
STOCK=_json.load(open(_os.path.join(_os.path.dirname(__file__),'stock.json'),encoding='utf-8'))
# 除夕倒數用真日子；本週可接盒數看 stock.json，null 不顯示
def cny_days():
    return max(0,(_dt.date(2027,2,5)-_dt.date.today()).days)
def week_line():
    n=STOCK.get('week_left'); pv=_os.environ.get('XXH_PREVIEW')
    if n is None and not pv: return ''
    if n is None: return '<span class="nb">・本週還可接 <b>12</b> 盒<small>（示意，等實際產量）</small></span>'
    if n<=0: return '<span class="nb">・本週已接滿，現在下單排下一批</span>'
    return f'<span class="nb">・本週還可接 <b>{n}</b> 盒</span>'

def stage(root,h='h2',title='夏威夷豆塔'):
    ALT=dict(s1='單顆獨立包裝的夏威夷豆塔',s10='夏威夷豆塔 10 入粉色提盒',s12='夏威夷豆塔 12 入粉綠色禮盒',s24='夏威夷豆塔 24 入豪華提盒')
    im=lambda k,x='':f'<img data-i="{k}"{x} src="{root}img/{k}.webp" alt="{ALT[k]}" width="1000" height="860">'
    b=lambda k,t,w,hh,on:f'<button type="button" data-k="{k}" aria-pressed="{on}"><img src="{root}img/{k}-s.webp" alt="" width="{w}" height="{hh}"><b>{t}</b></button>'
    art=lambda k,h3,p,unit,lab,pr,on='':f'<article id="{k}"{on}><h3>{h3}</h3><p>{p}</p><div class="row" data-n="{ROWS[k]}"></div>{buy(lab,pr,L[k])}<p class="unit">{unit}</p></article>'
    return f'''<section class="box" id="box" aria-label="挑一盒夏威夷豆塔">
  <div class="view" aria-hidden="true">{im('s1')}{im('s10',' class="on"')}{im('s12')}{im('s24')}</div>
  <div class="side">
    <{h}>{title}</{h}>
    <div class="pick" role="group" aria-label="選數量">{b('s1','單顆',180,125,'false')}{b('s10','10 入',163,150,'true')}{b('s12','12 入',180,116,'false')}{b('s24','24 入',180,138,'false')}</div>
    <div class="items" aria-live="polite">
      {art('s1','單顆','先嚐一顆，再決定送哪一盒。','單顆獨立包裝，約 30 克','選購單顆',39)}
      {art('s10','10 入粉色提盒','拜訪長輩、親友。提著就能送。','<b class="rt">蝦皮買家評價 5.0 分、1,648 則<small>（2026 年 12 月）</small></b>每顆 NT$39，單顆獨立包裝','選購 10 入',390,' class="on"')}
      {art('s12','12 入粉綠色禮盒','送客戶、公司贈禮，大方又好收。','每顆約 NT$42，單顆獨立包裝','選購 12 入',499)}
      {art('s24','24 入豪華提盒','兩層抽屜，送特別要道謝的人。','每顆約 NT$42，單顆獨立包裝。可預購、指定出貨日','選購 24 入',999)}
    </div>
    <p class="note"><span class="nb">下單後 3 天內出貨。</span><span class="nb">不滿意，保存期限內寄回就退款。</span></p>
    <p class="cny"><span class="nb">離除夕 2/5 還有 <b data-cny>{cny_days()}</b> 天</span>{week_line()}</p>
  </div>
</section>
<div hidden>{''.join(f'<img id="m{i}" src="{root}img/m{i}.webp" alt="" loading="lazy">' for i in range(1,6))}</div>
'''
def qa(items,open1=False): return '<div class="qa">'+''.join(f'<details{" open" if open1 and i==0 else ""}><summary>{q}</summary><div>{a if a.startswith("<") else "<p>"+a+"</p>"}</div></details>' for i,(q,a) in enumerate(items))+'</div>'
