"""Builds happy-new-year-in-<lang>.html + happy-new-year-in-languages.html from the merry-christmas-in-tagalog.html template (24 Dec 2026).
Run from the repo root. Search Console showed the merry-christmas-in-* pages are the site's best Google performers."""
import re, json, html
T=open('merry-christmas-in-tagalog.html',encoding='utf-8').read()
E=lambda s: html.escape(s,quote=False)
CARD=lambda i:f'https://www.etsy.com/listing/{i}?utm_source=xmasworld&utm_medium=site&utm_campaign=newyear27'
# slug, name, flag, lang tag, rtl, greeting, roman, say, card id, card label, rows[(when, phrase, roman/say, meaning)], message(native, english), customs[], extra Q&A[], merry page
D=[
('tagalog','Tagalog (Filipino)','🇵🇭','tl',0,'Manigong Bagong Taon!','','mah-NEE-gong BAH-gong tah-OHN',4644485716,'Filipino',
 [('Polite, to elders','Manigong Bagong Taon po!','mah-NEE-gong BAH-gong tah-OHN poh','“Po” adds respect'),('To reply','Manigong Bagong Taon din!','… deen','Happy New Year to you too')],
 ('Manigong Bagong Taon sa iyo at sa pamilya mo!','Happy New Year to you and your family!'),
 ['Families in the Philippines stay up for Media Noche, the midnight feast on 31 December.','Many homes put out 12 round fruits, one for each month, because round shapes stand for coins and good luck. Polka dots are worn for the same reason.','Children jump at midnight in the hope of growing taller, and people make as much noise as they can to see off bad luck.'],
 [('How do you say Happy New Year in the Philippines?','Most people say “Manigong Bagong Taon”, which wishes someone a prosperous New Year. English “Happy New Year” is also used everywhere.')]),
('hindi','Hindi','🇮🇳','hi',0,'नया साल मुबारक!','Naya saal mubarak','nuh-YAA saal moo-BAA-ruk',4644491933,'Hindi',
 [('More formal','नव वर्ष की शुभकामनाएँ','Nav varsh ki shubhkaamnaayen','Best wishes for the New Year'),('To reply','आपको भी!','Aapko bhee','You too')],
 ('आपको और आपके परिवार को नए साल की शुभकामनाएँ!','New Year wishes to you and your family! (Aapko aur aapke parivaar ko naye saal ki shubhkaamnaayen)'),
 ['1 January is marked across India with parties, family meals and fireworks in the big cities.','India also has many traditional New Years on other dates. Gujarati New Year follows Diwali, while Ugadi, Baisakhi, Puthandu and Pohela Boishakh fall in spring.'],
 [('Should I say Naya Saal Mubarak or Nav Varsh ki Shubhkamnayein?','Both are correct. “Naya saal mubarak” is friendly and common in speech. “Nav varsh ki shubhkaamnaayen” is more formal and is often used in cards.')]),
('arabic','Arabic','🌙','ar',1,'سنة جديدة سعيدة','Sana jadeeda sa’eeda','SAH-nah ja-DEE-dah sa-EE-dah',4644485224,'Arabic',
 [('For any celebration','كل عام وأنتم بخير','Kull ‘aam wa antum bi-khayr','May you be well every year'),('To reply to a man','وأنت بخير','Wa anta bi-khayr','And may you be well'),('To reply to a woman','وأنتِ بخير','Wa anti bi-khayr','And may you be well')],
 ('كل عام وأنتم بخير وسنة جديدة سعيدة','May you be well every year, and Happy New Year'),
 ['1 January is celebrated in many Arab cities, with big firework shows in places such as Dubai.','The Islamic New Year is a different day. It falls on 1 Muharram in the Islamic calendar, so its date moves each year.'],
 [('What does Kul am wa antum bikhair mean?','It means “may you be well every year”. People use it for New Year, Eid and birthdays, so it is a safe choice for any celebration.')]),
('german','German','🇩🇪','de',0,'Frohes neues Jahr!','','FROH-es NOY-es yar',4630108839,'German',
 [('Before midnight','Guten Rutsch!','GOO-ten rootsh','Have a good slide (into the New Year)'),('Short and friendly','Frohes Neues!','FROH-es NOY-es','Happy New one'),('To reply','Danke, gleichfalls!','DUN-kuh GLYKH-fulss','Thanks, same to you')],
 ('Ich wünsche dir und deiner Familie ein frohes neues Jahr!','I wish you and your family a Happy New Year!'),
 ['New Year’s Eve is called Silvester. Many families watch the short comedy “Dinner for One” on television.','Raclette and fondue are favourite Silvester meals, and people give small lucky charms such as marzipan pigs, four-leaf clovers and chimney sweeps.'],
 [('When do you say Guten Rutsch?','Say “Guten Rutsch” in the last days of December, up to midnight on New Year’s Eve. After midnight, say “Frohes neues Jahr”.')]),
('japanese','Japanese','🇯🇵','ja',0,'あけましておめでとうございます','Akemashite omedetou gozaimasu','ah-keh-MAH-shteh oh-meh-deh-TOH goh-zai-mahss',4630118032,'Japanese',
 [('Before midnight','よいお年を','Yoi otoshi o','Have a good New Year'),('To friends','あけおめ!','Ake ome','Short, casual version'),('Often added after it','今年もよろしくお願いします','Kotoshi mo yoroshiku onegaishimasu','Please be good to me again this year')],
 ('あけましておめでとうございます。今年もよろしくお願いします。','Happy New Year. I look forward to another year with you.'),
 ['People eat toshikoshi soba, long “year-crossing” noodles, on 31 December.','In the first days of January many people make hatsumode, their first visit of the year to a shrine or temple. Children receive otoshidama, money in small envelopes.','New Year postcards called nengajo are posted in December so that they arrive on 1 January.'],
 [('When do you say Akemashite omedetou?','Only from 1 January onwards, because it congratulates someone on the year that has opened. In December, say “Yoi otoshi o” instead.')]),
('spanish','Spanish','🇪🇸','es',0,'¡Feliz Año Nuevo!','','feh-LEES AH-nyoh NWEH-voh',4630108765,'Spanish',
 [('More formal','¡Próspero Año Nuevo!','PROSS-peh-roh AH-nyoh NWEH-voh','A prosperous New Year'),('To reply','¡Igualmente!','ee-gwal-MEN-teh','Same to you')],
 ('¡Feliz Año Nuevo para ti y tu familia!','Happy New Year to you and your family!'),
 ['In Spain, people eat 12 grapes at midnight, one with each chime of the clock. Many watch the clock at Puerta del Sol in Madrid.','In parts of Latin America, some people walk around the block with an empty suitcase, hoping for a year full of travel.'],
 [('Does the ñ in Año matter?','Yes. “Año” means year, but “ano” without the wave means anus, so always write ñ. On a phone, hold down the N key to find it.')]),
('french','French','🇫🇷','fr',0,'Bonne année !','','bun ah-NAY',4630108805,'French',
 [('With good health','Bonne année et bonne santé !','bun ah-NAY ay bun sahn-TAY','Happy New Year and good health'),('To reply to a friend','Merci, à toi aussi !','mehr-SEE ah twah oh-SEE','Thanks, you too'),('To reply politely','Merci, à vous aussi !','mehr-SEE ah voo oh-SEE','Thank you, you too')],
 ('Bonne année à toi et à toute ta famille !','Happy New Year to you and all your family!'),
 ['New Year’s Eve is the Réveillon de la Saint-Sylvestre, with a long late dinner.','In France, New Year wishes and cards are fine to send all through January.'],
 [('Is it too late to say Bonne année in January?','No. In France people wish each other “Bonne année” when they first meet in the new year, right through January.')]),
('portuguese','Portuguese','🇧🇷','pt',0,'Feliz Ano Novo!','','feh-LEES AH-noo NOH-voo',4644491833,'Portuguese',
 [('In Portugal, before midnight','Boas entradas!','BOH-ush en-TRAH-dush','A good start (to the year)'),('To reply','Igualmente!','ee-gwahl-MEN-tchee (Brazil)','Same to you')],
 ('Feliz Ano Novo para você e sua família!','Happy New Year to you and your family! (Brazil)'),
 ['In Brazil many people wear white on New Year’s Eve. On the beach some jump over seven waves and make a wish on each.','In Portugal it is traditional to eat 12 raisins at midnight, one for each chime.'],
 [('Is it Feliz Ano Novo in Brazil and Portugal?','Yes, the greeting is the same in both. In Brazil the first word sounds like “feh-LEES”; in Portugal it is closer to “feh-LEESH”.')]),
('italian','Italian','🇮🇹','it',0,'Buon anno!','','bwon AHN-noh',4644485188,'Italian',
 [('In full','Felice anno nuovo!','feh-LEE-cheh AHN-noh NWOH-voh','Happy New Year'),('To reply','Altrettanto!','ahl-tret-TAHN-toh','Same to you'),('To reply to a friend','Grazie, anche a te!','GRAH-tsyeh AHN-keh ah teh','Thanks, you too')],
 ('Buon anno a te e alla tua famiglia!','Happy New Year to you and your family!'),
 ['Lentils are eaten at New Year because they look like little coins. They are often served with cotechino, a pork sausage.','Wearing red underwear on New Year’s Eve is said to bring good luck.'],
 [('Is it Buon anno or Felice anno nuovo?','Both mean Happy New Year. “Buon anno” is what people say most often. “Felice anno nuovo” is a little more formal and is common in cards.')]),
('chinese','Chinese','🇨🇳','zh',0,'新年快乐!','Xīnnián kuàilè','shin-nyen kwhy-luh',4644491807,'Chinese',
 [('For 1 January','元旦快乐!','Yuándàn kuàilè','Happy New Year’s Day'),('In Cantonese','新年快樂!','San nin faai lok','Happy New Year'),('At Chinese New Year','恭喜发财!','Gōngxǐ fācái','Wishing you prosperity')],
 ('祝你和家人新年快乐!','Happy New Year to you and your family! (Zhù nǐ hé jiārén xīnnián kuàilè)'),
 ['1 January is called Yuándàn (元旦) and is a public holiday in China.','The bigger celebration is Chinese New Year, or Spring Festival. In 2027 it falls on Saturday 6 February and begins the Year of the Goat.'],
 [('Can I say Xinnian kuaile on 1 January?','Yes. “Xīnnián kuàilè” works for both New Years. “Yuándàn kuàilè” is only for 1 January.')]),
('korean','Korean','🇰🇷','ko',0,'새해 복 많이 받으세요!','Saehae bok mani badeuseyo','seh-heh bok mah-nee bah-duh-seh-yoh',0,'Korean',
 [('To close friends','새해 복 많이 받아!','Saehae bok mani bada','Casual version'),('To reply','새해 복 많이 받으세요!','Saehae bok mani badeuseyo','Just say the same back')],
 ('새해 복 많이 받으세요!','May you receive many blessings in the New Year!'),
 ['On New Year’s Eve crowds in Seoul gather to hear the Bosingak bell, and many people watch the first sunrise of the year.','Lunar New Year, called Seollal, is the bigger family holiday. In 2027 Seollal is on Sunday 7 February. Families eat tteokguk, a rice cake soup.'],
 [('What does Saehae bok mani badeuseyo mean?','Word for word it means “please receive many New Year blessings”. It is used on 1 January and again at Seollal.')]),
('polish','Polish','🇵🇱','pl',0,'Szczęśliwego Nowego Roku!','','shchen-shlee-VEH-goh noh-VEH-goh ROH-koo',4644485388,'Polish',
 [('Traditional toast','Do siego roku!','doh SHEH-goh ROH-koo','An old New Year wish'),('To reply','Nawzajem!','nahv-ZAH-yem','Same to you')],
 ('Szczęśliwego Nowego Roku dla Ciebie i Twojej rodziny!','Happy New Year to you and your family!'),
 ['New Year’s Eve is called Sylwester. People go to balls, house parties and open-air concerts.','The days after Christmas and at New Year are a time for sending wishes to family and friends, wherever they live.'],
 [('How do you pronounce Szczęśliwego Nowego Roku?','Say “shchen-shlee-VEH-goh noh-VEH-goh ROH-koo”. The start is like the “sh-ch” in “fresh cheese”.')]),
('russian','Russian','🎄','ru',0,'С Новым годом!','S Novym godom','s NOH-vym GOH-dum',4648885047,'Russian',
 [('Before midnight','С наступающим!','S nastupayushchim (s nah-stoo-PAH-yoo-shim)','Happy coming New Year'),('To reply','И вас тоже!','I vas tozhe (ee vahss TOH-zheh)','You too')],
 ('С Новым годом! Счастья и здоровья!','Happy New Year! Happiness and health!'),
 ['New Year is the biggest family holiday of the winter in Russian-speaking homes, with a tree, presents and Olivier salad.','Many families also mark the Old New Year on 14 January, which comes from the older Julian calendar.'],
 [('What does S nastupayushchim mean?','It is a short way of saying “happy coming New Year”. Use it on 31 December and in the days before, then switch to “S Novym godom” at midnight.')]),
('ukrainian','Ukrainian','🇺🇦','uk',0,'З Новим роком!','Z Novym rokom','z noh-VIM ROH-kom',4644492193,'Ukrainian',
 [('In full','Щасливого Нового року!','Shchaslyvoho Novoho roku','Happy New Year'),('To reply','Дякую, і вас також!','Dyakuyu, i vas takozh','Thank you, you too')],
 ('З Новим роком! Миру, здоров’я та щастя!','Happy New Year! Peace, health and happiness!'),
 ['Families gather for a late meal on 31 December and toast the new year at midnight.','Malanka, a folk New Year celebration with songs, costumes and carolling, is still loved in many parts of Ukraine.'],
 [('Is Happy New Year in Ukrainian the same as in Russian?','No. They look similar, but Ukrainian is “З Новим роком” (Z Novym rokom) and Russian is “С Новым годом” (S Novym godom).')]),
('greek','Greek','🇬🇷','el',0,'Καλή Χρονιά!','Kali chronia','kah-LEE khroh-NYAH',4644492137,'Greek',
 [('For many occasions','Χρόνια Πολλά!','Chronia polla (KHROH-nyah poh-LAH)','Many years (to you)'),('To reply','Επίσης!','Episis (eh-PEE-siss)','Same to you')],
 ('Καλή Χρονιά σε σένα και την οικογένειά σου!','Happy New Year to you and your family!'),
 ['Families cut the vasilopita, a cake with a coin hidden inside. Whoever finds the coin has good luck for the year.','In Greece, Saint Basil (Agios Vasilis) brings children their presents on 1 January. Some families smash a pomegranate on the doorstep for luck.'],
 [('What is the difference between Kali chronia and Chronia polla?','“Kali chronia” means “good year” and is said at New Year. “Chronia polla” means “many years” and is used for birthdays, name days and holidays.')]),
('dutch','Dutch','🇳🇱','nl',0,'Gelukkig Nieuwjaar!','','khuh-LUK-ikh NEE-oo-yahr',4644492071,'Dutch',
 [('Before or after midnight','De beste wensen!','duh BESS-tuh VEN-sen','Best wishes'),('To reply','Jij ook!','yay ohk','You too')],
 ('Gelukkig Nieuwjaar voor jou en je familie!','Happy New Year to you and your family!'),
 ['Oliebollen, deep-fried dough balls dusted with sugar, are the taste of New Year’s Eve in the Netherlands.','On 1 January thousands of people run into the cold North Sea for the New Year’s dive. The best known is at Scheveningen.'],
 [('Is it Gelukkig Nieuwjaar or Gelukkig Nieuw Jaar?','For the greeting on 1 January, write “Gelukkig Nieuwjaar” as two words. Nieuwjaar is the name of the day.')]),
('turkish','Turkish','🇹🇷','tr',0,'Mutlu yıllar!','','moot-LOO yuhl-LAR',4644485452,'Turkish',
 [('In full','Yeni yılınız kutlu olsun!','yeh-NEE yuh-luh-NUHZ koot-LOO ol-SOON','May your New Year be happy'),('To reply to a friend','Sana da!','sah-NAH dah','You too'),('To reply politely','Size de!','see-ZEH deh','You too')],
 ('Sana ve ailene mutlu yıllar!','Happy New Year to you and your family!'),
 ['New Year’s Eve is called Yılbaşı. Families share a big dinner, play games such as tombala and wait for the New Year lottery draw.','Some people smash a pomegranate at the door at midnight. The more seeds that scatter, the better the year.'],
 [('Does Mutlu yıllar also mean Happy Birthday?','Yes. “Mutlu yıllar” means “happy years”, so it is used for New Year and birthdays.')]),
('nigeria','Nigeria’s languages','🇳🇬','yo',0,'Ẹ kú ọdún tuntun!','Yoruba','eh koo aw-DOON toon-toon',4644485798,'Yoruba',
 [('In Hausa','Barka da sabuwar shekara!','BAR-kah dah sah-BOO-wahr sheh-KAH-rah','Greetings of the New Year'),('In Igbo','Afọ ọhụrụ ọma!','ah-FAW aw-HOO-roo AW-mah','Good New Year'),('In Nigerian Pidgin','Happy New Year o!','HAH-pee nyoo YEAR OH','Happy New Year')],
 ('Happy New Year o! Ẹ kú ọdún tuntun!','Happy New Year in Pidgin and Yoruba'),
 ['Many Nigerian Christians see in the new year at a Watch Night or crossover service in church on 31 December.','The holiday season is a time for travelling home, big family meals and parties. In Lagos it is known as Detty December.'],
 [('How do you say Happy New Year in Nigeria?','English is the official language, so “Happy New Year” is understood everywhere. In Yoruba it is “Ẹ kú ọdún tuntun”, in Hausa “Barka da sabuwar shekara”, in Igbo “Afọ ọhụrụ ọma” and in Pidgin “Happy New Year o!”')]),
]
import sys;sys.path.insert(0,'tools')
from newyear_langs_more import MORE
D+=MORE
_x={d[0]:d for d in D}
_x['german'][10].append(('In Austria','Prosit Neujahr!','PROH-zit NOY-yar','Cheers to the New Year'))
_x['german'][13].append(('How do you say Happy New Year in Austrian?','People in Austria speak German, so “Frohes neues Jahr” is right. “Prosit Neujahr!” is a favourite toast at midnight, and “Guten Rutsch” is said beforehand.'))
_x['arabic'][10].insert(1,('In Egypt','كل سنة وأنت طيب','Kull sana winta tayyib','Said to a man; to a woman, “winti tayyiba”'))
_x['arabic'][13].append(('How do you say Happy New Year in Egyptian Arabic?','In Egypt people say “Kull sana winta tayyib” to a man and “Kull sana winti tayyiba” to a woman. It wishes someone well every year.'))
_x['french'][13].append(('How do you say Happy New Year in Canadian French?','It is the same as in France: “Bonne année”. In Quebec you will also hear “Bonne et heureuse année”.'))
IMG=json.load(open('tools/ny_card_imgs.json'))
PRE='https://i.etsystatic.com/69360999/r/il/'
def pic(i,label,href=None): return f'<a class="nyc" href="{href or CARD(i)}" target="_blank" rel="noopener"><img src="{PRE}{IMG[str(i)]}.jpg" alt="{label} with a name on it" width="570" height="570"></a>'
STYLE='<style>.nyc{display:block;width:230px;max-width:62%;margin:0 auto 16px}.nyc img{display:block;width:100%;height:auto;border-radius:14px;box-shadow:0 8px 26px rgba(0,0,0,.4)}.ny-t{width:100%;max-width:760px;margin:0 auto;border-collapse:collapse;text-align:left}.ny-t td,.ny-t th{padding:12px;border-bottom:1px solid #2a5a7a;vertical-align:top}.ny-t th{color:#ffd166}.ny-t b{font-size:1.15rem;color:#fff}.ny-t a{color:#ffd166}.ny-t small{opacity:.85}</style>'
def head(t,title,desc,fn,faq,crumb):
    ld=[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},
        {"@context":"https://schema.org","@type":"Article","headline":title.split(' | ')[0],"description":desc,"inLanguage":"en-GB","datePublished":"2026-12-24","author":{"@type":"Organization","name":"Xmas-world.com"},"publisher":{"@type":"Organization","name":"Xmas-world.com","url":"https://www.xmas-world.com/"},"mainEntityOfPage":f"https://www.xmas-world.com/{fn}"}]
    A=lambda s: html.escape(s,quote=True)
    t=re.sub(r'<title>.*?</title>',lambda m:f'<title>{E(title)}</title>',t,count=1,flags=re.S)
    t=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+A(desc),t,count=1)
    t=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m[1]+A(title),t,count=1)
    t=re.sub(r'(<meta property="og:description" content=")[^"]*',lambda m:m[1]+A(desc),t,count=1)
    t=t.replace('merry-christmas-in-tagalog.html"',f'{fn}"',2)
    ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://www.xmas-world.com/"},{"@type":"ListItem","position":2,"name":title.split(' | ')[0],"item":f"https://www.xmas-world.com/{fn}"}]})
    t=re.sub(r'(?:<script type="application/ld\+json">.*?</script>\s*)+',lambda m:'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False).replace('</','<\\/')+'</script>\n',t,count=1,flags=re.S)
    return t.replace('</head>',STYLE+'\n</head>',1).replace('<p>Merry Christmas around the world</p>',f'<p>{crumb}</p>',1)
def assemble(t,main):
    a=t.index('<section class="mc-hero">');b=t.index('<footer>')
    return t[:a]+main+'\n'+t[b:]
def faqhtml(f): return '<section>\n<h2>❓ Questions people ask</h2>\n<div class="faq">'+''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in f)+'</div>\n</section>'
def chips(skip): return '<section>\n<h2>🌍 Happy New Year in other languages</h2>\n<div class="chips">'+''.join(f'<a href="happy-new-year-in-{d[0]}.html">{E(d[1])}</a>' for d in D if d[0]!=skip)+'</div>\n<p class="soon" style="margin-top:20px"><a href="happy-new-year-in-languages.html">← Happy New Year in all languages</a></p>\n</section>'
EXTRA_FAQ={'hindi': [('Happy New Year Hindi mein kaise likhte hain?', 'Write “नया साल मुबारक” or, more formally, “नव वर्ष की शुभकामनाएँ”. Many people also simply write “हैप्पी न्यू ईयर”, which is Happy New Year in Hindi letters.')], 'german': [('Is it Frohe Silvester or Frohes neues Jahr?', 'Silvester is New Year’s Eve, 31 December. For that evening people usually say “Guten Rutsch” or “Schönen Silvesterabend”. From midnight it is “Frohes neues Jahr”.')]}
files=[]
for slug,name,flag,lt,rtl,g,rom,say,card,cl,rows,msg,cust,qa,*_ in D:
    ng=slug=='nigeria';short='Nigeria' if ng else name;fn=f'happy-new-year-in-{slug}.html';dirn=' dir="rtl"' if rtl else ''
    gg=g.strip('!¡ ')
    title=(f'Happy New Year in Nigeria: Yoruba, Igbo, Hausa + Pidgin' if ng else f'Happy New Year in {name}: {rom or gg}')+' | How to Say It'
    if len(title)>68: title=title.replace(' | How to Say It','')
    desc=(f'How to say Happy New Year in Nigeria: {gg} (Yoruba), plus Hausa, Igbo and Pidgin, with how to say each one and a message to copy.' if ng else
          f'How to say Happy New Year in {name}: {gg}'+(f' ({rom})' if rom else '')+f'. How to say it, how to reply, and a message to copy.')
    base=[(f'How do you say Happy New Year in {short}?',(qa[0][1] if ng else f'Happy New Year in {name} is “{gg}”'+(f' ({rom})' if rom else '')+f', pronounced {say}.'))]
    faq=base+[q for q in qa if q[0]!=base[0][0]]
    faq+=EXTRA_FAQ.get(slug,[])
    if card: faq.append((f'Can I send a New Year card in {cl}?',f'Yes. Our printable {cl} New Year card has the greeting and any name you choose. You type the name on Etsy and we send the card file to your Etsy messages within 24 hours, to print at home or send by phone.'))
    cta=(f'<div class="mc-cta">{pic(card,E(cl)+" New Year card")}<a class="btn btn-gold" href="{CARD(card)}" target="_blank" rel="noopener">💌 Put their name on {'an' if cl[0] in 'AEIO' or cl=='Urdu' else 'a'} {cl} New Year card, £1.99 + VAT</a><p>We send it within 24 hours, so there’s still time for New Year. Print it at home or send it by phone.</p></div>' if card else
         {'korean':f'<div class="mc-cta">{pic(4632233617,"Korean Seollal card","https://www.greetglobe.com/korean-new-year-seollal-card.html")}<a class="btn btn-gold" href="https://www.greetglobe.com/korean-new-year-seollal-card.html" target="_blank" rel="noopener">💌 See our Korean Seollal card with their name</a><p>For Lunar New Year, 7 February 2027.</p></div>',
          'russian':f'<div class="mc-cta">{pic(4643472871,"Russian Old New Year card")}<a class="btn btn-gold" href="{CARD(4643472871)}" target="_blank" rel="noopener">💌 See our Russian Old New Year card with their name</a><p>For the Old New Year on 14 January. Sent to you within 24 hours.</p></div>'}[slug])
    if slug=='russian': cta=cta[:-6]+f'<p><a href="{CARD(4643472871)}" target="_blank" rel="noopener" style="color:#ffd166">Celebrating the Old New Year on 14 January? See that card →</a></p></div>'
    main=f'''<section class="mc-hero">
<h1 class="pt">{flag} How to say Happy New Year in {E(short)}</h1>
<div class="mc-box"><div class="mc-row"><h3>{'Happy New Year in Yoruba' if ng else 'Happy New Year in '+E(name)}</h3><div class="n" lang="{lt}"{dirn}>{E(g)}</div>{f'<div class="mc-tr">{E(rom)}</div>' if rom and not ng else ''}<div class="mc-say">Say it: <b>{E(say)}</b></div></div></div>
{cta}
</section>
<section>
<h2>🕛 {'In Hausa, Igbo and Pidgin' if ng else 'What to say, and how to reply'}</h2>
<div class="card" style="max-width:800px;margin:0 auto;overflow-x:auto"><table class="ny-t"><tr><th>{'Language' if ng else 'When'}</th><th>What to say</th></tr>{''.join(f'<tr><td>{E(w)}</td><td><b lang="{lt}"{dirn}>{E(p)}</b><br><small>{E(r)} · {E(m)}</small></td></tr>' for w,p,r,m in rows)}</table></div>
</section>
<section>
<h2>💬 Copy a message</h2>
<div class="greets"><button class="greet" data-g="{E(g)}">{E(g)} <span>Share</span></button>{'' if msg[0]==g else f'<button class="greet" data-g="{E(msg[0])}">{E(msg[0])} <span>Share</span></button>'}</div>
<p style="text-align:center;opacity:.85">{E(msg[1])}</p>
</section>
<section>
<div class="seo-text">
<h2>{'New Year in Nigeria' if ng else f'New Year traditions'}</h2>
{''.join(f'<p>{E(c)}</p>' for c in cust)}
</div>
</section>
{faqhtml(faq)}
{chips(slug)}'''
    merry='languages' if ng else slug
    main=main.replace('</p>\n</section>',f'</p>\n</section>') .rstrip()
    main=main[:main.rindex('</section>')]+f'<p class="soon"><a href="merry-christmas-in-{merry}.html">🎄 Merry Christmas in {"29 languages" if ng else E(name)} →</a></p>\n</section>'
    import os
    if not os.path.exists(f'merry-christmas-in-{merry}.html'): main=re.sub(r'<p class="soon"><a href="merry-christmas-in-[^<]*</a></p>\n','',main)
    open(fn,'w',encoding='utf-8').write(assemble(head(T,title,desc,fn,faq,'Happy New Year around the world'),main));files.append(fn);print(len(title),title)
# hub
G=open('../greetglobe/happy-new-year-in-different-languages.html',encoding='utf-8').read()
L=re.findall(r'<li><b>([^<]+)</b>: <b style="font-size:1.2em">([^<]+)</b>(?:<br><i>(.*?)</i>)?(.*?)</li>',G,re.S)
own={d[1].split(' (')[0]:d[0] for d in D};own['Filipino']='tagalog';own['Chinese (Mandarin)']='chinese';own['Yoruba']='nigeria';own['Scottish Gaelic (Hogmanay)']='scottish-gaelic'
rows=[]
for l,g,s,rest in sorted(L,key=lambda x:x[0]):
    c=re.search(r'listing/(\d+)',rest);s=re.sub(r'<[^>]+>','',s).split(' · ')[0]
    nm=f'<a href="happy-new-year-in-{own[l]}.html">{l}</a>' if l in own else l
    rows.append(f'<tr><td>{nm}</td><td><b>{g}</b><br><small>{s}</small>'+(f'<br><a href="{CARD(c[1])}" target="_blank" rel="noopener">💌 Send this one with their name</a>' if c else '')+'</td></tr>')
n=len(L);fn='happy-new-year-in-languages.html'
title=f'Happy New Year in {n} Languages: How to Say and Write It';desc=f'Happy New Year in {n} languages, A to Z, with how to pronounce each one: Spanish, French, German, Hindi, Arabic, Tagalog, Japanese, Chinese, Polish, Yoruba and more.'
faq=[('How do you say Happy New Year in different languages?','Spanish: ¡Feliz Año Nuevo! French: Bonne année ! German: Frohes neues Jahr! Italian: Buon anno! Portuguese: Feliz Ano Novo! Tagalog: Manigong Bagong Taon! Hindi: Naya saal mubarak. Japanese: Akemashite omedetou gozaimasu.'),
('Which countries celebrate New Year first?','Kiribati’s Line Islands, including Kiritimati, are the first inhabited places to reach 1 January. New Zealand and Australia follow a few hours later.'),
('When is Lunar New Year 2027?','Chinese New Year is on Saturday 6 February 2027. In Korea, Seollal is on Sunday 7 February 2027.')]
main=f'''<section class="mc-hero">
<h1 class="pt">🎆 Happy New Year in {n} languages</h1>
<p style="max-width:760px;margin:0 auto 14px">Find the language, say it out loud with the guide underneath, or tap a language for replies and a message to copy.</p>
<div class="mc-cta">{pic(4630117414,"New Year card")}<a class="btn btn-gold" href="{CARD(4630117414)}" target="_blank" rel="noopener">💌 Put their name on a New Year card, £1.99 + VAT</a><p>Sent to you within 24 hours, to print at home or send by phone.</p></div>
</section>
<section>
<h2>🗣️ A to Z list</h2>
<div class="card" style="max-width:800px;margin:0 auto;overflow-x:auto"><table class="ny-t"><tr><th>Language</th><th>Happy New Year</th></tr>{''.join(rows)}</table></div>
</section>
{faqhtml(faq)}
{chips('')}'''.replace('<p class="soon" style="margin-top:20px"><a href="happy-new-year-in-languages.html">← Happy New Year in all languages</a></p>','<p class="soon" style="margin-top:20px"><a href="merry-christmas-in-languages.html">🎄 Merry Christmas in 29 languages →</a></p>')
open(fn,'w',encoding='utf-8').write(assemble(head(T,title,desc,fn,faq,'Happy New Year around the world'),main));files.append(fn);print(n,len(title),title)
# links from every merry-christmas page + home + sitemap (idempotent)
import glob
for f in glob.glob('merry-christmas-in-*.html'):
    s=open(f,encoding='utf-8').read();k=f[19:-5]
    s=re.sub(r'<p style="text-align:center;margin-top:14px"><a href="happy-new-year-in-.*?</p>\n','',s)
    m={'yoruba':'nigeria','igbo':'nigeria','hausa':'nigeria','pidgin':'nigeria'}.get(k,k)
    has=any(d[0]==m for d in D);tgt=f'happy-new-year-in-{m if has else "languages"}.html'
    lab={'nigeria':'Happy New Year in Nigeria: Yoruba, Igbo, Hausa and Pidgin'}.get(m,f'How to say Happy New Year in {[d[1] for d in D if d[0]==m][0]}' if has else 'Happy New Year in 41 languages')
    i=s.index('</section>',s.index('<section class="mc-hero">') if '<section class="mc-hero">' in s else s.index('<h1'))
    s=s[:i]+f'<p style="text-align:center;margin-top:14px"><a href="{tgt}" style="color:#ffd166;font-weight:bold;font-size:1.1rem">🎆 Next: {lab} →</a></p>\n'+s[i:]
    open(f,'w',encoding='utf-8').write(s)
s=open('sitemap.xml').read()
for f in files:
    if f not in s: s=s.replace('</urlset>',f'<url><loc>https://www.xmas-world.com/{f}</loc><lastmod>2026-12-24</lastmod></url>\n</urlset>')
s=re.sub(r'(merry-christmas-in-[a-z]+\.html</loc><lastmod>)[^<]*',r'\g<1>2026-12-24',s);open('sitemap.xml','w').write(s)
s=open('index.html',encoding='utf-8').read()
if 'happy-new-year-in-languages.html' not in s:
    a=re.search(r'<a href="https://www\.greetglobe\.com/happy-new-year-in-different-languages\.html"[^>]*>',s);s=s.replace(a[0],'<a href="happy-new-year-in-languages.html" style="color:#ffd166;font-weight:bold">',1);open('index.html','w',encoding='utf-8').write(s)
# 25 Dec 2026 to 5 Jan 2027: the gold button on the Merry Christmas pages offers the New Year card instead (reverts by itself)
KEEP={'russian','serbian','amharic'}  # Christmas is on 7 January there, so the Christmas card still sells
N={d[0]:[d[8],d[9]] for d in D if d[8]};N['yoruba']=N.pop('nigeria');N['swahili']=[4644492397,'Swahili']
N={k:[v[0],v[1],IMG[str(v[0])]] for k,v in N.items()}
js="(function(){var n=new Date();if(/happy-new-year-in-/.test(location.pathname)&&n>=new Date(2026,11,31)){var q=document.querySelector('.mc-cta p');if(q&&/still time/.test(q.textContent))q.textContent='We send it to you within 24 hours. Print it at home or send it by phone.';return}var a=new Date(2026,11,25),b=new Date(2027,0,6);if(n<a||n>=b)return;var N="+json.dumps(N,separators=(',',':'))+",K="+json.dumps(sorted(KEEP))+",m=location.pathname.match(/merry-christmas-in-([a-z-]+)/);if(!m||K.indexOf(m[1])>=0)return;var c=N[m[1]]||[4630117414,'','"+IMG['4630117414']+"'],e=document.querySelector('.mc-cta');if(!e)return;var l=e.querySelector('a'),p=e.querySelector('p');l.href='https://www.etsy.com/listing/'+c[0]+'?utm_source=xmasworld&utm_medium=site&utm_campaign=newyear27';l.textContent='🎆 Next up: a New Year card with their name'+(c[1]?' in '+c[1]:'')+', £1.99 + VAT';var g=document.createElement('a');g.href=l.href;g.target='_blank';g.rel='noopener';g.style.cssText='display:block;width:210px;max-width:60%;margin:0 auto 16px';g.innerHTML='<img src=\""+PRE+"'+c[2]+'.jpg\" alt=\"New Year card with a name on it\" width=570 height=570 style=\"display:block;width:100%;height:auto;border-radius:14px\">';e.insertBefore(g,e.firstChild);if(p)p.textContent='Sent to you within 24 hours, so there is time before New Year. Print it at home or send it by phone.';})();\n"
open('nycta.js','w',encoding='utf-8').write(js)
for f in glob.glob('merry-christmas-in-*.html'):
    s=open(f,encoding='utf-8').read()
    if 'nycta.js' not in s: open(f,'w',encoding='utf-8').write(s.replace('</body>','<script src="nycta.js"></script>\n</body>',1))

# share picture = the page's own card (Facebook, WhatsApp), not the Christmas tree
import glob as _g
for _f in _g.glob('happy-new-year-in-*.html'):
    _t=open(_f,encoding='utf-8').read();_m=re.search(r'class="nyc"[^>]*><img src="(https://i\.etsystatic\.com/[^"]+)"',_t)
    _i=(_m[1] if _m else 'https://i.etsystatic.com/69360999/r/il/'+json.load(open('tools/ny_card_imgs.json'))['4630117414']+'.jpg').replace('il_570xN','il_1080xN')
    open(_f,'w',encoding='utf-8').write(re.sub(r'(property="og:image" content=")[^"]*',lambda k:k[1]+_i,_t))
