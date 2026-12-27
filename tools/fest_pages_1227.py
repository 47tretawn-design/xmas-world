"""27 Dec 2026: GreetGlobe 'Happy Valentine's Day in 14 languages' page; picture + buy button at the top of the Lunar New Year, Valentine's and Orthodox Christmas pages; '99p' and missing VAT fixed. Run from the greetglobe repo."""
import re,json,html,glob
E=html.escape
I='https://i.etsystatic.com/69360999/r/il/'
src=open('valentines-card-french-spanish-german.html',encoding='utf-8').read()
CSS=re.search(r'<style>\.ch\{.*?</style>',src,re.S)[0]
def u(i,s='greetglobe'): return f'https://www.etsy.com/listing/{i}?utm_source={s}&utm_medium=site&utm_campaign=cardhero'
V=[('Spanish','es','Feliz San Valentín','','fe-LEES san va-len-TEEN','Te quiero / Te amo','teh KYEH-roh / teh AH-moh','“Te quiero” is warm and everyday; “te amo” is deeper.',4630108861,'15b3de/9101852701/il_570xN.9101852701_4dei'),
('French','fr','Joyeuse Saint-Valentin','','zhwa-YUZ san va-lon-TAN','Je t’aime','zhuh TEM','Say it to the person you love. “Je t’aime bien” only means you like them.',4630118826,'eb2745/9101853037/il_570xN.9101853037_j96l'),
('German','de','Alles Liebe zum Valentinstag','','AL-les LEE-buh tsoom VAL-en-teens-tahg','Ich liebe dich','ikh LEE-buh dikh','“Ich hab dich lieb” is the softer version for family and friends.',4630118860,'d40386/9054039658/il_570xN.9054039658_t927'),
('Italian','it','Buon San Valentino','','bwon san va-len-TEE-noh','Ti amo','tee AH-moh','For family and friends, Italians say “ti voglio bene”.',4643453142,'01ea5b/9111201695/il_570xN.9111201695_8j8v'),
('Portuguese','pt','Feliz Dia dos Namorados','','feh-LEEZ DEE-ah doosh na-moh-RAH-doosh','Eu te amo','AY-oo chee AH-moo','Portugal celebrates on 14 February and says “amo-te”. Brazil has its Dia dos Namorados on 12 June.',4643462119,'d758fb/9063384068/il_570xN.9063384068_3mmx'),
('Dutch','nl','Fijne Valentijnsdag','','FAY-nuh va-len-TAYNS-dakh','Ik hou van jou','ik HOW fun YOW','',4643453476,'3cab78/9111203899/il_570xN.9111203899_e16h'),
('Polish','pl','Szczęśliwych Walentynek','','shchen-SHLEE-vikh va-len-TIH-nek','Kocham cię','KOH-ham cheh','Poles call the day “Walentynki”.',4643462501,'76aca1/9111204153/il_570xN.9111204153_2qtw'),
('Turkish','tr','Sevgililer Günün Kutlu Olsun','','sev-ghee-lee-LER goo-NOON koot-LOO ol-SOON','Seni seviyorum','seh-NEE seh-vee-YOR-um','“Sevgililer Günü” means “Sweethearts’ Day”.',4643453566,'2e1ce1/9063386498/il_570xN.9063386498_cmzc'),
('Arabic','ar','عيد حب سعيد','Eid hubb saeed','eed HUB sa-EED','أحبك','Uhibbuka to a man, uhibbuki to a woman','The written word is the same; only the ending you say changes.',4643462173,'504ec7/9063384398/il_570xN.9063384398_ssck'),
('Hindi','hi','वैलेंटाइन डे की शुभकामनाएं','Valentine Day ki shubhkamnayein','valentine day kee shoob-KAAM-naa-yen','मैं तुमसे प्यार करता हूँ / करती हूँ','Main tumse pyaar karta hoon (a man says this) / karti hoon (a woman)','',4643462227,'31a3ba/9111202645/il_570xN.9111202645_s9x2'),
('Japanese','ja','ハッピーバレンタイン','Happii Barentain','HAP-pee BA-ren-tine','好きです','suki desu (skee dess)','“Suki desu” is what most people really say. “Aishiteru” (愛してる) is much stronger and rarer.',4643453330,'ef3308/9063385032/il_570xN.9063385032_cpr9'),
('Korean','ko','해피 발렌타인데이','Haepi ballentain dei','HEH-pee bal-len-tine DAY','사랑해요','saranghaeyo (sa-rang-HEH-yoh)','With your partner or close family you can say “saranghae”.',4643453374,'ceb769/9111203257/il_570xN.9111203257_cqbj'),
('Chinese (Mandarin)','zh','情人节快乐','Qíngrén jié kuàilè','ching-ren jyeh kwhy-luh','我爱你','wǒ ài nǐ (woh eye nee)','China also has its own day for couples, Qixi, in summer.',4643462389,'6eb0b0/9111203555/il_570xN.9111203555_hqff'),
('English','en','Happy Valentine’s Day','','','I love you','','',4630107519,'a51027/9054028814/il_570xN.9054028814_nzwt')]
fn='happy-valentines-day-in-different-languages.html'
title='Happy Valentine’s Day in 14 Languages: How to Say It'
desc='How to say Happy Valentine’s Day and “I love you” in Spanish, French, Italian, Korean, Japanese, Arabic, Hindi and more, with how to pronounce each one.'
assert len(title)<=60 and len(desc)<=155,(len(title),len(desc))
F=[('How do you say Happy Valentine’s Day in Spanish?','“Feliz San Valentín”. Many people in Latin America also say “Feliz Día del Amor y la Amistad”, which means Happy Day of Love and Friendship.'),
('How do you say Happy Valentine’s Day in Korean?','“해피 발렌타인데이” (Haepi ballentain dei). In South Korea women usually give chocolate on 14 February, and men give sweets back on White Day, 14 March.'),
('How do you say Happy Valentine’s Day in French?','“Joyeuse Saint-Valentin”. You can also say “Bonne Saint-Valentin”.'),
('When is Valentine’s Day 2027?','Sunday 14 February 2027. Brazil celebrates its Dia dos Namorados on 12 June.'),
('Can I get a Valentine’s card in another language?','Yes. We have name cards in 14 languages. Choose the card on Etsy, type the name, and we send the file to your Etsy messages within 24 hours, to print at home or send by phone.')]
ids=lambda n:n.split(' ')[0].lower()
top=[v for v in V if v[0] in('Spanish','French','Korean','Italian')]
hero='<div class="ch many">'+''.join(f'<a href="{u(v[8])}" target="_blank" rel="noopener"><img src="{I+v[9]}.jpg" alt="{E(v[0])} Valentine’s card with a name on it" width="570" height="570"{"" if n==0 else " loading=lazy"}><b>{v[0]} Valentine’s card</b></a>' for n,v in enumerate(top))+'</div><div class="chb"><p>Tap a card to add their name, £1.99 + VAT each. Sent to your Etsy messages within 24 hours, to print at home or send by phone.</p></div>'
def row(v):
    n,l,g,tr,say,lv,ls,note,i,p=v;d=' dir="rtl"' if l=='ar' else ''
    r=f'<li id="{ids(n)}"><b>{n}</b>: <b lang="{l}"{d} style="font-size:1.25em">{g}</b>'
    if tr or say: r+='<br><i>'+' · '.join(x for x in(tr,f'say it: {say}' if say else '') if x)+'</i>'
    if n!='English': r+=f'<br>I love you: <b lang="{l}"{d}>{lv}</b> <i>{ls}</i>'
    if note: r+=f'<br><small>{note}</small>'
    return r+f'<br><a href="{u(i)}" target="_blank" rel="noopener">💌 {n.split(" (")[0]} Valentine’s card with their name, £1.99 + VAT →</a></li>'
main=f'''<section class="festhero" style="--fh:#b5174b">
<div class="fe" aria-hidden="true">💘</div>
<h1 class="pt">Happy Valentine’s Day in 14 languages</h1>
<p class="fdate">Valentine’s Day: Sunday 14 February 2027</p>
<p class="ffaith">How to say it, how to say “I love you”, and a card with their name</p>
{hero}
</section>
<section><div class="seo-text">
<p>The quickest answers: <b>Feliz San Valentín</b> in Spanish, <b>Joyeuse Saint-Valentin</b> in French, <b>Buon San Valentino</b> in Italian and <b>Alles Liebe zum Valentinstag</b> in German. All 14 are below, with how to pronounce them.</p>
<h2>How to say Happy Valentine’s Day and I love you</h2>
<div class="card"><ul class="gl">{''.join(map(row,V))}</ul></div>
<p><small>The “say it” guides are close English spellings, not exact sounds.</small></p>
</div></section>
<section><div class="seo-text">
<h2>What to write in the card</h2>
<p>Keep it short: the greeting in their language, their name, then one line of your own in the language you share. A few easy ones:</p>
<ul class="gl"><li>“Feliz San Valentín, Sofía. Te quiero.”</li><li>“Joyeuse Saint-Valentin, mon amour.”</li><li>“Buon San Valentino. Ti amo.”</li></ul>
<h2>Is it always on 14 February?</h2>
<p>Mostly. Brazil has its own day for couples on 12 June. In Japan and South Korea women often give chocolate on 14 February, and men return the gift on White Day, 14 March.</p>
<h2>Questions people ask</h2>
{''.join(f'<h3>{E(q,False)}</h3><p>{E(a,False)}</p>' for q,a in F)}
</div>
<p class="soon" style="margin-top:12px"><a href="valentines.html">💝 Valentine’s Day: gifts and traditions</a> · <a href="valentines-card-french-spanish-german.html">French, Spanish and German cards</a> · <a href="index.html">All world festivals</a></p>
</section>
'''
t=src
a=t.index('<section class="festhero"');b=t.index('<!--shopgrid-->')
t=t[:a]+main+t[b:]
t=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',t,count=1)
for k,v in(('name="description"',desc),('property="og:description"',desc),('property="og:title"',title)):
    t=re.sub(re.escape(k)+r' content="[^"]*"',lambda m:f'{k} content="{v}"',t,count=1)
t=t.replace('https://www.greetglobe.com/valentines-card-french-spanish-german.html',f'https://www.greetglobe.com/{fn}',2)
ld=[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":x}} for q,x in F]},
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://www.greetglobe.com/"},{"@type":"ListItem","position":2,"name":"Valentine’s Day","item":"https://www.greetglobe.com/valentines.html"},{"@type":"ListItem","position":3,"name":"Happy Valentine’s Day in 14 languages","item":f"https://www.greetglobe.com/{fn}"}]}]
t=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>',t,count=1,flags=re.S)
open(fn,'w',encoding='utf-8').write(t)
# festival pages
def top_block(cards,s,line):
    return '<div class="ch many">'+''.join(f'<a href="{u(i,s)}" target="_blank" rel="noopener"><img src="{I+p}.jpg" alt="{a} with a name on it" width="570" height="570"{"" if n==0 else " loading=lazy"}><b>{a}</b></a>' for n,(i,p,a) in enumerate(cards))+f'</div><div class="chb"><p>{line}</p></div>'
LINE='Tap a card to add their name, £1.99 + VAT each. Sent to your Etsy messages within 24 hours, to print at home or send by phone.'
def page(f,site,cards,line,title,desc,faq):
    s=open(f,encoding='utf-8').read()
    if 'class="ch many"' not in s:
        i=s.index('</section>',s.index('class="festhero"') if 'class="festhero"' in s else s.index('<h1'))
        s=s[:i]+top_block(cards,site,line)+'\n'+s[i:]
        s=s.replace('</head>',CSS+'\n</head>',1)
    s=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',s,count=1)
    for k,v in(('name="description"',desc),('property="og:description"',desc),('property="og:title"',title)):
        s=re.sub(re.escape(k)+r' content="[^"]*"',lambda m:f'{k} content="{v}"',s,count=1)
    s=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda m:m[1]+I+cards[0][1]+'.jpg',s)
    s=s.replace('"dateModified": "2026-12-11"','"dateModified": "2026-12-27"')
    if 'id="faq"' not in s:
        h='<section id="faq"><div class="seo-text"><h2>❓ Questions people ask</h2>'+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in faq)+'</div></section>\n'
        g=s.index('<section>',s.index('around the world</h2>')-400) if 'around the world</h2>' in s else s.index('<footer')
        s=s[:g]+h+s[g:]
        j={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in faq]}
        s=s.replace('</head>','<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False)+'</script>\n</head>',1)
    assert len(title)<=65 and len(desc)<=160,(f,len(title),len(desc))
    open(f,'w',encoding='utf-8').write(s)
page('lunar-new-year.html','greetglobe',[(4630107931,'4692e7/9101846687/il_570xN.9101846687_3geb','Chinese New Year card'),(4632239436,'bbebc2/8980731652/il_570xN.8980731652_a4hu','Vietnamese Tết card'),(4632233617,'42e8e4/9108472300/il_570xN.9108472300_pbva','Korean Seollal card'),(4640846532,'3d96e1/9044754414/il_570xN.9044754414_hfhl','Red envelopes')],
 'Tap one to add their name. Cards £1.99 + VAT, printable red envelopes £3.88 + VAT. Sent to your Etsy messages within 24 hours.',
 'When is Lunar New Year 2027? 6 February, Year of the Goat','Lunar New Year 2027 is Saturday 6 February, the Year of the Goat (Seollal is 7 February). Traditions, greetings, and cards and red envelopes with their name.',
 [('When is Lunar New Year 2027?','Saturday 6 February 2027 for Chinese New Year and Vietnamese Tết. In Korea, Seollal is Sunday 7 February 2027.'),('What animal is 2027?','The Goat, also called the Sheep or Ram. The year runs until the next Lunar New Year in 2028.'),('What do you say at Lunar New Year?','In Mandarin “Xīn nián kuài lè”, in Cantonese “Gong hei fat choy”, in Vietnamese “Chúc Mừng Năm Mới” and in Korean “Saehae bok mani badeuseyo”.')])
page('valentines.html','greetglobe',[(4630107519,'a51027/9054028814/il_570xN.9054028814_nzwt','Valentine’s card')]+[(v[8],v[9],v[0]+' Valentine’s card') for v in V if v[0] in('Spanish','French','Italian')],LINE,
 'Valentine’s Day 2027: Cards With Their Name in 14 Languages','Valentine’s Day 2027 is Sunday 14 February. Cards with their name in 14 languages, gifts for couples, and how the day is celebrated around the world.',
 [('When is Valentine’s Day 2027?','Sunday 14 February 2027.'),('How do you say Happy Valentine’s Day in other languages?','“Feliz San Valentín” in Spanish, “Joyeuse Saint-Valentin” in French and “Buon San Valentino” in Italian. <a href="happy-valentines-day-in-different-languages.html">See all 14 languages, with how to pronounce them →</a>'),('Can I order a Valentine’s card at the last minute?','Yes. Our printable cards aren’t posted. We add the name and send the file to your Etsy messages within 24 hours, to print at home or send by phone.')])
s=open('valentines.html',encoding='utf-8').read()
if s.count(fn)<2: s=s.replace('<section id="langcards"><h2>💌 Cards in their language</h2><div class="card"><ul class="gl">',f'<section id="langcards"><h2>💌 Cards in their language</h2><div class="card"><ul class="gl"><li><a href="{fn}">Happy Valentine’s Day in 14 languages: how to say it, and a card in each →</a></li>',1)
open('valentines.html','w',encoding='utf-8').write(s)
s=open('index.html',encoding='utf-8').read()
s=s.replace('href="valentines-card-french-spanish-german.html" style="--fh:#b5174b"><span>💘</span>Valentine\'s cards<small>14 Feb 2027 · English, French, Spanish, German</small>',f'href="{fn}" style="--fh:#b5174b"><span>💘</span>Valentine\'s cards<small>14 Feb 2027 · 14 languages, with how to say it</small>');assert fn in s
open('index.html','w',encoding='utf-8').write(s)
D=('4636260191','4636036843','4640846532','4640886467','4636037740','4636037822')
for f in glob.glob('*.html'):
    s=o=open(f,encoding='utf-8').read()
    s=s.replace('(printable, from 99p)','(printable, £1.99 + VAT)')
    for i in D: s=re.sub(r'(<a class="pcard" href="https://www\.etsy\.com/listing/'+i+r'"(?:(?!</a>).)*?<span>£[\d.]+)(</span>)',r'\1 + VAT\2',s,flags=re.S)
    if s!=o: open(f,'w',encoding='utf-8').write(s);print('prices',f)
m=open('sitemap.xml').read()
if fn not in m: m=m.replace('<url>',f'<url><loc>https://www.greetglobe.com/{fn}</loc><lastmod>2026-12-27</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>\n<url>',1)
for f in('lunar-new-year','valentines'): m=re.sub(rf'({f}\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-27',m)
open('sitemap.xml','w').write(m)
# Orthodox (xmas-world)
import os;os.chdir('../xmas-world')
page('orthodox-christmas.html','xmasworld',[(4631904408,'acf8e6/9025717129/il_570xN.9025717129_lozu','Russian Christmas card'),(4631897373,'b68061/9025717387/il_570xN.9025717387_pnl3','Serbian Christmas card'),(4631897401,'451067/9025717951/il_570xN.9025717951_afvj','Amharic Christmas card'),(4631904468,'faffac/8977915604/il_570xN.8977915604_1gux','Ukrainian Christmas card')],LINE,
 'When is Orthodox Christmas 2027? 7 January, and Why','Orthodox Christmas is Thursday 7 January 2027. Why the date is different, who celebrates, greetings in Russian, Serbian and Amharic, and cards with their name.',
 [('When is Orthodox Christmas 2027?','Thursday 7 January 2027 for Russian, Serbian, Georgian, Ethiopian, Eritrean and Coptic Christians and many others. Greek and Cypriot churches, and many Ukrainian families, celebrate on 25 December.'),('Why is Orthodox Christmas on 7 January?','Those churches still use the older Julian calendar for their feasts. It now runs 13 days behind the everyday calendar, so 25 December in the Julian calendar falls on 7 January.'),('How do you say Merry Christmas to an Orthodox friend?','In Russian “S Rozhdestvom Khristovym”, in Serbian “Hristos se rodi” (the reply is “Vaistinu se rodi”) and in Amharic “Melkam Genna”. <a href="merry-christmas-in-russian.html">Russian</a>, <a href="merry-christmas-in-serbian.html">Serbian</a> and <a href="merry-christmas-in-amharic.html">Amharic</a> each have their own page, with how to say it.')])
s=open('orthodox-christmas.html',encoding='utf-8').read()
s=re.sub(r'(cards[^<(]*\()(£(?:7\.99|13\.99|24\.99))\)',r'\1\2 + VAT)',s)
open('orthodox-christmas.html','w',encoding='utf-8').write(s)
m=open('sitemap.xml').read();m=re.sub(r'(orthodox-christmas\.html</loc><lastmod>)[\d-]+',r'\g<1>2026-12-27',m);open('sitemap.xml','w').write(m)
