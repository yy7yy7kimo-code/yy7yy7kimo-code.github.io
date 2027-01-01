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
