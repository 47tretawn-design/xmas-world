/* Seasonal switch: runs by date (UK time), nothing to do by hand. Used on index, shop and gifts. */
(function(){try{
var p=new Date().toLocaleDateString('en-CA',{timeZone:'Europe/London'}); // YYYY-MM-DD
var page=(location.pathname.split('/').pop()||'index').replace('.html','')||'index';
function all(s){return [].slice.call(document.querySelectorAll(s))}
// name songs are made by hand (48 hours), so drop the tile once it's too late for Christmas
if(p>='2026-12-23')all('#instant-gifts a').forEach(function(a){if(/Song with their name/.test(a.textContent))a.remove()});
if(p<'2026-12-26'||p>='2027-11-01')return; // Christmas wording comes back from November
var G='https://www.greetglobe.com/',T=[ // from, until, link, title, small text
['2026-12-26','2027-01-05','https://www.etsy.com/listing/4630117414','🎆 New Year card with their name','sent to you within 24 hours'],
['2026-12-26','2027-01-05',G+'happy-new-year-in-different-languages.html','🌍 Happy New Year in 41 languages','with name cards to send'],
['2026-12-26','2027-01-10','2027.html','🔮 What will 2027 bring you?','free game'],
['2026-12-26','2027-01-07','orthodox-christmas.html','☦️ Orthodox Christmas','7 January'],
['2026-12-26','2027-02-06',G+'lunar-new-year.html','🧧 Lunar New Year','6 February'],
['2026-12-26','2027-02-14',G+'valentines.html',"💌 Valentine's Day",'14 February'],
['2027-01-08','2027-03-10','https://greetmama.com/eid-gifts/','🌙 Ramadan and Eid gifts','Eid expected around 9–10 March'],
['2027-01-06','2027-03-07','mothers-day.html',"💐 Mother's Day in her language",'UK: 7 March']];
var on=T.filter(function(t){return p>=t[0]&&p<=t[1]});
var h=document.querySelector('#ourshop h1, #gifts h1');
if(h&&on.length){var d=document.createElement('div');d.id='whats-next';
d.style.cssText='max-width:760px;margin:0 auto 22px;padding:14px 18px;border-radius:14px;border:2px solid #d4af37;background:rgba(212,175,55,.12);text-align:center';
d.innerHTML='<h2 style="margin:0 0 10px">'+(p<='2027-01-05'?'🎆 New Year and what’s next':'🗓️ Coming up next')+'</h2><div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center">'+on.map(function(t){var x=/^http/.test(t[2])?' target="_blank" rel="noopener"':'';return '<a href="'+t[2]+'"'+x+' style="flex:1 1 200px;padding:12px;border-radius:12px;background:#fff;color:#111;font-weight:700;text-decoration:none">'+t[3]+'<br><small>'+t[4]+'</small></a>'}).join('')+'</div>';
h.parentNode.insertBefore(d,h.nextSibling);}
if(page==='gifts'&&h)h.textContent='🎁 Gift ideas for everyone';
// "too late for the post" wording no longer applies
var q=document.getElementById('printables');if(q){q.querySelector('h2').textContent='🖨️ Print at home';q.querySelector('p').textContent='Books to download and print yourself. No postage.'}
all('div').forEach(function(e){if(e.firstChild&&e.firstChild.nodeType===3&&/Last-minute gift\?/.test(e.firstChild.data))e.firstChild.data='🎟️ '});
if(page==='index'){
 var g=document.querySelector('a.btn[href="2027.html"]'),e=document.querySelector('a.btn[href="elf.html"]');
 if(g&&e){if(p<='2027-01-10')e.parentNode.insertBefore(g,e);e.remove()}
 all('header strong').forEach(function(s){if(/Wishing you a wonderful Christmas/.test(s.textContent)){s.textContent='Happy New Year from all of us at Xmas-world!';var f=s.previousSibling;if(f&&f.nodeType===3)f.data='🎆 '}});
 if(p>'2027-01-10')all('h2').forEach(function(x){if(/Happy New Year 2027 cards/.test(x.textContent)){var s=x.closest('section');if(s)s.remove()}});
}
}catch(e){}})();
