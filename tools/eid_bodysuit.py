"""Baby's First Eid 2027 bodysuit (Printful, via cloth.py). 14 Dec 2026.
Usage: eid_bodysuit.py design  -> work/eid1214/baby-first-eid.png + preview
       eid_bodysuit.py list    -> Etsy listing through cloth.run (mockups, inventory, auto-fulfilment record)"""
import sys, os, math, types
sys.path.insert(0, '/srv/etsylister'); os.chdir('/srv/etsylister')
from PIL import Image, ImageDraw, ImageFont
OUT = 'work/eid1214'; os.makedirs(OUT, exist_ok=True)
PNG = f'{OUT}/baby-first-eid.png'
F = '/srv/etsylister/fonts/'
EMER, GOLD = (10, 92, 70, 255), (196, 146, 38, 255)

def star(d, cx, cy, r, fill):
    d.polygon([(cx + (r if i % 2 == 0 else r * .45) * math.cos(math.pi / 2 + i * math.pi / 5),
                cy - (r if i % 2 == 0 else r * .45) * math.sin(math.pi / 2 + i * math.pi / 5)) for i in range(10)], fill=fill)

def lantern(d, cx, cy, s, col):
    d.line((cx, cy - s * 1.2, cx, cy - s * .85), fill=col, width=int(s * .07))
    d.polygon([(cx - s * .25, cy - s * .85), (cx + s * .25, cy - s * .85), (cx + s * .45, cy - s * .6), (cx - s * .45, cy - s * .6)], fill=col)
    d.rounded_rectangle((cx - s * .42, cy - s * .6, cx + s * .42, cy + s * .5), radius=int(s * .12), outline=col, width=int(s * .08))
    for k in (-.14, .14): d.line((cx + s * k, cy - s * .55, cx + s * k, cy + s * .45), fill=col, width=int(s * .05))
    d.polygon([(cx - s * .45, cy + s * .5), (cx + s * .45, cy + s * .5), (cx + s * .25, cy + s * .72), (cx - s * .25, cy + s * .72)], fill=col)

def design():
    W, H = 3600, 4200
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # crescent + star
    cx, cy, r = W / 2 - 60, 900, 520
    moon = Image.new('L', (W, H), 0); md = ImageDraw.Draw(moon)
    md.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    md.ellipse((cx - r + 200, cy - r - 60, cx + r + 200, cy + r - 60), fill=0)
    im.paste(Image.new('RGBA', (W, H), GOLD), (0, 0), moon)
    star(d, cx + 330, cy - 260, 150, GOLD)
    lantern(d, 620, 1050, 380, EMER); lantern(d, W - 620, 1050, 380, EMER)
    sc = ImageFont.truetype(F + 'GreatVibes-Regular.ttf', 560)
    d.text((W / 2, 2050), "Baby's First", font=sc, fill=EMER, anchor='mm')
    big = ImageFont.truetype(F + 'Poppins-Bold.ttf', 1250)
    d.text((W / 2, 3050), 'EID', font=big, fill=GOLD, anchor='mm')
    yr = ImageFont.truetype(F + 'Poppins-Bold.ttf', 300)
    star(d, W / 2 - 620, 3900, 90, EMER); star(d, W / 2 + 620, 3900, 90, EMER)
    d.text((W / 2, 3900), '2027', font=yr, fill=EMER, anchor='mm')
    im.save(PNG)
    pv = Image.new('RGB', (W, H), 'white'); pv.paste(im, (0, 0), im); pv.thumbnail((600, 700)); pv.save(f'{OUT}/preview.jpg', quality=70)
    print('design', PNG)

def listing():
    import cloth
    k = 'baby-first-eid'
    desc = cloth.BD.replace('A lovely baby shower or new baby gift.',
                            "A keepsake outfit for baby's first Eid al-Fitr in 2027 (expected around 10 March, depending on the moon sighting), lovely for Eid photos and family visits. Design: crescent moon, star and lanterns.")
    cloth.P = {k: (cloth.BABY, "Baby's First Eid 2027 Bodysuit, First Eid Outfit, Eid Mubarak Baby Gift, Eid al-Fitr Baby Clothes, Muslim Baby Gift, Eid Photo Outfit",
                   ['babys first eid', 'first eid outfit', 'eid baby gift', 'eid mubarak baby', 'eid al fitr', 'muslim baby gift', 'eid outfit', 'baby bodysuit',
                    'eid 2027', 'ramadan baby', 'new baby gift', 'eid gift', 'islamic baby gift'], desc)}
    real_get = cloth.requests.get
    def get(url, *a, **kw):
        if url == cloth.GH + k + '.png':
            return types.SimpleNamespace(content=open(PNG, 'rb').read(), status_code=200)
        return real_get(url, *a, **kw)
    cloth.requests.get = get
    cloth.run(k)

if __name__ == '__main__':
    {'design': design, 'list': listing}[sys.argv[1]]()
