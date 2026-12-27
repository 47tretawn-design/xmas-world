"""25 Dec 2026: picture + buy button at the top of the 10 card pages; honest 'how it works'; '+ VAT' on digital prices; drops the ItemList Google rejects."""
import re,html
I='https://i.etsystatic.com/69360999/r/il/'
P={'arabic-eid-mubarak-card':[('4630118606','f096eb/9054037798/il_570xN.9054037798_8v66.jpg','Arabic Eid card')],
'arabic-mothers-day-card':[('4636036599','9a9279/9057380715/il_570xN.9057380715_77iv.jpg','Arabic Mother’s Day card')],
'chinese-new-year-card-2027':[('4630107931','4692e7/9101846687/il_570xN.9101846687_3geb.jpg','Chinese New Year card')],
'hindi-mothers-day-card':[('4636036501','25a079/9009561898/il_570xN.9009561898_5v2s.jpg','Hindi Mother’s Day card')],
'indian-language-birthday-card':[('4630120068','6e603a/9054037244/il_570xN.9054037244_1npy.jpg','Hindi birthday card'),('4630119650','8d6abc/9101843859/il_570xN.9101843859_l6cj.jpg','Punjabi birthday card'),('4630119764','d8880d/9101844785/il_570xN.9101844785_ggqw.jpg','Gujarati birthday card'),('4630109895','5e0022/9101845497/il_570xN.9101845497_az29.jpg','Tamil birthday card')],
'korean-new-year-seollal-card':[('4632233617','a46450/9028538743/il_570xN.9028538743_c2y4.jpg','Korean Seollal card')],
'spanish-mothers-day-card':[('4636036541','098901/9009562114/il_570xN.9009562114_ksof.jpg','Spanish Mother’s Day card')],
'urdu-eid-mubarak-card':[('4636036435','45baed/9057379783/il_570xN.9057379783_8uh4.jpg','Urdu Eid card')],
'valentines-card-french-spanish-german':[('4630118826','eb2745/9101853037/il_570xN.9101853037_j96l.jpg','French Valentine’s card'),('4630108861','15b3de/9101852701/il_570xN.9101852701_4dei.jpg','Spanish Valentine’s card'),('4630118860','d40386/9054039658/il_570xN.9054039658_t927.jpg','German Valentine’s card')],
'vietnamese-tet-card':[('4632239436','bbebc2/8980731652/il_570xN.8980731652_a4hu.jpg','Vietnamese Tết card')]}
CSS='<style>.ch{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;margin:18px auto 6px;max-width:900px}.ch a{display:block;color:#fff;text-decoration:none;text-align:center;flex:0 1 300px}.ch img{width:100%;height:auto;border-radius:14px;display:block;box-shadow:0 8px 26px rgba(0,0,0,.4)}.ch.many a{flex:0 1 calc(50% - 7px);max-width:200px}.ch.many img{border-radius:10px}.ch b{display:block;margin-top:8px}.chb{text-align:center;margin:14px 0 6px}.chb .btn{font-size:1.15rem;padding:16px 28px}.chb p{opacity:.88;margin-top:10px;font-size:.95rem}</style>'
for k,c in P.items():
    f=k+'.html';s=open(f,encoding='utf-8').read()
    if 'class="ch' not in s:
        many=len(c)>1;u=lambda i:f'https://www.etsy.com/listing/{i}?utm_source=greetglobe&utm_medium=site&utm_campaign=cardhero'
        h=f'<div class="ch{" many" if many else ""}">'+''.join(f'<a href="{u(i)}" target="_blank" rel="noopener"><img src="{I+p}" alt="{a} with a name on it" width="570" height="570"{"" if n==0 else " loading=lazy"}>'+(f'<b>{a}</b>' if many else '')+'</a>' for n,(i,p,a) in enumerate(c))+'</div>'
        h+=('<div class="chb"><p>Tap a card to add their name, £1.99 + VAT each. Sent to your Etsy messages within 24 hours, to print at home or send by phone.</p></div>' if many else f'<div class="chb"><a class="btn btn-gold" href="{u(c[0][0])}" target="_blank" rel="noopener">💌 Put their name on this card, £1.99 + VAT</a><p>Sent to your Etsy messages within 24 hours. Print it at home or send it by phone.</p></div>')
        a,b=s.split('</section>',1);assert 'festhero' in a[-1500:],f
        s=a.rstrip()+'\n'+h+'\n</section>'+b;s=s.replace('</head>',CSS+'\n</head>',1)
    s=re.sub(r'\{"@context": "https://schema\.org", "@type": "ItemList".*?\]\}, (?=\{"@context")','',s,count=1)
    s=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda m:m[1]+I+c[0][1],s)
    s=re.sub(r'<b>£(1\.99|1\.49|7\.99)</b>',r'<b>£\1 + VAT</b>',s)
    s=s.replace('We design it by hand and send it to your Etsy messages and email','We add the name and send it to your Etsy messages')
    open(f,'w',encoding='utf-8').write(s)
import glob
for f in glob.glob('*.html'):
    s=open(f,encoding='utf-8').read();n=s.replace('We design it by hand and send it to your Etsy messages and email','We add the name and send it to your Etsy messages').replace('to your Etsy messages and email','to your Etsy messages')
    if n!=s: open(f,'w',encoding='utf-8').write(n);print('wording',f)
