"""Printful 11oz mug wrap designs, 2700x1050 (9x3.5in @300dpi). Usage: mugs.py OUTDIR SCRIPT_FONT SERIF_FONT"""
import sys, math, random
sys.path.insert(0, '/home/claude/site/tools')
from PIL import Image, ImageDraw, ImageFont
from festival_art import heart, eid_lantern
OUT, SCRIPT, SERIF = sys.argv[1], sys.argv[2], sys.argv[3]
W, H = 2700, 1050
RED=(200,16,46); PINK=(255,138,160); GOLD=(214,168,62); NAVY=(16,33,64); WHITE=(255,255,255)

def fit(d, txt, path, maxw, start):
    s = start
    while s > 20:
        f = ImageFont.truetype(path, s); bb = d.textbbox((0,0), txt, font=f)
        if bb[2]-bb[0] <= maxw: return f, bb
        s -= 4
    return f, bb

def ctext(d, cx, cy, txt, path, maxw, size, fill):
    f, bb = fit(d, txt, path, maxw, size)
    d.text((cx-(bb[2]-bb[0])/2-bb[0], cy-(bb[3]-bb[1])/2-bb[1]), txt, font=f, fill=fill)

# Two print panels: Printful 11oz mug shows left & right halves either side of handle; put design on each half centre.
PANELS = (W*0.25, W*0.75)

def valentine(n1, n2, fname):
    im = Image.new('RGB', (W, H), WHITE); d = ImageDraw.Draw(im)
    random.seed(3)
    for _ in range(120):
        x, y = random.randrange(W), random.randrange(H)
        if any(abs(x-c)<600 and 120<y<H-120 for c in PANELS): continue
        heart(d, x, y, random.randint(18, 40), random.choice([PINK, (255,200,210)]))
    for cx in PANELS:
        heart(d, cx, 300, 120, RED)
        if n1:
            ctext(d, cx, 560, f"{n1} & {n2}", SCRIPT, 1050, 210, RED)
        else:
            ctext(d, cx, 560, "Be My Valentine", SCRIPT, 1050, 210, RED)
        ctext(d, cx, 790, "HAPPY VALENTINE'S DAY 2027" if n1 else "XOXO  ·  14 FEBRUARY", SERIF, 900, 64, NAVY)
    im.save(f"{OUT}/{fname}", dpi=(300,300))

def eid(name, fname):
    im = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(im)
    random.seed(5)
    for _ in range(160):
        x, y, r = random.randrange(W), random.randrange(H), random.uniform(2,6)
        d.ellipse([x-r,y-r,x+r,y+r], fill=(255,236,170))
    lan = eid_lantern(1.7)
    for cx in PANELS:
        # crescent
        r = 120; mx, my = cx+400, 250
        d.ellipse([mx-r,my-r,mx+r,my+r], fill=GOLD); d.ellipse([mx-r+55,my-r-25,mx+r+55,my+r-25], fill=NAVY)
        x = int(cx-520); d.line([x,0,x,90], fill=GOLD, width=4)
        im.paste(lan, (x-lan.width//2, 90), lan); d = ImageDraw.Draw(im)
        ctext(d, cx+60, 470, "Eid Mubarak", SCRIPT, 900, 230, GOLD)
        ctext(d, cx+60, 720, name if name else "to you & your family", SERIF, 860, 150 if name else 80, WHITE)
    im.save(f"{OUT}/{fname}", dpi=(300,300))

valentine("Ravi", "Priya", "val_couple_mug_sample.png")
valentine(None, None, "val_bemyvalentine_mug.png")
eid("Aisha", "eid_name_mug_sample.png")
eid(None, "eid_mubarak_mug.png")
print("ok")
