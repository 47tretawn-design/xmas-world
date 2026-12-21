import cv2,subprocess,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
IB=[f for f in subprocess.run(['fc-match','-f','%{file}','Inter:style=Bold'],capture_output=True,text=True).stdout.split('\n')][0]
PB='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf';CJ='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
def F(k,s): return ImageFont.truetype({'p':PB,'i':IB}.get(k,CJ),s,index={'sc':2,'kr':1,'tc':3}.get(k,0))
W=(255,255,255,255);G=(255,214,110,255)
def layer(lines,yc,al=175):
    im=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(im);fs=[F(k,s) for _,k,s,_ in lines];hs=[int(s*1.35) for _,_,s,_ in lines]
    w=max(f.getlength(t) for f,(t,*_) in zip(fs,lines));assert w<940,(w,lines)
    y=yc-sum(hs)//2;d.rounded_rectangle([540-w/2-40,y-26,540+w/2+40,y+sum(hs)+26],34,fill=(60,4,8,al))
    for f,(t,k,s,c),h in zip(fs,lines,hs): d.text((540,y+h/2),t,font=f,fill=c,anchor='mm');y+=h
    return np.array(im).astype(np.float32)
def chart():
    im=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(im);d.rounded_rectangle([60,170,1020,1560],40,fill=(60,4,8,215))
    d.text((540,235),'What’s your Chinese',font=F('p',58),fill=W,anchor='mm');d.text((540,308),'zodiac animal?',font=F('p',66),fill=G,anchor='mm')
    A=[('Rat','鼠'),('Ox','牛'),('Tiger','虎'),('Rabbit','兔'),('Dragon','龙'),('Snake','蛇'),('Horse','马'),('Goat','羊'),('Monkey','猴'),('Rooster','鸡'),('Dog','狗'),('Pig','猪')]
    for i,(a,c) in enumerate(A):
        y=405+i*86; g=a=='Goat'
        if g: d.rounded_rectangle([80,y-41,1000,y+41],18,fill=(200,30,30,255))
        d.text((130,y),c,font=F('sc',56),fill=G,anchor='mm');d.text((185,y),a,font=F('p',42),fill=W,anchor='lm')
        ys=[1960+i+12*k for k in range(6) if 1960+i+12*k<=2021]
        d.text((420,y),'  '.join(str(q) if j==0 or q==2000+i%12 else str(q) for j,q in enumerate(ys)),font=F('i',34 if len(ys)>5 else 38),fill=W,anchor='lm')
    d.text((540,1448),'2027 is the Year of the Goat',font=F('p',42),fill=G,anchor='mm')
    d.text((540,1508),'Born in Jan or Feb? You may be the animal above',font=F('i',30),fill=W,anchor='mm')
    return np.array(im).astype(np.float32)
V={
'zodiac':dict(D=14,bg=['bg1351.jpg'],c=[(0,11,chart()),(11,14,layer([('Comment your animal!','p',72,W),('Lunar New Year: 6 February 2027','i',46,W),('greetglobe.com','p',66,G)],860))],off=0),
'chinese':dict(D=15,bg=['bg1349.jpg','bg1350.jpg','bg1347.jpg','bg1351.jpg'],c=[(0,3.4,layer([('How do you say','p',62,W),('Happy New Year','p',88,G),('in Chinese?','p',62,W)],760)),
 (3.4,7.4,layer([('新年快乐','sc',190,G),('Xīn nián kuài lè','i',72,W),('shin nyen kwhy luh','i',50,W),('Happy New Year (Mandarin)','i',42,G)],800)),
 (7.4,11.6,layer([('恭喜發財','tc',190,G),('Gong hei fat choy','i',72,W),('Wishing you prosperity','i',50,W),('(Cantonese)','i',42,G)],800)),
 (11.6,15,layer([('Lunar New Year','p',72,W),('6 February 2027','p',62,G),('Year of the Goat','p',56,W),('greetglobe.com','p',62,G)],800))],off=14),
'three':dict(D=16,bg=['bg1350.jpg','bg1351.jpg','bg1355.jpg','bg1349.jpg','bg1347.jpg'],c=[(0,3.2,layer([('Happy Lunar New Year','p',74,G),('in 3 languages','p',62,W),('Which one do you say?','p',52,W)],760)),
 (3.2,6.6,layer([('Chinese','p',56,W),('新年快乐','sc',180,G),('Xīn nián kuài lè','i',70,W)],800)),
 (6.6,10,layer([('Korean','p',56,W),('새해 복 많이','kr',130,G),('받으세요','kr',130,G),('Saehae bok mani badeuseyo','i',58,W)],800)),
 (10,13.2,layer([('Vietnamese','p',56,W),('Chúc Mừng','i',130,G),('Năm Mới','i',130,G)],800)),
 (13.2,16,layer([('6 February 2027','p',66,W),('Cards with their name','p',58,W),('greetglobe.com','p',68,G)],800))],off=0)}
n=sys.argv[1];v=V[n];D=v['D'];out=f'lny27_{n}.mp4'
B=[cv2.imread(b) for b in v['bg']];N=D*30
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-ss',str(v['off']),'-i','lny.ogg','-map','0:v','-map','1:a','-af',f'loudnorm=I=-14:TP=-1.5,aresample=48000,afade=t=out:st={D-.7}:d=0.7','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','20','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(D),out],stdin=subprocess.PIPE)
for i in range(N):
    t=i/30;k=next(j for j,(a,b,_) in enumerate(v['c']) if a<=t<b);a,b,L=v['c'][k]
    im=B[k%len(B)] if len(B)>1 else B[0];h,w=im.shape[:2]
    u=(t-a)/(b-a) if len(B)>1 else t/D
    s=max(1080/w,1920/h)*(1.02+.12*u);M=np.array([[s,0,540-s*w/2],[0,s,960-s*h/2]])
    g=cv2.warpAffine(im,M,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    o=1 if k==0 else min(1,(t-a)/.2)
    al=L[...,3:]/255*o;g=(g*(1-al)+L[...,2::-1]*al).astype(np.uint8);p.stdin.write(g.tobytes())
p.stdin.close();p.wait();print(out)
