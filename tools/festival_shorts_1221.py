import cv2,subprocess,sys,numpy as np,random,math
from PIL import Image,ImageDraw,ImageFont
S="/mnt/user-data/uploads/xmas 2026 xmas world/iCloud Photos (2)/iCloud Photos/"
P='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf';CJ='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
W=(255,255,255,255);G=(255,214,110,255)
def F(k,s):
    if k=='p': return ImageFont.truetype(P,s)
    if k in('sc','jp','kr'): return ImageFont.truetype(CJ,s,index={'jp':0,'kr':1,'sc':2}[k])
    f=ImageFont.truetype(f'f/{k}.ttf',s,layout_engine=ImageFont.Layout.RAQM);ax=f.get_variation_axes()
    f.set_variation_by_axes([700 if b'eight' in a['name'] else 100 for a in ax]);return f
def fit(t,k,s,w=900):
    while F(k,s).getlength(t)>w: s-=2
    return F(k,s),s
def layer(lines,yc,col):
    im=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(im);R=[(t,)+fit(t,k,s)+(c,) for t,k,s,c in lines];hs=[int(s*1.42) for _,_,s,_ in R]
    w=max(f.getlength(t) for t,f,_,_ in R);y=yc-sum(hs)//2
    d.rounded_rectangle([540-w/2-40,y-26,540+w/2+40,y+sum(hs)+26],34,fill=col)
    for (t,f,s,c),h in zip(R,hs): d.text((540,y+h/2),t,font=f,fill=c,anchor='mm');y+=h
    return np.array(im).astype(np.float32)
def table(top,big,sub,rows,cols,foot,size,step,y0,col):
    im=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(im);d.rounded_rectangle([40,150,1040,1600],40,fill=col)
    for y,t,s,c in((225,top,60,W),(315,big,92,G),(410,sub,50,W),(1545,foot,48,G)): d.text((540,y),t,font=fit(t,'p',s,940)[0],fill=c,anchor='mm')
    n=math.ceil(len(rows)/cols);f=min((fit(r,'p',size,455 if cols==2 else 900) for r in rows),key=lambda q:q[1])[0]
    for i,r in enumerate(rows): d.text((75+(i//n)*490,y0+(i%n)*step),r,font=f,fill=G if i%2==0 else W,anchor='lm')
    return np.array(im).astype(np.float32)
NV=(8,12,46,170);RD=(92,6,34,185)
class Stars:
    def __init__(s,kind):
        random.seed(5);yy=np.linspace(0,1,1920)[:,None,None]
        a,b=((70,24,10),(30,10,4)) if kind=='star' else ((90,30,190),(60,10,110))
        s.bg=np.repeat((np.array(a)*(1-yy)+np.array(b)*yy),1080,1).astype(np.uint8);s.k=kind
        s.p=[(random.random()*1080,random.random()*1920,random.uniform(.5,1.6),random.random()*6.3) for _ in range(150 if kind=='star' else 34)]
        if kind=='heart':
            t=np.linspace(0,2*np.pi,80);s.h=np.stack([16*np.sin(t)**3,-(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))],1)
    def f(s,t):
        g=s.bg.copy()
        if s.k=='star':
            for x,y,z,ph in s.p: cv2.circle(g,(int(x+12*math.sin(t+ph)),int((y+t*45*z)%1920)),int(1+2.6*z),(235,235,235) if z<1.2 else (130,215,255),-1,cv2.LINE_AA)
        else:
            o=g.copy()
            for x,y,z,ph in s.p:
                c=(s.h*z*3.2+[x+20*math.sin(t+ph),(y-t*60*z)%2100-90]);cv2.fillPoly(o,[(c*16).astype(np.int32)],(120,90,255) if ph>3 else (170,150,255),cv2.LINE_AA,4)
            g=cv2.addWeighted(o,.55,g,.45,0)
        return g
def foot(clips,tint=None):
    for n,a,d in clips:
        p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(a),'-i',S+f'IMG_{n}.MOV','-vf','fps=30,scale=1080:1920','-frames:v',str(round(d*30)),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
        for i in range(round(d*30)):
            b=p.stdout.read(1080*1920*3);assert len(b)==1080*1920*3,(n,i);g=np.frombuffer(b,np.uint8).reshape(1920,1080,3).copy()
            yield cv2.addWeighted(g,.8,np.full_like(g,tint),.2,0) if tint else g
def greet(lang,t,k,pr,s=150,c=NV,meaning=None,pk='lat'): 
    L=[(lang,'p',58,W),(t,k,s,G),(pr,pk,54,W)]
    if meaning: L.append((meaning,'p',44,W))
    return layer(L,820,c)
A=[chr(65+i) for i in range(26)];M=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
PL=['Art Gallery','Beach Walk','Cinema','Dance Class','Escape Room','Funfair','Gin Bar','Hot Choc Bar','Ice Rink','Jazz Club','Karaoke','London Eye','Museum','Night Bus','Old Bookshop','Pizza Place','Quiz Night','Rooftop','Sofa','Theatre','Under the Stars','Vineyard','Waterfall','Xmas Market','Yacht','Zoo']
WH=['Your Crush','Your Best Friend','A Film Star','Your Mum','A Mystery Guest','A Puppy','Your Boss','A Royal','Your Ex','A Chef','Cupid','Your Soulmate']
def V(n):
    if n=='bef':  # 24 Dec 2026: what people say BEFORE midnight on New Year's Eve
        q=[('German','Guten Rutsch!','lat','GOO-ten rootsh','“Have a good slide!”'),('Japanese','よいお年を','jp','yoy oh-TOH-shee oh','“Have a good New Year”'),('Russian','С наступающим!','lat','s nah-stoo-PAH-yoo-shim','“Happy coming New Year”')]
        c=[(3,layer([('It’s not midnight yet!','p',84,G),('So what do people say','p',64,W),('instead of Happy New Year?','p',64,W)],820,NV))]+[(3,greet(a,b,k,d,150,NV,m)) for a,b,k,d,m in q]+[(3.5,layer([('What do YOU say?','p',84,G),('41 languages, and cards','p',56,W),('with THEIR name','p',56,W),('xmas-world.com','p',66,G)],820,NV))]
        c=[(a,np.roll(b,360,0)) for a,b in c]  # keep the clock face visible
        return c,foot([('1048',1,6),('1038',2.2,6),('1055',3.4,3.5)]),'g48.ogg',0,'ny27_before_midnight.mp4'
    if n=='ny': 
        q=[('Spanish','¡Feliz Año Nuevo!','lat','feh-LEES AH-nyoh NWEH-voh'),('French','Bonne année !','lat','bun ah-NAY'),('Hindi','नया साल मुबारक','dev','na-YAA saal mu-BAA-rak'),('Arabic','سنة جديدة سعيدة','ara','Sana jadida sa’ida'),('Japanese','あけましておめでとう','jp','a-ke-MA-shi-te o-me-de-TOH'),('Yoruba','Ẹ kú ọdún tuntun','lat','eh koo aw-DOON toon-TOON')]
        c=[(3,layer([('How do YOU say','p',70,W),('Happy New Year?','p',96,G)],820,NV))]+[(2,greet(*x,s=120)) for x in q]+[(3,layer([('Comment yours!','p',80,G),('Cards with THEIR name','p',56,W),('xmas-world.com','p',66,G)],820,NV))]
        return c,foot([('1038',2.2,8),('1043',2.6,4.6),('1055',2.6,4.4),('0999',99,0)][:3]),'g46.ogg',0,'ny27_languages.mp4'
    if n=='why':
        T=lambda *l,yc=840: layer(list(l),yc,NV)
        return [(3,T(('Why is Christmas','p',76,W),('on 7 January','p',96,G),('for millions?','p',76,W))),(3,T(('Many Orthodox churches','p',62,W),('keep an older calendar','p',66,G))),(3,T(('It runs','p',62,W),('13 days behind','p',98,G))),(3,T(('So 25 December','p',68,W),('lands on 7 January','p',74,G))),(3.4,T(('Russian · Serbian','p',62,G),('Georgian · Ethiopian','p',62,G),('Eritrean · Coptic','p',62,G),('families and more','p',54,W))),(3,T(('Is that your family?','p',68,W),('Tell me where','p',68,W),('xmas-world.com','p',70,G)))],Stars('star'),'ort.ogg',0,'ortho27_why_7_january.mp4'
    if n=='four':
        return [(3,layer([('Merry Christmas','p',92,G),('on 7 January','p',72,W),('How do you say it?','p',60,W)],840,NV)),(3,greet('Russian','С Рождеством','lat','s rahzh-dest-VOM',120)),(3,greet('Serbian','Срећан Божић','lat','SREH-chahn BOH-zheech',120)),(3,greet('Amharic (Ethiopia)','መልካም ገና','eth','mel-KAHM GEH-nah',150)),(3,greet('Arabic (Coptic families)','عيد ميلاد مجيد','ara','eed mee-LAAD ma-JEED',130)),(3,layer([('Where does your','p',66,W),('family celebrate?','p',66,W),('xmas-world.com','p',70,G)],840,NV))],Stars('star'),'ort.ogg',18,'ortho27_merry_christmas.mp4'
    if n=='old':
        return [(3,layer([('Two New Years','p',92,G),('in two weeks?','p',76,W)],840,NV)),(3.2,layer([('On the older calendar','p',60,W),('New Year is','p',60,W),('14 January','p',104,G)],840,NV)),(3.4,greet('Russian','Со Старым Новым годом','lat','sah STAH-rym NOH-vym GOH-dum',110,meaning='Happy Old New Year')),(3.4,greet('Serbian','Срећна Српска Нова година','lat','SRECH-nah SRP-skah NOH-vah GOH-dee-nah',110,meaning='Happy Serbian New Year')),(3,layer([('Do you celebrate both?','p',66,W),('xmas-world.com','p',70,G)],840,NV))],Stars('star'),'ort.ogg',6,'ortho27_old_new_year.mp4'
    if n=='love':
        q=[('French','Je t’aime','lat','zhuh TEM'),('Korean','사랑해','kr','sah-rahng-HEH'),('Arabic','أحبك','ara','oo-HEB-book'),('Gujarati','હું તને પ્રેમ કરું છું','guj','hoon tuh-ney prem kuh-roon choon'),('Swahili','Nakupenda','lat','nah-koo-PEN-dah'),('Mandarin','我爱你','sc','woh eye nee')]
        return [(3,layer([('How do you say','p',70,W),('I love you','p',112,G),('in their language?','p',66,W)],820,RD))]+[(2,greet(*x,s=140,c=RD)) for x in q]+[(3,layer([('Which one did I miss?','p',68,W),('Valentine’s cards','p',58,W),('greetglobe.com','p',70,G)],820,RD))],foot([('1043',2.6,4.6),('1038',2.2,13.4)],(120,40,230)),'val.ogg',0,'val27_i_love_you.mp4'
    if n=='ram':
        return [(3,layer([('What do you say','p',70,W),('in Ramadan?','p',104,G)],840,NV)),(3.2,greet('Arabic','رمضان مبارك','ara','ra-ma-DAAN moo-BAA-rak',140,meaning='Blessed Ramadan')),(3.2,greet('Also in Arabic','رمضان كريم','ara','ra-ma-DAAN ka-REEM',140,meaning='Generous Ramadan')),(3,greet('Turkish','Hayırlı Ramazanlar','lat','hi-yuhr-LUH ra-ma-zan-LAR',110)),(3,greet('Indonesian','Selamat berpuasa','lat','se-LA-mat ber-poo-AH-sa',110,meaning='Happy fasting')),(3.2,layer([('Ramadan is expected to','p',58,W),('start about 8 February','p',66,G),('What do YOU say?','p',60,W),('greetglobe.com','p',66,G)],840,NV))],Stars('star'),None,0,'ramadan27_greetings.mp4'
    if n=='eid':
        q=[('Arabic','عيد مبارك','ara','eed moo-BAA-rak',150),('Urdu','عید مبارک','ara','eed moo-BAA-rak',150),('Turkish','Bayramınız mübarek olsun','lat','by-ra-muh-NUHZ mu-ba-REK ol-SOON',100),('Indonesian','Selamat Idul Fitri','lat','se-LA-mat EE-dool FIT-ree',110),('Malay','Selamat Hari Raya','lat','se-LA-mat HA-ree RA-ya',110),('Hausa','Barka da Sallah','lat','BAR-ka da SAL-lah',120)]
        return [(3,layer([('How does YOUR family','p',68,W),('say Happy Eid?','p',100,G)],840,NV))]+[(2.4,greet(a,b,c,d,e)) for a,b,c,d,e in q]+[(3.2,layer([('Comment yours!','p',80,G),('Eid cards with THEIR name','p',54,W),('greetmama.com','p',68,G)],840,NV))],Stars('star'),None,0,'eid27_greetings.mp4'
    if n=='gift':
        def pic(i,no,t):
            im=Image.open(f'eid/{i}.webp').convert('RGB');im=im.resize((900,round(900*im.height/im.width)),3);h=min(im.height,900);im=im.crop((0,(im.height-h)//2,900,(im.height-h)//2+h))
            m=Image.new('L',(900,h));ImageDraw.Draw(m).rounded_rectangle([0,0,899,h-1],36,fill=255);o=Image.new('RGBA',(1080,1920));o.paste(im,(90,300),m)
            a=layer([(f'Gift {no}','p',56,W),(t,'p',84,G)],300+h+150,NV);return np.where(a[...,3:]>0,a,np.array(o).astype(np.float32))
        return [(3,layer([('5 Eid gifts','p',110,G),('with THEIR name on','p',76,W),('Which one is yours?','p',60,W)],840,NV)),(2.8,pic(4642175136,1,'A gift sack')),(2.8,pic(4631602149,2,'A mug')),(2.8,pic(4641623184,3,'A cushion')),(2.8,pic(4636041410,4,'An ornament')),(2.8,pic(4630117344,5,'A card to print')),(3.6,layer([('1, 2, 3, 4 or 5?','p',88,G),('Eid is expected','p',58,W),('9 or 10 March','p',70,W),('greetmama.com','p',68,G)],840,NV))],Stars('star'),None,0,'eid27_five_gifts.mp4'
    if n=='nam':
        q=[('Hilal','هلال','crescent moon'),('Farah','فرح','joy'),('Badr','بدر','full moon'),('Bushra','بشرى','good news'),('Siraj','سراج','lamp'),('Hiba','هبة','gift')]
        return [(3,layer([('Baby due in Ramadan?','p',74,W),('Which name','p',104,G),('would YOU pick?','p',84,W)],840,NV))]+[(2.4,layer([(a,'p',120,W),(b,'ara',150,G),(c,'p',62,W)],840,NV)) for a,b,c in q]+[(3.2,layer([('Comment your','p',76,G),('favourite','p',76,G),('All the names are at','p',50,W),('greetmama.com','p',68,G)],840,NV))],Stars('star'),None,0,'ramadan27_baby_names.mp4'
    if n=='jour':
        import pypdfium2 as PF
        D=PF.PdfDocument('gd/Ramadan-Good-Deeds-Journal-A4.pdf')
        def pp(p,t):
            im=D[p-1].render(scale=1.6).to_pil().convert('RGB').resize((820,1160),3);o=Image.new('RGBA',(1080,1920));o.paste(im,(130,190));a=layer([(t,'p',66,G)],1450,NV);return np.where(a[...,3:]>0,a,np.array(o).astype(np.float32))
        return [(3,layer([('Can your child','p',84,W),('do 30 kind things','p',96,G),('this Ramadan?','p',84,W)],840,NV)),(2.6,pp(1,'A 59-page journal')),(2.8,pp(11,'One mission a day')),(2.6,pp(10,'Light a lantern each time')),(2.4,pp(45,'Colouring')),(2.4,pp(48,'Puzzles')),(2.4,pp(57,'And a star at the end')),(3.4,layer([('What is one kind thing','p',60,W),('your child did today?','p',60,W),('Tell me below','p',80,G),('greetmama.com','p',66,G)],840,NV))],Stars('star'),None,0,'ramadan27_good_deeds.mp4'
    if n=='dua':
        sys.path.insert(0,'dua');from cards import C as DC,AR
        X={c[0]:c for c in DC};a1,a2=AR['breakfast'].split(' وَثَبَتَ');assert (a1+' وَثَبَتَ'+a2)==AR['breakfast'];a2='وَثَبَتَ'+a2
        return [(3,layer([('Do you know','p',76,W),('the dua for','p',76,W),('breaking your fast?','p',96,G)],840,NV)),(4.5,layer([(a1,'ara',96,G),('Dhahabadh-dhama’u','lat',56,W),('wabtallatil-‘urooq','lat',56,W)],820,NV)),(4,layer([(a2,'ara',96,G),('wa thabatal-ajru','lat',56,W),('in shaa’ Allah','lat',56,W)],820,NV)),(4,layer([('The thirst has gone,','p',62,W),('the veins are refreshed','p',62,W),('and the reward is certain,','p',62,W),('if Allah wills.','p',62,W),('Sunan Abi Dawud 2357','p',38,G)],840,NV)),(3.4,layer([('Save this for iftar','p',84,G),('7 more duas at','p',56,W),('greetmama.com','p',70,G)],840,NV))],Stars('star'),None,0,'ramadan27_iftar_dua.mp4'
    if n=='suh':
        q=[('Overnight oats','made at bedtime'),('Eggs on toast','10 minutes'),('Hummus and pitta','3 minutes'),('Yoghurt, fruit, oats','3 minutes'),('Beans on toast','5 minutes')]
        return [(3,layer([('Too tired to cook','p',80,W),('for suhoor?','p',104,G),('Try these 5','p',70,W)],840,NV))]+[(2.5,layer([(str(i),'p',120,W),(a,'p',92,G),(b,'p',58,W)],840,NV)) for i,(a,b) in enumerate(q,1)]+[(3.4,layer([('What do YOU have?','p',84,G),('Free weekly planner at','p',54,W),('greetmama.com','p',70,G)],840,NV))],Stars('star'),None,0,'ramadan27_suhoor.mp4'
    if n=='mum':
        q=[('Hindi','माँ','dev','maa'),('Arabic','أمي','ara','OOM-mee (my mum)'),('Yoruba','Ìyá','lat','ee-YAH'),('Spanish','Mamá','lat','ma-MAH'),('Mandarin','妈妈','sc','MAH-ma'),('Welsh','Mam','lat','mam')]
        return [(3,layer([('What do YOU','p',76,W),('call your mum?','p',100,G)],820,RD))]+[(1.9,greet(*x,s=190,c=RD)) for x in q]+[(3.2,layer([('Comment yours!','p',80,G),('UK Mother’s Day','p',56,W),('Sunday 7 March','p',62,W),('greetglobe.com','p',68,G)],820,RD))],Stars('heart'),'val.ogg',29,'mum27_languages.mp4'
    if n=='game':
        return [(6,table('What’s your','VALENTINE’S DATE?','1st letter of YOUR name',[f'{a} = {b}' for a,b in zip(A,PL)],2,'...now your birth month >>',40,79,510,(92,6,34,205))),(5,table('What’s your','VALENTINE’S DATE?','Your BIRTH MONTH = with who',[f'{a} = {b}' for a,b in zip(M,WH)],1,'Comment your date below',54,80,530,(92,6,34,205))),(3,layer([('Mine: Karaoke','p',76,W),('with A Puppy','p',84,G),('What’s yours?','p',66,W),('greetglobe.com','p',66,G)],840,RD))],Stars('heart'),'val.ogg',15,'val27_date_game.mp4'
n=sys.argv[1];C,bg,mus,off,out=V(n);D=sum(c[0] for c in C);N=round(D*30)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-',*(['-ss',str(off),'-i',mus] if mus else ['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']),'-map','0:v','-map','1:a','-af',f'loudnorm=I=-14:TP=-1.5,aresample=48000,afade=t=in:d=0.05,afade=t=out:st={D-.8}:d=0.8' if mus else 'anull','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','20','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(D),out],stdin=subprocess.PIPE)
e=np.cumsum([0]+[c[0] for c in C]);last=None
for i in range(N):
    t=i/30;k=min(int(np.searchsorted(e,t+1e-6,side='right'))-1,len(C)-1)
    if isinstance(bg,Stars): g=bg.f(t)
    else: g=next(bg,None); g=last if g is None else g; last=g
    L=C[k][1];o=1 if k==0 else min(1,(t-e[k])/.2);ys=np.where(L[...,3].any(1))[0];a,b=ys[0],ys[-1]+1;l=L[a:b];al=l[...,3:]/255*o
    g=g.copy();g[a:b]=(g[a:b]*(1-al)+l[...,2::-1]*al).astype(np.uint8);p.stdin.write(g.tobytes())
p.stdin.close();p.wait()
sel='+'.join(f'eq(n,{int((e[j]+C[j][0]*.6)*30)})' for j in range(len(C)))
subprocess.run(['ffmpeg','-v','error','-y','-i',out,'-vf',f"select='{sel}',scale=270:-1,tile=8x1",'-vsync','0','-frames:v','1',f'fk_{n}.jpg'])
print(out,round(D,1),subprocess.run(['ffmpeg','-v','error','-i',out,'-f','null','-'],capture_output=True,text=True).stderr or 'decode ok')
