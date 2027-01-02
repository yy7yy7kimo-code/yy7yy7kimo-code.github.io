# -*- coding: utf-8 -*-
from lib import *
import lib
D=lib.DATA  # build.py 的資料：PRODUCTS、FAQ、ARTICLES
PR={p["slug"]:p for p in D["PRODUCTS"]}
pq=lambda slug:[(q,"".join(a)) for q,a in PR[slug].get("qa",[])]
def vid(slug,h2):
    v=PR[slug]["video"];return f'''<section class="vid"><div><h2>{h2}</h2><p>{v["desc"]}</p></div><video controls playsinline preload="none" poster="../images/{v["poster"]}" width="540" height="960"><source src="../{v["src"]}" type="video/mp4"></video></section>'''
P={}
def add(path,title,desc,body,cur=None,home=False,cls='',dock=True):
    root='../'*path.count('/');P[path]=head(title,desc,cur or path,root,home,cls)+body.replace('{r}',root)+foot(root,dock)
JL=[('lunar-new-year-gift-box-guide','過年禮盒怎麼挑？送長輩、送客戶的 5 個重點'),('macadamia-tart-flavor-guide','夏威夷豆塔是什麼口味？內餡和吃法'),('office-group-order-guide','辦公室團購點心怎麼訂？10 到 40 人份量試算')]
# ---------- home
add('index.html','小小花手工烘焙坊｜台中伴手禮・夏威夷豆塔禮盒','台中手工烘焙坊小小花，手工夏威夷豆塔禮盒，蝦皮下單後 3 天內出貨。',f'''
<section class="hero">
  <h1><span class="name" aria-hidden="true"><i>小</i><i>小</i><i>花</i></span><span class="sub">小小花手工烘焙坊，台中夏威夷豆塔禮盒</span></h1>
  <p class="caps" lang="en"><span>Little Flower</span><span>Taichung, Taiwan</span></p>
  <figure><img src="img/photo.webp" alt="木砧板上剛出爐的夏威夷豆塔，整顆夏威夷豆排滿塔皮" width="1378" height="1349" fetchpriority="high"></figure>
  <div class="say"><p class="line"><span class="nb">為你惦記的人用心做，</span><br><span class="nb">就像你親手送到。</span></p><p class="what">台中手工烘焙的夏威夷豆塔禮盒</p><p class="proof">Facebook 評論 100% 推薦</p></div>
  <a class="go" href="#box">挑一盒</a>
</section>
<section class="made"><p class="lit"><span>塔皮下層，</span><span>鋪杏仁條</span><span>和蔓越莓乾。</span><span>上面一顆一顆，</span><span>排滿整顆夏威夷豆，</span><span>再淋上焦糖。</span></p></section>
{stage('')}
<section class="tease">
  <p class="q"><span>你有沒有發現，</span><span>最愛甜點的人，</span><span>總說自己不愛吃太甜。</span></p>
  <figure class="lastone"><img src="img/last.webp" alt="木砧板旁邊，單獨放著一顆夏威夷豆塔" width="880" height="937" loading="lazy"></figure>
  <p class="q"><span>當盒子剩下最後一塊，</span><span>他總會推到你面前，說：</span><span>「你吃，我不愛吃甜。」</span></p>
  <a class="go" href="about.html">接著讀下去</a>
</section>
<section class="who">
  <h2>這一盒，要送給誰？</h2>
  <ul>
    <li><a href="gifts.html#elder"><b>長輩、親友</b><span>10 入粉色提盒，提著就能出門</span><i>NT$390</i></a></li>
    <li><a href="gifts.html#client"><b>客戶、合作廠商</b><span>12 入粉綠色禮盒，正式又好分</span><i>NT$499</i></a></li>
    <li><a href="gifts.html#office"><b>同事、辦公室</b><span>杏仁船餅 40 片，一人一片剛好</span><i>NT$560</i></a></li>
    <li><a href="gifts.html#wedding"><b>婚禮小物</b><span>單片包裝，不用再分裝</span><i>NT$14 起</i></a></li>
  </ul>
  <a class="go" href="gifts.html">告訴我人數，幫你算好</a>
</section>
<section class="mac">
  <figure><img src="img/macro.webp" alt="木盤上的杏仁船餅，焦糖杏仁片烤成金褐色" width="880" height="750" loading="lazy"></figure>
  <div>
    
    <h2><a href="products/almond-boat.html">杏仁船餅</a></h2>
    <p>船型的餅乾底，鋪上焦糖杏仁片，烤到香脆。單片獨立包裝，<span class="nb">配一杯熱茶剛好。</span></p>
    {buy('選購 40 片附禮盒',560,L['boat'])}
    <p class="unit">每片 NT$14，單買一片 NT$18</p>
  </div>
</section>
<section class="word">
  <blockquote><p><span>「想到豆塔</span><span>就想到小花，</span><span>非常好吃。」</span></p><footer>Facebook 粉絲專頁評論，2021 年 1 月</footer></blockquote>
  <p class="rate">蝦皮買家評價 5.0 分、1,648 則<small>夏威夷豆塔 10入/4入 商品，2026 年 12 月的數字</small></p>
  <a class="go" href="reviews.html">看更多客人的話</a>
</section>
<section class="corp">
  <div><h2>公司送禮，<br>先算好再聊。</h2><p>選盒型、填份數，總價和要問的內容一次整理好，直接貼到蝦皮聊聊。</p><a class="go" href="bulk.html">試算企業訂購</a></div>
  <img src="img/s12.webp" alt="夏威夷豆塔 12 入粉綠色禮盒" width="1000" height="860" loading="lazy">
</section>
<section class="info">
  <div><h2>訂購之前</h2>
  <dl>
    <div><dt>出貨</dt><dd>蝦皮下單後 3 天內出貨，可選 <span class="nb">7-ELEVEN</span> 或萊爾富取貨。</dd></div>
    <div><dt>保存</dt><dd>豆塔常溫可以放 15 天。放陰涼乾燥處就好。</dd></div>
    <div><dt>退貨</dt><dd>不滿意，保存期限內寄回，直接退款。</dd></div>
  </dl><a class="go" href="order.html">訂購與保存說明</a></div>
  <div><h2>烘焙日誌</h2><ul>{''.join(f'<li><a href="journal/{u}.html">{t}</a></li>' for u,t in JL)}</ul><a class="go" href="journal.html">看全部文章</a></div>
</section>
''',home=True)
# ---------- story
SL=lambda cls,lines,extra='':f'<section class="sl {cls}">{extra}<p>'+''.join(f'<span>{l}</span>' for l in lines)+'</p></section>'
LP=lambda cls,lines,alt:f'<section class="sl pic {cls}"><figure><img src="img/last.webp" alt="{alt}" width="880" height="937" loading="lazy"></figure><p>'+''.join(f'<span>{l}</span>' for l in lines)+'</p></section>'
add('about.html','品牌故事｜小小花手工烘焙坊','最愛甜點的人，總說自己不愛吃太甜。小小花的故事。',f'''
<h1 class="vh">小小花的品牌故事</h1>
<article class="tale">
{SL('s-a',['你有沒有發現，','最愛甜點的人，','總說自己不愛吃太甜。'])}
{LP('s-b',['當盒子剩下最後一塊，','他總會推到你面前，說：','「你吃，我不愛吃甜。」'],'木砧板旁邊，單獨放著一顆夏威夷豆塔')}
{SL('s-c',['你好，我是小小花。','小時候，外號叫螞蟻，','因為我喜歡甜點。','長大才懂，','螞蟻找到糖，','不會自己吃完。','牠會一路扛回家。'],'<img class="ant" src="img/ant.webp" alt="小小花早期的插畫：一隻粉紅色小螞蟻抱著一朵花" width="680" height="680">')}
{SL('s-d',['那年我還是會計，','替整間辦公室訂點心。','後來食安風暴來襲，','沒有人敢再訂團購。','螞蟻少了甜，','怎麼活？'])}
{SL('s-e',['2008 年，我辭掉工作，','從認識一包麵粉學起。','大家說我太天真。','但是，','總要有人把甜點扛回來。'])}
<figure class="full"><img src="img/photo.webp" alt="木砧板上的夏威夷豆塔，整顆夏威夷豆排得滿滿的" width="1378" height="1349" loading="lazy"></figure>
<section class="sl pic p2"><figure><img src="img/wrapped.webp" alt="單顆獨立包裝的夏威夷豆塔" width="1104" height="644" loading="lazy"></figure><p><span>照著我自己愛吃的樣子，</span><span>親手做出每一個甜點，</span><span>分享給你，</span><span>也給那個總說</span><span>不愛吃甜的人。</span></p></section>
{LP('s-h',['這一次，','換你把最後一塊，','推到他面前。'],'')}
<section class="sl s-z"><p class="v"><span>小小花，</span><span>替你把幸福帶回家。</span></p><a class="go" href="products/macadamia-tart.html#s1">看看夏威夷豆塔</a></section>
</article>
<section class="two facts"><div><h2>小小花是誰</h2><p>台中的手工烘焙坊，招牌是夏威夷豆塔。</p><p>2008 年辭掉會計工作，開始學烘焙，後來去上課、考取證照。2015 年在蝦皮開店，一直到現在。</p></div><div><h2>想多認識一點</h2><ul class="lk"><li><a href="products/macadamia-tart.html">豆塔裡面有什麼</a></li><li><a href="reviews.html">客人怎麼說</a></li><li><a href="order.html">訂購、保存和退貨</a></li></ul></div></section>
''',dock=False)
# ---------- menu
def card(cat,href,img,w,h,name,line,price,alt,sold=False,big=False):
    return f'''<li class="{'sold' if sold else ''}{' big' if big else ''}" data-c="{cat}"><a href="{href}"><figure><img src="img/{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy"></figure><h2>{name}</h2><p>{line}</p><p class="pr">{'暫時售完' if sold else price}</p></a></li>'''
add('menu.html','全部點心與價格｜小小花手工烘焙坊','夏威夷豆塔、杏仁船餅的規格、價格、份量一次比較。',ph('All sweets','全部點心','點進去看內餡、份量和保存方式。價格以蝦皮賣場頁面為準。','<div class="chips" role="group" aria-label="篩選"><button type="button" data-f="all" aria-pressed="true">全部</button><button type="button" data-f="gift" aria-pressed="false">送禮盒裝</button><button type="button" data-f="one" aria-pressed="false">單顆單片</button></div>')+f'''
<ul class="grid">
{card('gift one','products/macadamia-tart.html','photo.webp',1378,1349,'夏威夷豆塔','整顆夏威夷豆，一顆一顆排上塔皮','單顆 NT$39，禮盒 NT$390 起','木砧板上的夏威夷豆塔',big=True)}
{card('gift','products/macadamia-tart.html#s10','s10.webp',1000,860,'豆塔 10 入粉色提盒','拜訪長輩、親友','NT$390','粉色提盒')}
{card('gift','products/macadamia-tart.html#s12','s12.webp',1000,860,'豆塔 12 入粉綠色禮盒','送客戶、公司贈禮','NT$499','粉綠色禮盒')}
{card('gift','products/macadamia-tart.html#s24','s24.webp',1000,860,'豆塔 24 入豪華提盒','特別要道謝的人','NT$999','白色蕾絲雙層提盒')}
{card('gift one','products/almond-boat.html','macro.webp',880,750,'杏仁船餅','船型餅乾鋪滿焦糖杏仁片','單片 NT$18，40 片禮盒 NT$560','木盤上的杏仁船餅')}
{card('one','products/nougat-cracker.html','nougat.webp',700,700,'牛軋餅','蔥香餅皮夾 Q 軟牛軋','','深色盤子上的牛軋餅',True)}
{card('one','products/salted-nougat.html','salt.webp',800,673,'鹽牛軋餅','帶一點鹽香的牛軋夾心','','白盤上的鹽牛軋餅',True)}
</ul>
<section class="cmp"><h2>一張表比較</h2><div class="tw"><table><thead><tr><th>點心</th><th>總價</th><th>每顆／片</th><th>大約幾個人</th><th>適合</th></tr></thead><tbody>
<tr><th>豆塔單顆</th><td>NT$39</td><td>NT$39</td><td>1 人</td><td>先試吃、婚禮小物</td></tr>
<tr><th>豆塔 10 入</th><td>NT$390</td><td>NT$39</td><td>5～10 人</td><td>長輩、親友</td></tr>
<tr><th>豆塔 12 入</th><td>NT$499</td><td>約 NT$42</td><td>6～12 人</td><td>客戶、合作廠商</td></tr>
<tr><th>豆塔 24 入</th><td>NT$999</td><td>約 NT$42</td><td>12～24 人</td><td>重要客戶、大家庭</td></tr>
<tr><th>杏仁船餅 40 片</th><td>NT$560</td><td>NT$14</td><td>20～40 人</td><td>辦公室、團購</td></tr>
</tbody></table></div><p class="fine">12 入和 24 入多的是盒子：外盒比較正式，適合直接送人。</p></section>
<section class="cta"><h2>不知道選哪個？</h2><a class="go" href="gifts.html">告訴我送誰、幾個人</a></section>
''')
# ---------- products
def spec(rows): return '<dl class="spec">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in rows)+'</dl>'
def rel(items): return '<section class="more"><h2>也可以看看</h2><ul class="arts">'+''.join(f'<li><a href="{u}"><img src="{{r}}img/{i}" alt="" loading="lazy" width="{w}" height="{h}"><b>{t}</b></a></li>' for u,i,w,h,t in items)+'</ul></section>'
add('products/macadamia-tart.html','夏威夷豆塔禮盒｜台中手工堅果塔伴手禮 10入・12入・24入｜小小花手工烘焙坊','夏威夷豆塔禮盒，下層杏仁條和蔓越莓乾，上面整顆夏威夷豆。10 入 NT$390、12 入 NT$499、24 入 NT$999。',crumbs('../',[('menu.html','全部點心')],'夏威夷豆塔')+stage('../','h1','夏威夷豆塔禮盒')+f'''
<section class="layers"><figure><img src="../img/tart2016.webp" alt="夏威夷豆塔近照，看得到夏威夷豆下面的杏仁條" width="548" height="570" loading="lazy"></figure>
<div><h2>一口咬下去，三層。</h2><ol><li><b>上面</b><span>整顆夏威夷豆一顆一顆排滿，不是切碎的豆子，再淋焦糖。</span></li><li><b>下層</b><span>杏仁條增加香脆，蔓越莓乾帶一點微酸，吃完不膩。</span></li><li><b>塔皮</b><span>手工做的酥脆塔殼，撐住整顆豆塔。</span></li></ol></div></section>
<section class="wrapd"><div><h2>每一顆，都包好。</h2><p>單顆獨立包裝，約 30 克，兩三口吃完。分給同事、放進包包、帶上車，都不沾手。</p></div><figure><img src="../img/wrapped.webp" alt="單顆獨立包裝的夏威夷豆塔，透明袋上有粉色花朵" width="1104" height="644" loading="lazy"></figure></section>
<section class="two"><div><h2>怎麼吃最好吃</h2><ul class="dots"><li>常溫吃就好，不用冰。冰過焦糖會變硬。</li><li>配無糖熱茶或黑咖啡，焦糖香更明顯。</li><li>剛從車上拿下來，先放陰涼處一下再拆。</li></ul></div>
<div><h2>規格與保存</h2>{spec([('重量','單顆約 30 克'),('成分','夏威夷豆、杏仁、麵粉、奶油、楓糖、蔓越莓乾、雞蛋'),('過敏原','含堅果、麩質、奶、蛋。對這些過敏的人請不要食用'),('保存','常溫 15 天，放陰涼乾燥處'),('出貨','下單後 3 天內出貨。24 入可以預購、指定出貨日，請先聊聊')])}</div></section>
<section class="asks"><h2>買之前常問</h2>{qa(pq('macadamia-tart')+[('可以先試吃嗎？','可以，單顆 NT$39，先買幾顆嚐嚐再決定送禮的份量。'),('不滿意怎麼辦？','保存期限內把商品寄回，直接退款。')])}<a class="go" href="../faq.html">看全部常見問題</a></section>
{vid('macadamia-tart','一顆一顆，手工排上')}
<section class="word slim"><blockquote><p><span>「又便宜，</span><span>還豆子滿滿。」</span></p><footer>Facebook 粉絲專頁評論節錄，2019 年 1 月</footer></blockquote><p class="rate">蝦皮買家評價 5.0 分、1,648 則<small>夏威夷豆塔 10入/4入 商品，2026 年 12 月的數字</small></p><a class="go" href="../reviews.html">看更多客人的話</a></section>
<section class="cta"><h2>先嚐一顆，還是直接挑一盒？</h2><a class="go" href="#box">回去選數量</a></section>
'''+rel([('almond-boat.html','macro.webp',880,750,'杏仁船餅，40 片每片 NT$14'),('../journal/macadamia-tart-flavor-guide.html','board.webp',800,520,'夏威夷豆塔是什麼口味？'),('../journal/lunar-new-year-gift-box-guide.html','box12.webp',800,800,'過年禮盒怎麼挑？5 個重點')]),cur='menu.html')
add('products/almond-boat.html','台中杏仁船餅｜焦糖杏仁片・單片包裝・40 片禮盒｜小小花手工烘焙坊','杏仁船餅，船型餅乾鋪滿焦糖杏仁片，單片 NT$18，40 片附禮盒 NT$560。',crumbs('../',[('menu.html','全部點心')],'杏仁船餅')+f'''
<section class="mac pd"><figure><img src="../img/macro.webp" alt="木盤上的杏仁船餅，焦糖杏仁片烤成金褐色" width="880" height="750"></figure><div><h1>杏仁船餅</h1><p>船型的餅乾底，鋪上滿滿焦糖杏仁片，烤到香脆。單片獨立包裝，<span class="nb">配一杯熱茶剛好。</span></p>
<div class="qty" data-one="18" data-bulk="14" data-min="40"><label for="q">要幾片？</label><div class="step"><button type="button" aria-label="少 5 片">−</button><input id="q" type="number" inputmode="numeric" min="1" max="2000" value="40"><button type="button" aria-label="多 5 片">＋</button></div><p aria-live="polite"><b>NT$560</b><span>每片 NT$14，附禮盒</span></p></div>
<a class="buy" href="{L['boat']}"><span>到蝦皮選購</span><b>NT$18 起</b></a><p class="unit">40 片以上每片 NT$14，40 片附禮盒</p></div></section>
<section class="two"><div><h2>適合這樣的場合</h2><ul class="dots"><li>放在茶水間，20 個人每人兩片。</li><li>婚禮小物、迎賓點心，拿了就能走。</li><li>下午茶配熱紅茶或烏龍。</li></ul></div><div><h2>規格與保存</h2>{spec([('包裝','單片獨立包裝，40 片附禮盒'),('過敏原','含杏仁。完整成分以包裝標示為準'),('保存','常溫，放陰涼乾燥處。開封後盡快吃完'),('出貨','下單後 3 天內出貨')])}</div></section>
<section class="asks"><h2>買之前常問</h2>{qa([('買多少比較划算？','40 片以上每片 NT$14，40 片一盒 NT$560 附禮盒。單買一片是 NT$18。'),('100 份婚禮小物要多少？','100 片約 NT$1,400，單片包裝，不用另外分裝。日期固定的場合，請先在蝦皮聊聊確認出貨日。'),('不滿意怎麼辦？','保存期限內把商品寄回，直接退款。')])}</section>
<section class="cta"><h2>想好要幾片了嗎？</h2><a class="go" href="{L['boat']}">到蝦皮選購杏仁船餅</a></section>
'''+rel([('macadamia-tart.html','photo.webp',1378,1349,'夏威夷豆塔，單顆 NT$39 起'),('../journal/wedding-favor-snack-budget.html','macro.webp',880,750,'婚禮小物的預算怎麼算？'),('../journal/office-group-order-guide.html','board.webp',800,520,'辦公室團購怎麼訂？')]),cur='menu.html')
def soldp(slug,path,name,h1,img,w,h,alt,line,p,sp,cap):
    add(path,h1+'｜小小花手工烘焙坊',line,crumbs('../',[('menu.html','全部點心')],name)+f'''<section class="mac pd"><figure><img src="../img/{img}" alt="{alt}" width="{w}" height="{h}"></figure><div><h1>{PR[slug].get('h1',name)}</h1><p>{p}</p><p class="so">這款目前暫時售完</p><a class="go" href="macadamia-tart.html">先看夏威夷豆塔</a></div></section><section class="two"><div><h2>想要單片包裝？</h2><p>杏仁船餅也是單片獨立包裝，40 片附禮盒，每片 NT$14。</p><a class="go" href="almond-boat.html">看杏仁船餅</a></div><div><h2>規格與保存</h2>{spec(sp)}</div></section>'''+(f'<section class="asks"><h2>常問的事</h2>{qa(pq(slug))}</section>' if pq(slug) else '')+vid(slug,PR[slug]['video']['h2']),cur='menu.html')
soldp('nougat-cracker','products/nougat-cracker.html','牛軋餅','台中牛軋餅','nougat.webp',700,700,'深色盤子上的牛軋餅，蔥花餅皮夾白色牛軋','蔥香餅皮夾 Q 軟牛軋','鹹香的蔥餅皮，夾進軟 Q 的牛軋糖，甜鹹剛好。每片單獨密封。',[('成分','麵粉、奶油、海藻糖、奶粉、蛋白霜、麥芽糖、蔥'),('保存','常溫 15 天，放陰涼乾燥處'),('規格','16 片 NT$192、24 片 NT$288、40 片禮盒附提袋 NT$480（暫時售完）')],'Nougat Cracker')
soldp('salted-nougat','products/salted-nougat.html','鹽牛軋餅','鹽牛軋餅','salt.webp',800,673,'白盤上的鹽牛軋餅，酥香餅乾夾牛軋','帶一點鹽香的牛軋夾心','酥香餅乾夾入牛軋糖，帶一點鹽香，不會太甜。單片獨立包裝。',[('規格','單片 NT$12（暫時售完）'),('份量','50 份 NT$600、100 份 NT$1,200'),('包裝','單片獨立包裝'),('保存','常溫，放陰涼乾燥處。期限以包裝標示為準')],'Salted Nougat')
# ---------- gifts
add('gifts.html','送禮挑選｜台中伴手禮禮盒怎麼選｜小小花手工烘焙坊','選送誰、填人數，馬上算出適合的點心和總價。',ph('Gift finder','送誰？幾個人？','台中伴手禮怎麼挑？選好對象，填上人數，直接看到買什麼、多少錢。')+f'''
<section class="find" id="find">
  <div class="chips" role="group" aria-label="送給誰"><button type="button" data-w="elder" aria-pressed="true">長輩、親友</button><button type="button" data-w="client" aria-pressed="false">客戶、廠商</button><button type="button" data-w="office" aria-pressed="false">同事、辦公室</button><button type="button" data-w="wedding" aria-pressed="false">婚禮小物</button></div>
  <div class="ask"><label for="n" id="nl">要送幾家？</label><div class="step"><button type="button" aria-label="減少">−</button><input id="n" type="number" inputmode="numeric" min="1" max="500" value="1"><button type="button" aria-label="增加">＋</button></div></div>
  <div class="ans" aria-live="polite"></div>
  <noscript><ul class="dots"><li>長輩、親友：10 入粉色提盒 NT$390</li><li>客戶：12 入禮盒 NT$499</li><li>辦公室：杏仁船餅 40 片 NT$560</li><li>婚禮小物：杏仁船餅每片 NT$14</li></ul></noscript>
</section>
<section class="cmp"><h2>台中伴手禮禮盒，價格一覽</h2><div class="tw"><table class="fit"><thead><tr><th>送給誰</th><th>推薦</th><th>價格</th></tr></thead><tbody><tr><th>拜訪長輩、親友</th><td>豆塔 10 入粉色提盒<small>提盒拿著好看，豆塔一顆約 30 克</small></td><td>NT$390</td></tr><tr><th>辦公室 10～20 人</th><td>單顆豆塔，一人一顆<small>每顆單獨包裝，拿了就能吃</small></td><td>NT$39 起</td></tr><tr><th>辦公室 20～40 人</th><td>杏仁船餅 40 片附禮盒<small>每片 NT$14，放茶水間自己拿</small></td><td>NT$560</td></tr><tr><th>公司送客戶</th><td>豆塔 12 入粉綠色禮盒<small>外盒正式，方便客戶帶走</small></td><td>NT$499</td></tr><tr><th>重要客戶、大型聚會</th><td>豆塔 24 入豪華提盒<small>份量最大，適合多人分享</small></td><td>NT$999</td></tr><tr><th>先試吃、婚禮小物</th><td>單顆豆塔、杏仁船餅<small>單片單顆包裝，各買幾個先嚐</small></td><td>NT$18 起</td></tr></tbody></table></div><p class="fine">價格以蝦皮賣場頁面為準。</p></section>
<section class="when"><h2>過年什麼時候送？</h2><p class="lead">2027 年除夕是 2 月 5 日，連假 2 月 4 日到 10 日。</p><ol>
<li><b>1/21～1/28</b><span>送客戶、廠商，對方還在上班</span></li><li><b>2/3 前</b><span>拜訪長輩、帶回家過年</span></li><li><b>2/11</b><span>開工第一天，帶進辦公室分</span></li></ol><a class="go" href="journal/lunar-new-year-gift-guide.html">看完整時程表</a></section>
<section class="two"><div><h2>送禮前看一眼</h2><ul class="dots"><li>平常送禮，提早 3 天下單，再加上運送時間。</li><li>一次要幾十盒，提早一週先在蝦皮聊聊。</li><li>禮盒和提盒都附好了，不用再包裝。</li><li>每顆、每片都獨立包裝，好分也乾淨。</li><li>豆塔含堅果、奶、蛋和麩質，送之前先問對方有沒有過敏。</li></ul></div><div><h2>想多看一點</h2><ul class="lk"><li><a href="journal/lunar-new-year-gift-box-guide.html">過年禮盒怎麼挑？5 個重點</a></li><li><a href="journal/how-to-choose-taichung-gift.html">挑伴手禮前先看這 4 點</a></li><li><a href="journal/year-end-corporate-gift-box.html">年終禮盒怎麼挑？送客戶的預算和份量</a></li><li><a href="journal/office-group-order-guide.html">辦公室團購點心怎麼訂？</a></li><li><a href="journal/christmas-gift-exchange-ideas.html">交換禮物 300 元送什麼？</a></li></ul></div></section>
<section class="cta"><h2>要送很多份？</h2><a class="go" href="bulk.html">試算企業與大量訂購</a></section>
''')
# ---------- bulk
add('bulk.html','企業與大量訂購｜年節禮盒、公司贈禮｜小小花手工烘焙坊','公司贈禮、團購、婚禮小物大量訂購。選盒型、填份數，總價和詢問內容一次整理好。',ph('Corporate &amp; bulk orders','企業與大量訂購','選盒型、填份數，總價和要問的內容一次整理好，貼到蝦皮聊聊就能開始。')+f'''
<section class="calc" id="calc">
  <div class="pickb" role="group" aria-label="選盒型">
  <button type="button" data-n="夏威夷豆塔 10 入粉色提盒" data-p="390" aria-pressed="false"><img src="img/s10.webp" alt="" width="1000" height="860"><b>豆塔 10 入提盒</b><span>NT$390</span></button>
  <button type="button" data-n="夏威夷豆塔 12 入粉綠色禮盒" data-p="499" aria-pressed="true"><img src="img/s12.webp" alt="" width="1000" height="860"><b>豆塔 12 入禮盒</b><span>NT$499</span></button>
  <button type="button" data-n="夏威夷豆塔 24 入豪華提盒" data-p="999" aria-pressed="false"><img src="img/s24.webp" alt="" width="1000" height="860"><b>豆塔 24 入提盒</b><span>NT$999</span></button>
  <button type="button" data-n="杏仁船餅 40 片附禮盒" data-p="560" aria-pressed="false"><img src="img/macro.webp" alt="" width="880" height="750"><b>杏仁船餅 40 片</b><span>NT$560</span></button></div>
  <div class="form"><div class="ask"><label for="bn">要幾份？</label><div class="step"><button type="button" aria-label="少 5 份">−</button><input id="bn" type="number" inputmode="numeric" min="1" max="500" value="20"><button type="button" aria-label="多 5 份">＋</button></div></div>
  <div class="ask"><label for="bd">希望哪天收到？</label><input id="bd" type="date" min="2027-01-05"></div>
  <p class="sum" aria-live="polite"><span>商品總額</span><b>NT$9,980</b></p>
  <label class="tl" for="msg">貼到蝦皮聊聊的內容</label><textarea id="msg" rows="7" readonly></textarea>
  <div class="acts"><button type="button" class="buy cp"><span>複製這段文字</span></button><a class="go" href="{SHOP}">打開蝦皮賣場</a></div><p class="fine">不含運費。能做的數量和出貨日，要等我們確認產能後回覆。</p></div>
</section>
<section class="two"><div><h2>送客戶，不用再包裝</h2><p>禮盒和提盒都附好了，收到就能直接送。</p></div><div><h2>發給同事，不用分裝</h2><p>每顆每片都單獨包好，放在茶水間自己拿。</p></div></section>
<section class="steps"><h2>四步完成</h2><ol><li><b>算好</b><span>用上面的試算選盒型和份數。</span></li><li><b>聊聊</b><span>把文字貼到蝦皮聊聊。數量多，建議提早一週。</span></li><li><b>確認</b><span>我們看產能，回覆可以出貨的日期。</span></li><li><b>下單</b><span>日期談好，再到蝦皮下單付款。</span></li></ol></section>
<section class="cmp"><h2>預算對照</h2><div class="tw"><table><thead><tr><th>份數</th><th>10 入提盒</th><th>12 入禮盒</th><th>24 入提盒</th></tr></thead><tbody>{''.join(f'<tr><th>{n} 份</th><td>NT${390*n:,}</td><td>NT${499*n:,}</td><td>NT${999*n:,}</td></tr>' for n in (5,10,20,30,50))}</tbody></table></div></section>
<section class="asks"><h2>公司常問</h2>{qa([('一般客戶和重要客戶怎麼分？','一般客戶每份抓 NT$390 到 499，選 10 入或 12 入。重要客戶可以選 24 入豪華提盒，每份 NT$999。一家一盒，再多訂一兩盒備用。'),('過年前最晚什麼時候要訂？','蝦皮下單後 3 天內出貨。送客戶最好在 1 月 21 日到 28 日之間送到，對方還在上班，往回推再加上運送時間就好。'),('可以先試吃嗎？','可以，豆塔單顆 NT$39，先買幾顆給同事試吃再決定。')])}<a class="go" href="journal/year-end-corporate-gift-box.html">看年終禮盒怎麼挑</a></section>
''',dock=False)
# ---------- reviews
RV=[('夏威夷豆塔好吃 推薦','2021 年 1 月',0),('夏威夷豆塔，又便宜還豆子滿滿。土鳳梨酥，杏仁船型餅也香酥脆。','2019 年 1 月',0),('真的吃過那麼多下午茶點，這個真的超好吃的噢…','2017 年 10 月',0),('好吃又不黏牙,打開盒子就哇一聲,好多喔!吃了很脆好吃.','2017 年 3 月',0),('謝謝 #小小花手工烘焙坊 收到贈品的夏威夷塔真的很好吃','2017 年 11 月',1),('很幸運抽中了雪Q餅禮盒，好吃，小孩也喜歡，精美的禮盒包裝也很適合送禮喔！','2018 年 6 月',1),('已經收到了小小花抽獎的綜合餅乾禮盒囉~非常澎湃全家都吃得超開心的 每樣產品都非常精緻好吃哦~','2018 年 6 月',1),('小小花抽獎的蔓越莓餅乾收到了~非常的好吃，包裝也美，大朋友小朋友都愛吃','2018 年 8 月',1),('收到禮物了，光看就好吃，吃起來也真的很好吃','2017 年 5 月',1)]
add('reviews.html','客人怎麼說｜小小花手工烘焙坊','小小花 Facebook 粉絲專頁的真實評論節錄。',ph('Kind words','客人怎麼說','都是 Facebook 粉絲專頁上的公開評論，100% 推薦。原文照登，只節錄長度。')+'''
<section class="word slim"><blockquote><p><span>「想到豆塔</span><span>就想到小花</span><span>非常好吃」</span></p><footer>2021 年 1 月</footer></blockquote></section>
<ul class="quotes">'''+''.join(f'<li><p>「{t}」</p><span>{d}{"・抽獎或贈品" if g else ""}</span></li>' for t,d,g in RV)+f'''</ul>
<section class="cta"><p class="fine">標示「抽獎或贈品」的，是收到贈送點心的客人留言。評論裡提到的土鳳梨酥、雪Q餅和蔓越莓餅乾，現在沒有販售。</p><a class="go" href="{FB}/reviews">到 Facebook 看原文</a><a class="go" href="index.html#box">挑一盒豆塔</a></section>
''')
# ---------- order
add('order.html','訂購與保存｜出貨、運費、退貨｜小小花手工烘焙坊','蝦皮下單步驟、出貨時間、運費、保存方式和退貨。',ph('Ordering &amp; care','訂購與保存','從下單到打開盒子，該知道的都在這裡。')+f'''
<section class="steps"><h2>怎麼買</h2><ol><li><b>選好點心</b><span>從這裡或蝦皮賣場挑，點按鈕會打開蝦皮。</span></li><li><b>寫備註</b><span>有想收到的日期，寫在訂單備註。</span></li><li><b>等出貨</b><span>下單後 3 天內出貨，24 入豪華提盒可以預購、指定出貨日。</span></li><li><b>取貨</b><span>7-ELEVEN、萊爾富取貨，或宅配到府。</span></li></ol></section>
<section class="two"><div><h2>運費</h2>{spec([('萊爾富取貨','NT$50'),('7-ELEVEN 取貨','NT$60'),('宅配','依重量計算')])}<p class="fine">實際運費以蝦皮結帳畫面為準。</p></div><div><h2>退貨</h2><p>收到覺得不滿意，在保存期限內把商品寄回，我們直接退款。</p><p>寄回之前，先在蝦皮聊聊跟我們說一聲。</p></div></section>
<section class="care"><h2>收到之後</h2><ol><li><b>放陰涼處</b><span>常溫就好，避開陽光、爐子旁和高溫的車內。</span></li><li><b>不要冰</b><span>豆塔冰過，焦糖會變硬。</span></li><li><b>吃多少拆多少</b><span>每顆都是獨立包裝，沒拆的繼續放盒子裡。</span></li><li><b>看日期</b><span>豆塔常溫可以放 15 天，其他點心看包裝標示。</span></li></ol><a class="go" href="journal/how-to-store-handmade-cookies.html">手工餅乾保存方法</a></section>
<section class="two"><div><h2>過敏提醒</h2><p>夏威夷豆塔含堅果（夏威夷豆、杏仁）、麩質、奶、蛋。杏仁船餅含杏仁。完整成分以包裝標示為準。</p></div><div><h2>還有問題？</h2><ul class="lk"><li><a href="faq.html">看常見問題</a></li><li><a href="{SHOP}">到蝦皮聊聊</a></li><li><a href="{FB}">Facebook 私訊</a></li></ul></div></section>
''')
# ---------- faq
OLD=dict(D['FAQ'])
def F(*ks): return [k if isinstance(k,tuple) else (k,OLD.pop(k)) for k in ks if isinstance(k,tuple) or k in OLD]
FQ=[('訂購與出貨',F('要去哪裡買？','下單後多久出貨？',('可以指定日期嗎？','可以指定出貨日。想晚一點再出貨，先用蝦皮聊聊問。'),'運費怎麼算？')),
('點心與保存',F('有哪些商品？價格多少？',('夏威夷豆塔裡面有什麼？','下層是杏仁條和蔓越莓乾，上面排滿整顆夏威夷豆，再淋焦糖。單顆約 30 克。'),'夏威夷豆塔可以放多久？',('其他點心可以放多久？','都是常溫保存，期限以包裝標示為準。'),'牛軋餅可以放多久？',('要放冰箱嗎？','不用。冰過焦糖會變硬，餅乾也容易受潮。'),('我對堅果過敏，可以吃嗎？','不可以。夏威夷豆塔和杏仁船餅都含堅果。豆塔另外含麩質、奶、蛋。'),'杏仁船餅買多少比較划算？')),
('送禮',F('台中有什麼適合送禮的伴手禮？','禮盒需要另外包裝嗎？','可以先買單顆試吃嗎？','婚禮小物推薦哪一款？','過年送禮什麼時候要訂？','可以大量訂購嗎？公司贈禮、團購怎麼訂？',('公司要訂很多盒，怎麼算總價？','到<a href="bulk.html">企業訂購頁</a>選盒型、填份數，會幫你整理好要問的內容。'))),
('退貨與聯絡',F('收到不滿意可以退貨嗎？',('怎麼聯絡你們？','蝦皮聊聊或 Facebook 粉絲專頁私訊都可以。')))]
FQ[0][1].extend(OLD.items())  # build.py 新增的問題還沒分類時，先放這一組
add('faq.html','常見問題｜價格、出貨、保存、大量訂購｜小小花手工烘焙坊','小小花的訂購、出貨、保存、送禮、退貨常見問題。',ph('Questions','常見問題','','<div class="srch"><label for="fs">打幾個字找答案</label><input id="fs" type="search" placeholder="例如：運費、過敏、幾天"></div>')+'<section class="faqs">'+''.join(f'<div><h2>{h}</h2>{qa(q)}</div>' for h,q in FQ)+f'<p class="none" hidden>找不到這個字，<a href="{SHOP}">到蝦皮聊聊問我們</a>。</p></section>'+'<section class="more"><h2>想看更詳細的</h2><ul class="lk"><li><a href="journal/how-to-store-handmade-cookies.html">手工餅乾可以放多久、怎麼保存</a></li><li><a href="journal/lunar-new-year-gift-guide.html">2027 過年送禮時程表</a></li><li><a href="journal/office-group-order-guide.html">辦公室團購要訂多少</a></li><li><a href="journal/wedding-favor-snack-budget.html">婚禮小物的預算怎麼算</a></li></ul></section>')
# ---------- privacy（2027-01-01，裝 Google Analytics 一起上線。改統計做法時，這頁要一起改）
add('privacy.html','隱私說明｜小小花手工烘焙坊','小小花官網用 Google Analytics 看訪客從哪裡來。',ph('Privacy','隱私說明','這個網站沒有會員，不收你的姓名和電話。我們只看大家從哪裡來、看了哪些頁。')+f'''
<section class="two"><div><h2>會記下什麼</h2><p>我們（小小花手工烘焙坊）用 Google Analytics 統計網站的使用情形，用途只有一個：知道大家怎麼找到我們，把網站改得更好用。</p><ul class="dots"><li>從哪裡來，例如 Google、Facebook 或 ChatGPT。</li><li>看了哪些頁、看多久、點了哪些連結，包括有沒有點去蝦皮。</li><li>手機或電腦、瀏覽器、螢幕大小和語言。</li><li>大概在哪個城市。Google 用連線的 IP 位址推算，Google Analytics 不會把 IP 存下來。</li><li>一組隨機編號，存在你瀏覽器的 cookie 裡，最長 13 個月，用來分辨是不是同一台裝置。</li></ul></div>
<div><h2>不會記下什麼</h2><ul class="dots"><li>姓名、電話、地址、電子信箱。</li><li>你在這個網站的格子裡打的字。</li><li>你在蝦皮買了什麼、聊了什麼。到了蝦皮，依蝦皮自己的隱私權政策。</li></ul><p>這些資料不拿來投廣告。Google 的廣告個人化和跨裝置追蹤（Google 信號），我們都關掉了。</p></div></section>
<section class="two"><div><h2>不想被統計</h2><p>按一下就好，不影響看網站，也不影響到蝦皮下單。</p><button class="go" type="button" data-nostats>不要統計這台裝置</button><p class="fine" data-nostats-state aria-live="polite"></p><p class="fine">這個選擇記在這個瀏覽器裡。換手機、換瀏覽器或清除瀏覽資料之後，要再按一次。也可以改用 Google 的<a href="https://tools.google.com/dlpage/gaoptout">停用外掛</a>，所有網站一次關掉。</p></div>
<div><h2>資料放哪裡、放多久</h2><p>資料交給 Google 處理，可能存放在台灣以外的地方。可以在 Google 的<a href="https://policies.google.com/technologies/partner-sites">說明頁</a>看它怎麼使用這些資料。</p><p>單一裝置的瀏覽紀錄，2 個月後自動刪除，只留下加總的數字。</p><p>網站的字體也從 Google 載入，所以打開網頁時會連到 Google。</p><p>歐洲時區的裝置，我們不統計。</p></div></section>
<section class="asks"><h2>想問或想刪除資料</h2><div class="qa"><p>想查詢、更正、停止使用或刪除跟你有關的資料，可以用 <a href="{FB}">Facebook 私訊</a>或<a href="{SHOP}">蝦皮聊聊</a>找我們。因為只有隨機編號，沒有名字，有時候我們認不出哪一筆是你的。</p><p class="fine">這一頁從 2027 年 1 月 1 日開始用，有改會更新在這裡。</p></div></section>
''',cls='pvp')
