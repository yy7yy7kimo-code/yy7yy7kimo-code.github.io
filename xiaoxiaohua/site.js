(function(){
var d=document,$=function(s,r){return (r||d).querySelector(s)},all=function(s,r){return [].slice.call((r||d).querySelectorAll(s))},fmt=function(n){return 'NT$'+n.toLocaleString('en-US')};
var pre=$('.logo img').getAttribute('src').replace('img/logo.webp',''),t=$('.top'),b=$('.burger');
b.onclick=function(){var o=t.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'關閉':'選單';d.body.classList.toggle('lock',o)};
$('#nav').onclick=function(e){if(e.target.tagName==='A'&&t.classList.contains('open'))b.click()};
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&t.classList.contains('open')){b.click();b.focus()}});
all('.tw').forEach(function(w){w.tabIndex=0;w.setAttribute('role','region');w.setAttribute('aria-label','表格，可左右滑動')});
/* box picker */
var box=$('.box');
if(box){all('.row').forEach(function(r){var n=+r.dataset.n,h='';for(var i=0;i<n;i++)h+='<img src="'+$('#m'+(i*2%5+1)).src+'" alt="">';r.innerHTML=h;if(n===10)r.style.setProperty('--n',10);r.setAttribute('role','img');r.setAttribute('aria-label','裡面有 '+n+' 顆')});
 var cur='',pick=function(k){if(k===cur||!d.getElementById(k))return;cur=k;box.dataset.on=k;all('.pick button').forEach(function(q){q.setAttribute('aria-pressed',q.dataset.k===k)});all('.view img').forEach(function(i){i.classList.toggle('on',i.dataset.i===k)});all('.items article').forEach(function(a){a.classList.toggle('on',a.id===k)})};
 var h0=location.hash.slice(1);pick(/^s(1|10|12|24)$/.test(h0)?h0:'s10');all('.pick button').forEach(function(p){p.onclick=function(){pick(p.dataset.k)}})}
/* number steppers */
all('.step').forEach(function(s){var i=$('input',s),by=/5/.test($('button',s).getAttribute('aria-label'))?5:1;all('button',s).forEach(function(q,x){q.onclick=function(){var v=(+i.value||0)+(x?by:-by);i.value=Math.max(+i.min,Math.min(+i.max,v));i.dispatchEvent(new Event('input',{bubbles:true}))}})});
var num=function(i){return Math.max(+i.min,Math.min(+i.max,Math.round(+i.value)||+i.min))};
/* almond boats: total */
var qt=$('.qty');if(qt){var qi=$('input',qt);qi.oninput=function(){var n=num(qi),p=n>=+qt.dataset.min?+qt.dataset.bulk:+qt.dataset.one;$('b',qt).textContent=fmt(n*p);$('p span',qt).textContent='每片 NT$'+p+(n>=40?'，40 片附禮盒':'，滿 40 片每片 NT$14')}}
/* gift finder */
var f=$('.find');if(f){var U='https://shopee.tw/product/12494/',G={s10:['夏威夷豆塔 10 入粉色提盒',390,U+'134098','s10.webp'],s12:['夏威夷豆塔 12 入粉綠色禮盒',499,U+'134073','s12.webp'],s24:['夏威夷豆塔 24 入豪華提盒',999,U+'51524156','s24.webp'],bx:['杏仁船餅 40 片附禮盒',560,U+'1138396690','macro.webp'],b1:['杏仁船餅，單片包裝',14,U+'1138396690','macro.webp'],t1:['夏威夷豆塔單顆',39,U+'1665727','wrapped.webp']},
 Q={elder:['要送幾家？',1],client:['要送幾家公司？',5],office:['辦公室有幾個人？',20],wedding:['要準備幾份？',100]},w='elder',n=$('#n'),out=$('.ans');
 var cd=function(k,q,why){var g=G[k];return '<article><figure'+(/macro|wrapped/.test(g[3])?' class="c"':'')+'><img src="img/'+g[3]+'" alt=""></figure><div><h3>'+g[0]+'</h3><p>'+why+'</p><p class="t">'+fmt(g[1]*q)+'</p></div><a class="buy" href="'+g[2]+'" target="_blank" rel="noopener"><span>到蝦皮買 '+q+(/1$/.test(k)?(k==='t1'?' 顆':' 片'):' 盒')+'</span></a></article>'};
 var draw=function(){var c=num(n),h='';if(w==='elder')h=cd('s10',c,'一家一盒，提著就能出門')+cd('s24',c,'一大家子一起吃，選這個');
  if(w==='client')h=cd('s12',c,'一般客戶，外盒正式又好收')+cd('s24',c,'特別要道謝的客戶');
  if(w==='office'){var bx=Math.max(1,Math.ceil(c*2/40)),tb=Math.max(1,Math.ceil(c/12));h=cd('bx',bx,'共 '+bx*40+' 片，每人大約 '+Math.floor(bx*40/c)+' 片')+(c<=12?cd('s12',1,'共 12 顆，每人至少一顆'):cd('s12',tb,'共 '+tb*12+' 顆，每人至少一顆'))}
  if(w==='wedding')h=(c>=40?cd('b1',c,'每份 1 片，已經單片包好'):cd('bx',1,'一盒 40 片，每份 1 片還有剩'))+cd('t1',c,'每份 1 顆，份量感更足');out.innerHTML=h};
 var setw=function(k){w=k;all('.chips button',f).forEach(function(q){q.setAttribute('aria-pressed',q.dataset.w===k)});$('#nl').textContent=Q[k][0];n.value=Q[k][1];draw()};
 all('.chips button',f).forEach(function(q){q.onclick=function(){setw(q.dataset.w)}});n.oninput=draw;var h=location.hash.slice(1);setw(Q[h]?h:'elder');if(Q[h])addEventListener('load',function(){f.scrollIntoView()})}
/* bulk calculator */
var c=$('.calc');if(c){var B=$('.pickb [aria-pressed=true]'),bn=$('#bn'),bd=$('#bd'),m=$('#msg'),go=function(){var q=num(bn),s=q*+B.dataset.p,x=bd.value?bd.value.split('-'):0;$('.sum b').textContent=fmt(s);m.value='您好，想詢問大量訂購：\n品項：'+B.dataset.n+'\n數量：'+q+' 份\n希望收到日期：'+(x?x[0]+' 年 '+ +x[1]+' 月 '+ +x[2]+' 日':'還沒確定')+'\n商品總額約 '+fmt(s)+'\n請問這個日期可以出貨嗎？謝謝。'};
 all('.pickb button').forEach(function(q){q.onclick=function(){B.setAttribute('aria-pressed','false');B=q;q.setAttribute('aria-pressed','true');go()}});bn.oninput=bd.oninput=go;go();
 var cp=$('.cp');cp.onclick=function(){var ok=function(){$('span',cp).textContent='複製好了，去蝦皮聊聊貼上';setTimeout(function(){$('span',cp).textContent='複製這段文字'},4000)},old=function(){m.focus();m.select();if(d.execCommand('copy'))ok()};navigator.clipboard&&navigator.clipboard.writeText?navigator.clipboard.writeText(m.value).then(ok,old):old()}}
/* menu filter */
all('.ph .chips button').forEach(function(q){q.onclick=function(){all('.ph .chips button').forEach(function(z){z.setAttribute('aria-pressed',z===q)});all('.grid li').forEach(function(l){l.hidden=q.dataset.f!=='all'&&l.dataset.c.split(' ').indexOf(q.dataset.f)<0})}});
/* faq search */
var fs=$('#fs');if(fs)fs.oninput=function(){var k=fs.value.trim(),any=0;all('.faqs>div').forEach(function(g){var v=0;all('details',g).forEach(function(x){var hit=!k||x.textContent.indexOf(k)>-1;x.hidden=!hit;x.open=!!k&&hit;if(hit)v++});g.hidden=!v;any+=v});$('.none').hidden=!!any};
/* motion */
var calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
if('IntersectionObserver'in window){
 all('.box .view,.mac:not(.pd),.word').forEach(function(e){e.classList.add('rv')});
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -12% 0px'});all('.rv').forEach(function(e){io.observe(e)});
 var hd=$('.hero,.ph,.crumb,.s-a');new IntersectionObserver(function(e){d.body.classList.toggle('past',!e[0].isIntersecting)},{rootMargin:'-70px 0px 0px 0px'}).observe(hd);
 new IntersectionObserver(function(e){d.body.classList.toggle('ending',e[0].isIntersecting)}).observe($('.end'));
 var vis=new Set(),bo=new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?vis.add(e.target):vis.delete(e.target)});d.body.classList.toggle('buying',vis.size>0)});all('main .buy,.tease').forEach(function(e){bo.observe(e)});
}else d.documentElement.classList.remove('js');
var lit=all('.lit span'),ph=$('.hero figure img'),mac=$('.mac:not(.pd) figure img'),q=0;
function run(){q=0;var H=innerHeight,r=$('.lit').getBoundingClientRect(),p=(H*.86-r.top)/(H*.42+r.height*.5)*lit.length;lit.forEach(function(s,i){s.style.opacity=Math.max(.16,Math.min(1,p-i))});ph.style.translate='0 '+Math.min(scrollY,H)*.06+'px';var m=mac.parentNode.getBoundingClientRect();mac.style.translate='0 '+Math.max(-1,Math.min(1,(m.top+m.height/2-H/2)/H))*-22+'px'}
if(!calm&&lit.length){run();addEventListener('scroll',function(){if(!q)q=requestAnimationFrame(run)},{passive:true});addEventListener('resize',run)}
})();

/* 除夕倒數（真實日期） */
(function(){var e=document.querySelectorAll('[data-cny]');if(!e.length)return;var t=new Date(2027,1,5),n=new Date();n.setHours(0,0,0,0);var d=Math.max(0,Math.round((t-n)/864e5));for(var i=0;i<e.length;i++)e[i].textContent=d;if(d===0)for(var k=0;k<e.length;k++){var p=e[k].closest('.cny');if(p)p.style.display='none'}})();

/* 官網統計（Google Analytics）。說明在 privacy.html；做法在 README「官網統計」。 */
(function(){
var ID='G-2DJZ71RYN0',HOST='yy7yy7kimo-code.github.io',KEY='xxh-no-stats',d=document,w=window;
var get=function(){try{return localStorage.getItem(KEY)==='1'}catch(e){return false}},off=get(),eu=false;
try{eu=/^(Europe\/|Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe)|Asia\/Nicosia|Asia\/Famagusta)/.test(Intl.DateTimeFormat().resolvedOptions().timeZone||'')}catch(e){}
/* 隱私說明頁的「不要統計這台裝置」 */
var b=d.querySelector('[data-nostats]'),s=d.querySelector('[data-nostats-state]');
if(b){var show=function(){b.textContent=off?'重新開始統計這台裝置':'不要統計這台裝置';b.setAttribute('aria-pressed',off);if(s)s.textContent=eu?'你在歐洲時區，這裡本來就不會統計。':off?'已經關掉，這台裝置的瀏覽不會再被記錄。':'目前有統計。'};show();
 b.onclick=function(){off=!off;try{off?localStorage.setItem(KEY,'1'):localStorage.removeItem(KEY)}catch(e){}w['ga-disable-'+ID]=off;
  if(off)d.cookie.split(';').forEach(function(c){var n=c.split('=')[0].trim();if(/^_ga/.test(n))['',';domain='+HOST].forEach(function(x){d.cookie=n+'=;path=/;max-age=0'+x})});else start();show()}}
var on=false;
function start(){
 if(on||off||eu||!/^G-/.test(ID)||location.hostname!==HOST)return;on=true;
 w.dataLayer=w.dataLayer||[];w.gtag=w.gtag||function(){w.dataLayer.push(arguments)};var g=w.gtag;
 g('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'});
 g('js',new Date());
 g('config',ID,{cookie_domain:HOST,cookie_path:'/',cookie_expires:395*86400,cookie_flags:'SameSite=Lax;Secure',allow_google_signals:false,allow_ad_personalization_signals:false});
 var go=function(){if(go.x)return;go.x=1;var t=d.createElement('script');t.async=true;t.src='https://www.googletagmanager.com/gtag/js?id='+ID;d.head.appendChild(t)};
 /* 等頁面載完才載入，不拖慢畫面；客人先動手就馬上載 */
 if(d.readyState==='complete')go();else{w.addEventListener('load',go);d.addEventListener('pointerdown',go,{once:true,passive:true})}
}
start();
/* 點去蝦皮：記是哪一款 */
var N={'1665727':'豆塔單顆','134098':'豆塔 10 入','134073':'豆塔 12 入','51524156':'豆塔 24 入','1138396690':'杏仁船餅'};
var hit=function(e){if(!on||off||(e.type==='auxclick'&&e.button!==1))return;var a=e.target.closest&&e.target.closest('a[href*="shopee.tw"]');if(!a)return;var m=a.href.match(/(\d+)\/?(?:[?#].*)?$/);
 w.gtag('event','shopee_click',{shopee_item:m&&N[m[1]]||'賣場首頁'})};
d.addEventListener('click',hit,true);d.addEventListener('auxclick',hit,true);
})();
