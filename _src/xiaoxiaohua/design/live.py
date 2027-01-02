# -*- coding: utf-8 -*-
"""把 build.py 的資料（標題、描述、結構化資料、文章）放進新版設計，輸出到 xiaoxiaohua/。
build.py 最後會呼叫 render(globals())，不用單獨執行。"""
import re,os,sys,html,json,hashlib,pathlib
from urllib.parse import quote
HERE=pathlib.Path(__file__).resolve().parent
# 舊照片（分享縮圖、結構化資料用）對應到新版頁面用的照片；沒列到的就直接用 images/ 的原檔
PIC={'hero.jpg':'photo','tart-board.jpg':'board','tart-box.jpg':'s10','tart-12.jpg':'s12','box24.jpg':'s24','almond-photo.jpg':'macro','almond.jpg':'macro','tart-single.jpg':'wrapped','nougat.jpg':'nougat','salt-nougat.jpg':'salt'}
RENAME=[('今日出爐','全部點心'),('送禮指南','送禮挑選'),('關於小小花"','品牌故事"')]  # 麵包屑名稱跟著新選單
FONT='https://fonts.googleapis.com/css2?'
LAT='<link rel="stylesheet" href="'+FONT+'family=Bodoni+Moda:opsz,wght@11,500&text='+quote('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789$, &')+'&display=swap">'
BIG=re.compile(r'<h[123][^>]*>(.*?)</h[123]>|class="(?:line|lit|q|motto|v)"[^>]*>(.*?)</p>|<blockquote>(.*?)</blockquote>|<b>(.*?)</b>|<nav[^>]*>(.*?)</nav>|class="quotes">(.*?)</ul>|class="sl[^>]*>(.*?)</section>',re.S)
def fonts(h):
    t=''.join(''.join(m) for m in BIG.findall(h))
    t=''.join(sorted(set(re.sub(r'\s','',html.unescape(re.sub('<[^>]+>','',t)))+'0123456789夏威夷豆塔杏仁船餅單顆片包裝入粉色綠提盒禮豪華附')))
    return '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="'+FONT+'family=Noto+Serif+TC:wght@900&text='+quote('小花')+'&display=swap">\n<link rel="stylesheet" href="'+FONT+'family=Noto+Serif+TC:wght@600&text='+quote(t)+'&display=swap">\n'+LAT
def seo(base):
    """原本每頁的 <title> 到分享標記，加上結構化資料，一字不改（只換麵包屑名稱和主題色）。"""
    a=base.index('<title>');b=base.index('<link rel="preconnect"',a)
    ld=re.search(r'<script type="application/ld\+json">.*?</script>',base,re.S)
    x=ld[0] if ld else ''
    for o,n in RENAME: x=x.replace(o,n)
    return base[a:b].replace('#2A3530','#7A1039').rstrip()+'\n@@FONTS@@\n'+x
def faq(body,g):
    items=[]
    for q,a in re.findall(r'<details[^>]*><summary>(.*?)</summary>(.*?)</details>',body,re.S):
        items.append((html.unescape(re.sub('<[^>]+>','',q)).strip(),html.unescape(re.sub('<[^>]+>','',a)).strip()))
    return items
def render(g):
    sys.path.insert(0,str(HERE))
    import lib;lib.DATA.update(g)
    from pages import P,add,ph,crumbs,rel
    from lib import buy
    SITE,OUT,base,arts=g['SITE'],g['OUT'],g['pages'],g['ARTICLES']
    img=lambda n:f'img/{PIC[n]}.webp' if n in PIC else 'images/'+n
    sty=lambda n:'background:#F7E3E1'+(';object-fit:contain' if PIC.get(n,'')[:2] in ('s1','s2') else '')
    TRY=lib.L['s1']  # 文章結尾的小入口：單顆豆塔
    for a in arts:
        s=base[f"journal/{a['slug']}.html"];b=g['render_body'](a['body'])
        b=b.replace('<div class="cmp-scroll">','<div class="tw">').replace(' class="post-table"','')
        more='<section class="more"><h2>延伸閱讀</h2><ul class="arts">'+''.join(f'<li><a href="{o["slug"]}.html"><img src="../{img(o["img"])}" alt="" loading="lazy" width="800" height="600" style="{sty(o["img"])}"><b>{o["title"]}</b></a></li>' for o in g['related'](a))+'</ul></section>'
        d=a['date'];up=a.get('updated')
        date=f'{int(d[:4])} 年 {int(d[5:7])} 月 {int(d[8:])} 日'+(f'，{int(up[:4])} 年 {int(up[5:7])} 月 {int(up[8:])} 日更新' if up and up!=d else '')
        # 文章是 Google 帶人進來最多的地方：放一行直接到蝦皮商品頁的連結（售完的不放）
        ps=[q for q in g['mentions'](a) if not q.get('soldout')]
        direct='<p class="post-direct">文中提到的點心，直接到蝦皮：'+'、'.join(f'<a href="{q.get("buy") or q["options"][0][2]}">{q["name"]}</a>' for q in ps)+'</p>' if ps else ''
        add(f"journal/{a['slug']}.html",'','',crumbs('../',[('journal.html','烘焙日誌')],'文章')+f'<article class="post"><h1>{a["title"]}</h1><p class="post-lead">{a["desc"]}</p><p class="post-date">{date}</p>{direct}<figure class="post-photo"><img src="../{img(a["img"])}" alt="{a.get("img_alt",g["alt_of"](a["img"],a["title"]))}" width="800" height="600" style="{sty(a["img"])}" fetchpriority="high"></figure><div class="post-body">{b}{buy("挑一盒夏威夷豆塔",390,"../index.html#box").replace("</b>"," 起</b>")}<p class="try">還沒吃過？<a href="{TRY}">先買單顆嚐嚐，NT$39</a></p></div></article>'+more,cur='journal.html')
    add('journal.html','','',ph('Journal','烘焙日誌','送禮怎麼挑、團購怎麼算、點心怎麼放才香。')+'<section class="jl"><ul class="arts">'+''.join(f'<li><a href="journal/{a["slug"]}.html"><img src="{img(a["img"])}" alt="" width="800" height="600" style="{sty(a["img"])}"><b>{a["title"]}<span>{int(a["date"][:4])} 年 {int(a["date"][5:7])} 月 {int(a["date"][8:])} 日</span></b></a></li>' for a in arts)+'</ul></section>')
    # 新增的三頁，用同一個 head() 產生搜尋和分享標記
    NEW={'bulk.html':('企業與大量訂購｜年節禮盒、公司贈禮、團購｜小小花手工烘焙坊','公司贈禮、團購、婚禮小物大量訂購：夏威夷豆塔禮盒 10 入 NT$390、12 入 NT$499、24 入 NT$999。選盒型、填份數，總價和詢問內容一次整理好。','企業與大量訂購'),
         'reviews.html':('客人怎麼說｜夏威夷豆塔、杏仁船餅評論｜小小花手工烘焙坊','小小花手工烘焙坊 Facebook 粉絲專頁的公開評論節錄，100% 推薦：夏威夷豆塔、杏仁船餅吃過的客人怎麼說。','客人怎麼說'),
         'order.html':('訂購與保存｜出貨、運費、取貨、退貨｜小小花手工烘焙坊','小小花怎麼訂：蝦皮下單後 3 天內出貨，7-ELEVEN、萊爾富取貨運費，手工點心怎麼保存，不滿意怎麼退貨。','訂購與保存'),
         'privacy.html':('隱私說明｜小小花手工烘焙坊','小小花官網用 Google Analytics 看訪客從哪裡來、看了哪些頁。不收姓名、電話，不拿來投廣告，也可以一鍵關掉。','隱私說明')}
    for p,(t,d,n) in NEW.items():
        base[p]=g['head'](t,d,p,g['graph'](g['BRAND_LD'],g['crumbs_ld']([('首頁',''),(n,p)])))
    base['faq.html']=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(g['graph'](g['faq_ld'](faq(P['faq.html'],g)),g['crumbs_ld']([('首頁',''),('常見問題','faq.html')])),ensure_ascii=False)+'</script>',base['faq.html'],count=1,flags=re.S)
    css=''.join((HERE/f).read_text(encoding='utf-8') for f in ('intl.css','extra.css'));js=(HERE/'site.js').read_text(encoding='utf-8')
    # 官網統計：接在 site.js 後面；另外輸出一份 ga.js 給網域最前面那一頁用
    ga=(HERE/'ga.js').read_text(encoding='utf-8').replace('@@GA_ID@@',json.loads((HERE/'ga.json').read_text(encoding='utf-8'))['id'])
    js+='\n'+ga;(OUT/'ga.js').write_text(ga,encoding='utf-8')
    v=hashlib.md5((css+js).encode()).hexdigest()[:8]
    (OUT/'site.css').write_text(css,encoding='utf-8');(OUT/'site.js').write_text(js,encoding='utf-8')
    order=[p for p in base if p in P]+[p for p in P if p not in base]
    assert set(P)==set(base),set(P)^set(base)
    out={}
    for p in order:
        h=P[p].replace('@@HEAD@@',seo(base[p])).replace('@@V@@',v)
        h=h.replace('@@FONTS@@',fonts(h[h.index('<body'):]))
        h=re.sub(r'<a ([^>]*)href="(https?://[^"]+)"',r'<a \1href="\2" rel="noopener"',h)
        f=OUT/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(h,encoding='utf-8');out[p]=h
    # 檢查站內連結和圖片
    bad=[]
    for p,h in out.items():
        for u in re.findall(r'(?:href|src|poster)="([^"#?]+)',h):
            if u.startswith(('http','mailto','data:')): continue
            if not os.path.isfile(os.path.normpath(os.path.join(OUT,os.path.dirname(p),u))): bad.append((p,u))
    if bad: raise SystemExit('連結或圖片找不到：'+str(bad))
    return out
