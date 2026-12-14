"""Ramadan & Eid printable decorations pack (instant download) for Etsy XmasWorldUK.
Usage: ramadan_pack.py build   -> PDF + listing images in work/ramadan1214/
       ramadan_pack.py list    -> create + publish the Etsy listing (digital)"""
import os, sys, math, json
sys.path.insert(0, '/srv/etsylister'); os.chdir('/srv/etsylister')
from PIL import Image, ImageDraw, ImageFont
OUT = 'work/ramadan1214'; os.makedirs(OUT, exist_ok=True)
FD = '/srv/etsylister/fonts/'
def font(name, size):
    for n in (name, 'Poppins-Bold.ttf', 'DejaVuSans-Bold.ttf'):
        for p in (FD + n, '/usr/share/fonts/truetype/dejavu/' + n):
            if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()
W, H = 1240, 1754  # A4 at 150 dpi
NAVY, EMER, GOLD, CREAM, PLUM = (20, 33, 74), (12, 90, 72), (212, 175, 55), (250, 246, 236), (88, 36, 92)
BOLD = lambda s: font('Poppins-Bold.ttf', s)
REG = lambda s: font('Poppins-Regular.ttf', s)

def star(d, cx, cy, r, fill, pts=5):
    p = []
    for i in range(pts * 2):
        a = math.pi / 2 + i * math.pi / pts; rr = r if i % 2 == 0 else r * 0.45
        p.append((cx + rr * math.cos(a), cy - rr * math.sin(a)))
    d.polygon(p, fill=fill)

def crescent(img, cx, cy, r, col, bg):
    d = ImageDraw.Draw(img)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    o = r * 0.38
    d.ellipse((cx - r + o, cy - r - o * 0.25, cx + r + o, cy + r - o * 0.25), fill=bg)

def lantern(d, cx, cy, s, col, glow):
    d.line((cx, cy - s * 1.15, cx, cy - s * 0.85), fill=col, width=max(3, int(s * 0.06)))
    d.polygon([(cx - s * 0.25, cy - s * 0.85), (cx + s * 0.25, cy - s * 0.85), (cx + s * 0.45, cy - s * 0.6), (cx - s * 0.45, cy - s * 0.6)], fill=col)
    d.rounded_rectangle((cx - s * 0.42, cy - s * 0.6, cx + s * 0.42, cy + s * 0.5), radius=int(s * 0.12), fill=col)
    d.rounded_rectangle((cx - s * 0.3, cy - s * 0.48, cx + s * 0.3, cy + s * 0.38), radius=int(s * 0.08), fill=glow)
    for k in (-0.1, 0.1):
        d.line((cx + s * k, cy - s * 0.48, cx + s * k, cy + s * 0.38), fill=col, width=max(2, int(s * 0.03)))
    d.polygon([(cx - s * 0.45, cy + s * 0.5), (cx + s * 0.45, cy + s * 0.5), (cx + s * 0.25, cy + s * 0.72), (cx - s * 0.25, cy + s * 0.72)], fill=col)

def pennant(item, bg):
    """one triangular pennant, 560x760 px (about 9.5 x 12.9 cm)"""
    pw, ph = 560, 760
    im = Image.new('RGB', (pw, ph), 'white'); d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (pw, 0), (pw / 2, ph)], fill=bg)
    d.polygon([(18, 14), (pw - 18, 14), (pw / 2, ph - 34)], outline=GOLD, width=5)
    for x in (70, pw - 70): d.ellipse((x - 12, 34, x + 12, 58), outline=(200, 200, 200), width=3)  # punch holes
    cx, cy = pw / 2, 250
    if item == 'moon':
        crescent(im, cx - 10, cy, 120, GOLD, bg); star(d, cx + 85, cy - 55, 34, GOLD)
    elif item == 'lantern':
        lantern(d, cx, cy + 10, 170, GOLD, (255, 236, 170))
    elif item == 'star':
        star(d, cx, cy, 130, GOLD, 8)
    else:
        f = BOLD(260); d.text((cx, cy + 10), item, font=f, fill=GOLD, anchor='mm')
    for i, (sx, sy) in enumerate([(pw * 0.3, 470), (pw * 0.7, 470), (pw * 0.5, 560)]):
        star(d, sx, sy, 16, (255, 255, 255) if i != 2 else GOLD)
    return im

def pennant_pages(items, title):
    pages = []
    for i in range(0, len(items), 4):
        pg = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(pg)
        d.text((W / 2, 50), f'{title}  ·  cut along the dashed lines, punch the holes, thread on ribbon', font=REG(22), fill=(120, 120, 120), anchor='mm')
        for j, it in enumerate(items[i:i + 4]):
            bg = [NAVY, EMER, PLUM, NAVY][(i + j) % 4]
            p = pennant(it, bg); x = 40 + (j % 2) * 600; y = 100 + (j // 2) * 820
            pg.paste(p, (x, y))
            for k in range(0, 560, 24): d.line((x + k, y - 6, x + k + 12, y - 6), fill=(170, 170, 170), width=2)
        d.text((W / 2, H - 40), 'xmas-world.com · for personal use', font=REG(20), fill=(150, 150, 150), anchor='mm')
        pages.append(pg)
    return pages

def countdown():
    pg = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(pg)
    d.rectangle((0, 0, W, 300), fill=NAVY)
    crescent(pg, 150, 150, 80, GOLD, NAVY); star(d, 210, 105, 22, GOLD)
    lantern(d, W - 150, 160, 110, GOLD, (255, 236, 170))
    d.text((W / 2, 120), 'My Ramadan Countdown', font=BOLD(52), fill=GOLD, anchor='mm')
    d.text((W / 2, 205), 'Colour in one moon each day until Eid!', font=REG(34), fill='white', anchor='mm')
    d.text((W / 2, 360), 'Name: ______________________________', font=REG(36), fill=NAVY, anchor='mm')
    cols, r0 = 5, 470
    for n in range(30):
        cx = 170 + (n % cols) * 225; cy = r0 + (n // cols) * 200
        d.ellipse((cx - 78, cy - 78, cx + 78, cy + 78), outline=NAVY, width=5)
        d.text((cx, cy), str(n + 1), font=BOLD(54), fill=NAVY, anchor='mm')
    star(d, W / 2 - 230, H - 85, 26, GOLD)
    d.text((W / 2 + 10, H - 85), 'Eid Mubarak!', font=BOLD(52), fill=EMER, anchor='mm')
    star(d, W / 2 + 250, H - 85, 26, GOLD)
    return pg

DEEDS = ['Help tidy up at home', 'Share a snack', 'Say something kind', 'Make a neighbour a card', 'Help lay the table for iftar',
         'Give a toy to charity', 'Call a grandparent', 'Smile at everyone today', 'Read a story to someone', 'Water the plants',
         'Say thank you 5 times', 'Help with the washing up', 'Draw for a friend', 'Learn something new', 'Make your bed',
         'Help cook suhoor or iftar', 'Fill the charity box', 'Forgive someone', 'Be patient all day', 'Help a younger child',
         'Say 3 things you love', 'Cheer up someone alone', 'Pick up litter', 'Share your favourite food',
         'Do a chore unasked', 'Make a dua for others', 'Help carry the shopping', 'Make someone laugh', 'Decorate for Eid', 'Give an Eid card']

def deeds():
    pg = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(pg)
    d.rectangle((0, 0, W, 230), fill=EMER)
    d.text((W / 2, 95), '30 Days of Good Deeds', font=BOLD(62), fill=GOLD, anchor='mm')
    d.text((W / 2, 175), 'Do one each day of Ramadan and colour in the star', font=REG(32), fill='white', anchor='mm')
    y = 270
    for i, t in enumerate(DEEDS):
        col = i % 2; row = i // 2
        x = 60 + col * 590; yy = y + row * 96
        d.rounded_rectangle((x, yy, x + 560, yy + 82), radius=18, outline=EMER, width=3)
        d.text((x + 40, yy + 41), str(i + 1), font=BOLD(30), fill=EMER, anchor='mm')
        d.text((x + 80, yy + 41), t, font=REG(24), fill=(40, 40, 40), anchor='lm')
        ImageDraw.Draw(pg).polygon([(x + 515 + 26 * math.cos(math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else .45), yy + 41 - 26 * math.sin(math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else .45)) for k in range(10)], outline=GOLD, width=3)
    d.text((W / 2, H - 40), 'xmas-world.com · for personal use', font=REG(20), fill=(150, 150, 150), anchor='mm')
    return pg

def build():
    pages = pennant_pages(['moon', 'R', 'A', 'M', 'A', 'D', 'A', 'N', 'lantern', 'K', 'A', 'R', 'E', 'E', 'M', 'star'], 'RAMADAN KAREEM banner')
    pages += pennant_pages(['moon', 'E', 'I', 'D', 'lantern', 'M', 'U', 'B', 'A', 'R', 'A', 'K'], 'EID MUBARAK banner')
    pages += [countdown(), deeds()]
    pdf = f'{OUT}/Ramadan-Eid-Printable-Decorations-Pack.pdf'
    pages[0].save(pdf, save_all=True, append_images=pages[1:], resolution=150)
    # listing image 1: bunting preview
    L = Image.new('RGB', (2000, 1600), (16, 24, 52)); d = ImageDraw.Draw(L)
    seq = ['moon', 'R', 'A', 'M', 'A', 'D', 'A', 'N', 'lantern']
    d.line((0, 330, 2000, 300), fill=GOLD, width=6)
    for i, it in enumerate(seq):
        p = pennant(it, [NAVY, EMER, PLUM][i % 3]).resize((210, 285))
        m = Image.new('L', (560, 760), 0); ImageDraw.Draw(m).polygon([(0, 0), (560, 0), (280, 760)], fill=255)
        L.paste(p, (40 + i * 215, 320), m.resize((210, 285)))
    seq2 = ['K', 'A', 'R', 'E', 'E', 'M', 'star']
    d.line((0, 700, 2000, 680), fill=GOLD, width=6)
    for i, it in enumerate(seq2):
        p = pennant(it, [EMER, PLUM, NAVY][i % 3]).resize((210, 285))
        m = Image.new('L', (560, 760), 0); ImageDraw.Draw(m).polygon([(0, 0), (560, 0), (280, 760)], fill=255)
        L.paste(p, (250 + i * 215, 690), m.resize((210, 285)))
    d.text((1000, 120), 'Ramadan & Eid Printable Decorations', font=BOLD(78), fill=GOLD, anchor='mm')
    d.text((1000, 210), 'INSTANT DOWNLOAD · print at home', font=BOLD(50), fill='white', anchor='mm')
    d.rounded_rectangle((260, 1080, 1740, 1500), radius=40, fill=(250, 246, 236))
    lines = ['Ramadan Kareem banner (16 pennants)', 'Eid Mubarak banner (12 pennants)', 'Kids\' 30-day Ramadan countdown', '30 Days of Good Deeds tracker']
    for i, t in enumerate(lines):
        star(d, 360, 1160 + i * 95, 24, GOLD); d.text((410, 1160 + i * 95), t, font=BOLD(50), fill=NAVY, anchor='lm')
    L.save(f'{OUT}/img1.jpg', quality=88)
    # image 2/3: the two kids pages
    for k, pg in ((2, pages[-2]), (3, pages[-1])):
        im = Image.new('RGB', (1600, 1600), (240, 236, 228)); t = pg.resize((1000, 1414)); im.paste(t, (300, 93)); im.save(f'{OUT}/img{k}.jpg', quality=88)
    # image 4: page grid
    g = Image.new('RGB', (2000, 1600), (240, 236, 228))
    for i, pg in enumerate(pages[:9]):
        t = pg.resize((360, 509)); g.paste(t, (130 + (i % 5) * 360 + (i % 5) * 10, 200 + (i // 5) * 560))
    ImageDraw.Draw(g).text((1000, 100), f'{len(pages)} printable A4 pages · PDF', font=BOLD(70), fill=NAVY, anchor='mm')
    g.save(f'{OUT}/img4.jpg', quality=88)
    print('built', pdf, len(pages), 'pages', os.path.getsize(pdf))

TITLE = 'Ramadan Decorations Printable, Ramadan Kareem Banner, Eid Mubarak Banner, Kids Ramadan Countdown Calendar, Good Deeds Chart, Instant Download'
DESC = ("INSTANT DOWNLOAD - a printable Ramadan and Eid decorations pack for your home or classroom. Print at home on A4 and you're ready for Ramadan 2027 (expected to begin around 8 February, depending on the moon sighting).\n\n"
        "WHAT'S INCLUDED (one PDF, 9 A4 pages)\n"
        "- RAMADAN KAREEM banner: 16 pennants with crescent moon, lantern and star\n"
        "- EID MUBARAK banner: 12 pennants\n"
        "- Kids' 30-day Ramadan countdown: colour in one moon each day until Eid\n"
        "- 30 Days of Good Deeds chart: one kind act a day for children (helping at home, sharing, charity box, calling grandparents and more)\n\n"
        "HOW TO USE\n1. Download the PDF from your Etsy Purchases page straight after buying.\n2. Print on A4 paper or card (choose \"Fit to page\"). Card stock works best for the banners.\n"
        "3. Cut along the dashed lines, punch the two marked holes and thread the pennants onto ribbon or string.\n\n"
        "Designs use crescent moons, lanterns, stars and lettering only.\n\n"
        "This is a DIGITAL product - nothing will be posted. Print as many as you like for your own family, home or classroom (personal use only, no resale).\n\n"
        "Also in our shop: personalised Ramadan and Eid cards in English, Arabic and Urdu, Eid gift labels and Eid Mubarak mugs with a name.\n\n"
        "From xmas-world.com - cards and gifts for every festival.")
TAGS = ['ramadan decor', 'ramadan printable', 'eid mubarak banner', 'ramadan kareem', 'ramadan countdown', 'kids ramadan', 'eid decorations', 'ramadan calendar', 'good deeds chart', 'ramadan banner', 'eid printable', 'muslim kids', 'ramadan 2027']

def taxonomy():
    import app
    d = app.load(); r = app.call(d, 'GET', '/seller-taxonomy/nodes').json()['results']
    best = []
    def walk(ns, path):
        for n in ns:
            p = path + [n['name']]
            if any(k in n['name'].lower() for k in ('banner', 'garland', 'bunting')): best.append((n['id'], ' > '.join(p)))
            walk(n.get('children', []), p)
    walk(r, []); return best

def listing():
    import app
    d = app.load(); shop = d['shop_id']; done = d.setdefault('instant_done', {})
    if 'ramadan_pack' in done: print('exists', done['ramadan_pack']); return
    tx = taxonomy(); print('taxonomy candidates', tx[:6])
    tid = next((i for i, p in tx if 'Party' in p and 'Banner' in p), tx[0][0] if tx else 1273)
    secs = app.call(d, 'GET', f'/shops/{shop}/sections').json()['results']
    sec = next((s['shop_section_id'] for s in secs if 'festival' in s['title'].lower()), None)
    form = {'quantity': 999, 'title': TITLE, 'description': DESC, 'price': 2.99, 'who_made': 'i_did', 'when_made': 'made_to_order', 'taxonomy_id': tid,
            'is_supply': 'false', 'type': 'download', 'tags': ','.join(TAGS), 'should_auto_renew': 'false'}
    form['when_made'] = '2020_2026'
    if sec: form['shop_section_id'] = sec
    if d.get('rp'): form['return_policy_id'] = d['rp']
    r = app.call(d, 'POST', f'/shops/{shop}/listings', data=form)
    if r.status_code >= 300: print('ERR create', r.status_code, r.text[:400]); return
    lid = r.json()['listing_id']; done['ramadan_pack'] = lid; app.save(d); print('created', lid, 'taxonomy', tid, 'section', sec)
    for k in (1, 2, 3, 4):
        f = f'{OUT}/img{k}.jpg'
        with open(f, 'rb') as fh: r = app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (os.path.basename(f), fh, 'image/jpeg')}, data={'rank': k})
        print('img', k, r.status_code, r.text[:150] if r.status_code >= 300 else '')
    pdf = f'{OUT}/Ramadan-Eid-Printable-Decorations-Pack.pdf'
    with open(pdf, 'rb') as fh: r = app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/files', files={'file': (os.path.basename(pdf), fh, 'application/pdf')}, data={'name': os.path.basename(pdf)})
    print('file', r.status_code, r.text[:150] if r.status_code >= 300 else '')
    r = app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active'})
    print('publish', lid, r.status_code, r.text[:200] if r.status_code >= 300 else '')

if __name__ == '__main__':
    {'build': build, 'list': listing}[sys.argv[1]]()
