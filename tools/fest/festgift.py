"""Festival gift print files for Printful: 11oz mug (2700x1050, two 1350 panels) and round ceramic ornament (954x954).
make(name, tag='_order', theme='mum_en', kind='mug'|'orn'). Mother's Day in 7 languages, Valentine's couple, Lunar New Year, Eid. 9 Dec 2026."""
import os, re, math
from PIL import Image, ImageDraw, ImageFont
F = '/srv/etsylister/fonts/'
WHITE = (255, 255, 255)
PINK = dict(bg=(255, 236, 242), deep=(190, 40, 90), gold=(214, 160, 70), namecol=(190, 40, 90))
TH = {
    'mum_en': dict(PINK, native="World's Best Mum", nfont='GreatVibes-Regular.ttf', title="HAPPY MOTHER'S DAY", default='Love, Ravi & Priya', motif='heart'),
    'mum_hi': dict(PINK, native='दुनिया की सबसे अच्छी माँ', nfont='NotoSansDevanagari-Bold.ttf', title="WORLD'S BEST MAA", default='Love, Arjun', motif='heart'),
    'mum_es': dict(PINK, native='La Mejor Mamá del Mundo', nfont='GreatVibes-Regular.ttf', title='FELIZ DÍA DE LAS MADRES', default='Te quiero, Sofía', motif='heart'),
    'mum_ar': dict(PINK, native='أفضل أم في العالم', nfont='amiri-arabic-700.ttf', title="WORLD'S BEST MAMA", default='Love, Omar', motif='heart'),
    'mum_ur': dict(PINK, native='دنیا کی بہترین ماں', nfont='amiri-arabic-700.ttf', title="WORLD'S BEST AMMI", default='Love, Ayesha', motif='heart'),
    'mum_yo': dict(PINK, native='Ìyá mi, mo nífẹ̀ẹ́ rẹ', nfont='DejaVuSerif-Bold.ttf', title="WORLD'S BEST MAMA", default='Love, Tunde', motif='heart'),
    'mum_gu': dict(PINK, native='દુનિયાની શ્રેષ્ઠ મા', nfont='gujarati-700.ttf', title="WORLD'S BEST BA", default='Love, Kiran', motif='heart'),
    'val': dict(bg=(160, 15, 45), deep=(255, 215, 225), gold=(255, 200, 90), namecol=WHITE, native='Be Mine', nfont='GreatVibes-Regular.ttf',
                title="HAPPY VALENTINE'S DAY", default='Raj & Priya', motif='heart'),
    'lny': dict(bg=(180, 20, 30), deep=(255, 210, 80), gold=(255, 230, 140), namecol=WHITE, native='新年快乐 · 恭喜发财', nfont='NotoSansCJKsc-Bold.otf',
                title='HAPPY LUNAR NEW YEAR 2027', default='The Chen Family', motif='lantern'),
    'eid': dict(bg=(10, 70, 60), deep=(240, 210, 130), gold=(255, 236, 170), namecol=WHITE, native='عيد مبارك', nfont='amiri-arabic-700.ttf',
                title='EID MUBARAK 2027', default='Aisha', motif='moon'),
}

def fit(d, txt, font, size, maxw, minsize=30):
    while size > minsize:
        f = ImageFont.truetype(F + font, size)
        if d.textlength(txt, font=f) <= maxw: return f
        size -= 4
    return ImageFont.truetype(F + font, size)

def heart(d, cx, cy, s, col):
    d.ellipse((cx - s, cy - s * 0.75, cx + s * 0.06, cy + s * 0.3), fill=col)
    d.ellipse((cx - s * 0.06, cy - s * 0.75, cx + s, cy + s * 0.3), fill=col)
    d.polygon([(cx - s * 0.97, cy - s * 0.1), (cx + s * 0.97, cy - s * 0.1), (cx, cy + s * 1.15)], fill=col)

def lantern(d, cx, cy, s, t):
    d.line((cx, cy - s * 1.3, cx, cy - s * 0.9), fill=t['gold'], width=6)
    d.rectangle((cx - s * 0.35, cy - s * 0.95, cx + s * 0.35, cy - s * 0.8), fill=t['gold'])
    d.ellipse((cx - s * 0.8, cy - s * 0.85, cx + s * 0.8, cy + s * 0.55), fill=(230, 40, 40), outline=t['gold'], width=8)
    d.ellipse((cx - s * 0.4, cy - s * 0.85, cx + s * 0.4, cy + s * 0.55), outline=t['gold'], width=4)
    d.line((cx, cy - s * 0.85, cx, cy + s * 0.55), fill=t['gold'], width=4)
    d.rectangle((cx - s * 0.35, cy + s * 0.5, cx + s * 0.35, cy + s * 0.65), fill=t['gold'])
    for i in range(5):
        x = cx - s * 0.24 + i * s * 0.12
        d.line((x, cy + s * 0.65, x, cy + s * 1.05), fill=t['gold'], width=4)

def moon(d, cx, cy, s, t):
    d.ellipse((cx - s, cy - s, cx + s, cy + s), fill=t['deep'])
    d.ellipse((cx - s * 0.55, cy - s * 1.1, cx + s * 1.25, cy + s * 0.75), fill=t['bg'])
    for sx, sy in ((cx + s * 1.1, cy - s * 0.6), (cx + s * 1.5, cy + s * 0.2), (cx - s * 1.5, cy - s * 0.4)):
        d.ellipse((sx - 9, sy - 9, sx + 9, sy + 9), fill=t['gold'])

def motif(d, t, cx, cy, s):
    m = t['motif']
    if m == 'heart':
        heart(d, cx - s * 0.55, cy, s * 0.55, t['deep']); heart(d, cx + s * 0.55, cy + s * 0.15, s * 0.45, t['gold'])
    elif m == 'lantern':
        lantern(d, cx - s * 0.9, cy, s * 0.75, t); lantern(d, cx + s * 0.9, cy + s * 0.2, s * 0.6, t)
    else:
        moon(d, cx, cy, s * 0.7, t)

def mug_panel(name, t):
    W, H = 1350, 1050
    im = Image.new('RGB', (W, H), t['bg']); d = ImageDraw.Draw(im)
    d.rounded_rectangle((40, 40, W - 40, H - 40), radius=40, outline=t['gold'], width=10)
    motif(d, t, W / 2, 250, 170)
    d.text((W / 2, 520), t['native'], font=fit(d, t['native'], t['nfont'], 120, 1180), fill=t['deep'] if t['bg'][0] < 200 else t['namecol'], anchor='mm')
    d.text((W / 2, 680), t['title'], font=fit(d, t['title'], 'Poppins-Bold.ttf', 96, 1180), fill=t['gold'] if t['bg'][0] < 200 else t['deep'], anchor='mm')
    d.text((W / 2, 860), name, font=fit(d, name, 'pacifico-latin-400-normal.ttf', 130, 1150), fill=t['namecol'], anchor='mm')
    return im

def orn(name, t):
    W = 954; im = Image.new('RGB', (W, W), t['bg']); d = ImageDraw.Draw(im)
    d.ellipse((60, 60, W - 60, W - 60), outline=t['gold'], width=10)
    motif(d, t, W / 2, 240, 120)
    d.text((W / 2, 450), t['native'], font=fit(d, t['native'], t['nfont'], 100, 660), fill=t['deep'] if t['bg'][0] < 200 else t['namecol'], anchor='mm')
    d.text((W / 2, 600), name, font=fit(d, name, 'pacifico-latin-400-normal.ttf', 110, 640), fill=t['namecol'], anchor='mm')
    yr = '2027'
    d.text((W / 2, 740), yr, font=ImageFont.truetype(F + 'Poppins-Bold.ttf', 76), fill=t['gold'] if t['bg'][0] < 200 else t['deep'], anchor='mm')
    return im

def make(name, tag='_order', theme='mum_en', kind='mug'):
    t = TH[theme]
    name = ' '.join((name or '').split())[:30] or t['default']
    if kind == 'orn':
        im = orn(name, t)
    else:
        im = Image.new('RGB', (2700, 1050), t['bg']); p = mug_panel(name, t); im.paste(p, (0, 0)); im.paste(p, (1350, 0))
    safe = re.sub(r'[^A-Za-z0-9]+', '_', name)[:30]
    os.makedirs('/srv/etsylister/orders', exist_ok=True)
    out = f'/srv/etsylister/orders/{theme}{kind}_{safe}{tag}.png'; im.save(out); return out

if __name__ == '__main__':
    import sys
    for th in TH:
        print(make('', '_sample', th, 'mug'))
    for th in ('val', 'lny', 'eid'):
        print(make('', '_sample', th, 'orn'))
