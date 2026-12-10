"""Products from Urvesh's own London photos (10 Dec 2026): ceramic ornaments, mugs, A3 poster
via Printful + a printable 2027 calendar (digital). Runs on srv_9c211adb in /srv/etsylister.
Usage: photo_products.py design   -> download photos, make print files + mockups, QA sheet
       photo_products.py list     -> create the Etsy listings (after QA)"""
import sys, os, io, json, time, calendar, datetime, requests, boto3
sys.path.insert(0, '/srv/etsylister'); import app
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageEnhance

BASE = '/srv/etsylister/photo'; SRC = BASE + '/src'; OUT = BASE + '/out'
os.makedirs(SRC, exist_ok=True); os.makedirs(OUT, exist_ok=True)
c = json.load(open('/srv/etsylister/s3.json'))
s3 = boto3.client('s3', endpoint_url=c['endpoint'], aws_access_key_id=c['key'], aws_secret_access_key=c['secret'], region_name='auto',
                  config=boto3.session.Config(s3={'addressing_style': 'path'}))
K = open('/srv/etsylister/printful_token.txt').read().strip(); H = {'Authorization': 'Bearer ' + K, 'X-PF-Store-Id': '19138880'}
SHIP = 321455078615; READY = 1539295702719

def font(size, bold=False):
    for p in (['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'] if bold else ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']) + \
             ['/opt/santa/Poppins-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def photo(n):
    im = Image.open(f'{SRC}/IMG_{n}.jpeg'); im.draft('RGB', (3000, 3000))
    im = ImageOps.exif_transpose(im).convert('RGB'); im.thumbnail((5000, 5000)); return im

def crop(im, ratio, cx=0.5, cy=0.5, zoom=1.0):
    """crop to width/height ratio around centre (cx,cy as fractions), zoom>1 crops tighter"""
    w, h = im.size
    if w / h > ratio: ch = h / zoom; cw = ch * ratio
    else: cw = w / zoom; ch = cw / ratio
    cw, ch = min(cw, w), min(ch, h)
    x = min(max(cx * w - cw / 2, 0), w - cw); y = min(max(cy * h - ch / 2, 0), h - ch)
    return im.crop((int(x), int(y), int(x + cw), int(y + ch)))

def pop(im):
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.08)).enhance(1.04)

ORN = dict(prod=881, var=22782, place='front', pos={'area_width': 954, 'area_height': 954, 'width': 954, 'height': 954, 'top': 0, 'left': 0}, tax=['Ornaments', 'Christmas Ornaments'])
MUG = dict(prod=19, var=1320, place='default', pos={'area_width': 2700, 'area_height': 1050, 'width': 2700, 'height': 1050, 'top': 0, 'left': 0}, tax=['Mugs'])
POSTER = dict(prod=1, var=48504, place='default', tax=['Posters', 'Prints', 'Art & Collectibles'])

def two_panel(img_sq, bg=(12, 14, 28), label=None):
    """mug wrap 2700x1050: the square photo on both sides of the mug, optional small caption under each"""
    cv = Image.new('RGB', (2700, 1050), bg)
    sq = img_sq.resize((1000, 1000), Image.LANCZOS)
    for cx in (675, 2025):
        cv.paste(sq, (cx - 500, 25))
    return cv

PRODUCTS = []  # filled in design()

def designs():
    P = []
    tree = pop(photo(1196))
    # ornament: round, keep the lit tree top-centred
    o = crop(tree, 1.0, 0.5, 0.42, 1.25).resize((1800, 1800), Image.LANCZOS); o.save(f'{OUT}/cg_tree_orn.png')
    P.append(('cg_tree_orn', ORN, 13.99, o))
    m = two_panel(crop(tree, 1.0, 0.5, 0.42, 1.0)); m.save(f'{OUT}/cg_tree_mug.png')
    P.append(('cg_tree_mug', MUG, 12.99, m))
    lan = pop(photo(1350))
    o = crop(lan, 1.0, 0.5, 0.14, 1.6).resize((1800, 1800), Image.LANCZOS); o.save(f'{OUT}/ct_lantern_orn.png')
    P.append(('ct_lantern_orn', ORN, 13.99, o))
    m = crop(lan, 2700 / 1050, 0.5, 0.10, 1.0).resize((2700, 1050), Image.LANCZOS); m.save(f'{OUT}/ct_lantern_mug.png')
    P.append(('ct_lantern_mug', MUG, 12.99, m))
    snow = pop(photo(1265))
    m = two_panel(crop(snow, 1.0, 0.5, 0.5, 1.15), bg=(8, 10, 24)); m.save(f'{OUT}/snowman_mug.png')
    P.append(('snowman_mug', MUG, 12.99, m))
    # A3 poster, portrait 3508x4961 (300dpi) from the tree
    pf = requests.get('https://api.printful.com/mockup-generator/printfiles/1', headers=H, timeout=60).json()['result']
    pfid = next(v['placements']['default'] for v in pf['variant_printfiles'] if v['variant_id'] == POSTER['var'])
    pw, ph = next((p['width'], p['height']) for p in pf['printfiles'] if p['printfile_id'] == pfid)
    pw, ph = min(pw, ph), max(pw, ph)  # portrait; printfile can_rotate
    POSTER['pos'] = {'area_width': pw, 'area_height': ph, 'width': pw, 'height': ph, 'top': 0, 'left': 0}
    p = crop(tree, pw / ph, 0.5, 0.5, 1.0).resize((pw, ph), Image.LANCZOS); p.save(f'{OUT}/cg_tree_poster.jpg', quality=93)
    P.append(('cg_tree_poster', POSTER, 19.99, p))
    return P

def upload(key, path, ctype):
    s3.upload_file(path, c['bucket'], key, ExtraArgs={'ContentType': ctype}); return c['cdn'] + '/' + key

def mockups(k, url):
    for _ in range(6):
        r = requests.post(f"https://api.printful.com/mockup-generator/create-task/{k['prod']}", headers=H,
                          json={'variant_ids': [k['var']], 'format': 'jpg', 'files': [{'placement': k['place'], 'image_url': url, 'position': k['pos']}]}).json()
        if isinstance(r.get('result'), dict): break
        print('wait', str(r)[:120], flush=True); time.sleep(62)
    tk = r['result']['task_key']
    for _ in range(40):
        time.sleep(6); rr = requests.get('https://api.printful.com/mockup-generator/task', params={'task_key': tk}, headers=H).json()['result']
        if rr['status'] == 'completed':
            return [m['mockup_url'] for m in rr['mockups']] + [x['url'] for m in rr['mockups'] for x in m.get('extra', [])]
        if rr['status'] == 'failed': raise RuntimeError(str(rr)[:300])
    raise RuntimeError('mockup timeout')

# ---------------- calendar ----------------
BH = {(1, 1): "New Year's Day", (3, 26): 'Good Friday', (3, 29): 'Easter Monday', (5, 3): 'Early May bank holiday',
      (5, 31): 'Spring bank holiday', (8, 30): 'Summer bank holiday', (12, 27): 'Christmas (substitute day)', (12, 28): 'Boxing Day (substitute day)'}
CAL = {0: (1196, 'London at Christmas'), 1: (1305, 'Regent Street lights'), 2: (1350, 'Chinatown lanterns'), 3: (1172, 'Covent Garden flower cart'),
       4: (1186, 'Covent Garden Market'), 5: (1187, 'Covent Garden Market'), 6: (1203, 'Christmas trees, Covent Garden'), 7: (1176, 'The blue tree, Covent Garden'),
       8: (1199, 'Covent Garden lights'), 9: (1351, 'Chinatown, Soho'), 10: (1349, 'Gerrard Street, Chinatown'), 11: (1195, 'The Covent Garden tree'), 12: (1188, 'Christmas in Covent Garden')}

def calendar_pdf(path):
    W, Hh = 3508, 2480  # A4 landscape 300dpi
    PLUM = (91, 18, 54); RED = (194, 24, 91); INK = (36, 18, 26); GREY = (130, 115, 122)
    pages = []
    im = pop(photo(CAL[0][0])); cv = Image.new('RGB', (W, Hh), (14, 10, 20))
    ph = crop(im, W / Hh, 0.5, 0.45, 1.0).resize((W, Hh), Image.LANCZOS); cv.paste(ph, (0, 0))
    d = ImageDraw.Draw(cv, 'RGBA'); d.rectangle((0, Hh - 620, W, Hh), fill=(10, 6, 14, 190))
    d.text((180, Hh - 560), 'London at Christmas', font=font(190, True), fill='white')
    d.text((180, Hh - 330), '2027 calendar  ·  photographed in London by Xmas-world', font=font(78), fill=(245, 205, 110))
    d.text((180, Hh - 200), 'xmas-world.com', font=font(70, True), fill='white')
    pages.append(keep(cv, 0))
    for mth in range(1, 13):
        n, cap = CAL[mth]; cv = Image.new('RGB', (W, Hh), 'white'); d = ImageDraw.Draw(cv)
        pw = 1500; ph = crop(pop(photo(n)), pw / Hh, 0.5, 0.45, 1.0).resize((pw, Hh), Image.LANCZOS); cv.paste(ph, (0, 0))
        d.rectangle((0, Hh - 130, pw, Hh), fill=(0, 0, 0)); d.text((60, Hh - 105), cap + ', London', font=font(56), fill='white')
        x0 = pw + 140; gw = W - x0 - 140
        d.text((x0, 120), calendar.month_name[mth], font=font(190, True), fill=PLUM)
        d.text((x0 + gw - 330, 175), '2027', font=font(120, True), fill=RED)
        cw = gw // 7; y = 470
        for i, dn in enumerate(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']):
            d.text((x0 + i * cw + 20, y), dn, font=font(58, True), fill=RED if i >= 5 else GREY)
        y += 110; rows = calendar.Calendar(0).monthdayscalendar(2027, mth); rh = min(270, (Hh - y - 300) // len(rows))
        notes = []
        for r, wk in enumerate(rows):
            for i, dd in enumerate(wk):
                bx, by = x0 + i * cw, y + r * rh
                d.rectangle((bx, by, bx + cw - 12, by + rh - 12), outline=(230, 220, 224), width=3)
                if dd:
                    bh = (mth, dd) in BH
                    if bh: d.rectangle((bx + 3, by + 3, bx + cw - 15, by + rh - 15), fill=(253, 235, 241))
                    d.text((bx + 18, by + 10), str(dd), font=font(70, True), fill=RED if (bh or i >= 5) else INK)
                    if bh: notes.append(f'{dd} {calendar.month_abbr[mth]}: {BH[(mth, dd)]}')
        d.text((x0, Hh - 230), ('UK bank holidays: ' + '; '.join(notes)) if notes else '', font=font(48), fill=GREY)
        d.text((x0, Hh - 140), 'xmas-world.com', font=font(52, True), fill=PLUM)
        pages.append(keep(cv, mth))
    from reportlab.pdfgen import canvas as rc
    from reportlab.lib.pagesizes import A4, landscape
    pdf = rc.Canvas(path, pagesize=landscape(A4)); pw_, ph_ = landscape(A4)
    for i in range(13):
        pdf.drawImage(f'{OUT}/cal_{i:02d}.jpg', 0, 0, pw_, ph_); pdf.showPage()
    pdf.save()
    return pages

def keep(cv, i):
    cv.save(f'{OUT}/cal_{i:02d}.jpg', quality=90); t = cv.copy(); t.thumbnail((500, 500)); return t

def qa_sheet(images, path, w=360):
    ims = []
    for im in images:
        t = im.copy(); t.thumbnail((w, w)); ims.append(t)
    cols = 4; rows = (len(ims) + cols - 1) // cols
    sh = Image.new('RGB', (cols * w, rows * w), 'white')
    for i, t in enumerate(ims): sh.paste(t, ((i % cols) * w + (w - t.width) // 2, (i // cols) * w + (w - t.height) // 2))
    sh.save(path, quality=55)

if __name__ == '__main__':
    step = sys.argv[1]
    if step == 'fetch':
        u = json.load(open(BASE + '/urls.json'))
        for n, url in u.items():
            f = f'{SRC}/IMG_{n}.jpeg'
            if not os.path.exists(f):
                open(f, 'wb').write(requests.get(url, timeout=120).content)
        print('fetched', len(os.listdir(SRC)))
    if step == 'design':
        P = designs(); only = sys.argv[2:]
        res = json.load(open(BASE + '/designs.json')) if only and os.path.exists(BASE + '/designs.json') else {}
        for key, k, price, im in P:
            if only and key not in only: continue
            ext = 'jpg' if key.endswith('poster') else 'png'
            url = upload(f'merch/photo/{key}.{ext}', f'{OUT}/{key}.{ext}', 'image/jpeg' if ext == 'jpg' else 'image/png')
            mk = mockups(k, url)
            res[key] = {'file': url, 'mockups': mk, 'price': price, 'k': {kk: k[kk] for kk in ('prod', 'var', 'place', 'pos')}}
            print('mock', key, len(mk), flush=True)
        json.dump(res, open(BASE + '/designs.json', 'w'), indent=1)
        thumbs = [Image.open(io.BytesIO(requests.get(v['mockups'][0], timeout=60).content)).convert('RGB') for kk, v in res.items() if not only or kk in only]
        qa_sheet(thumbs, BASE + '/qa_mock.jpg')
        print('qa sheet', os.path.getsize(BASE + '/qa_mock.jpg'))
    if step == 'calendar':
        pages = calendar_pdf(OUT + '/London-at-Christmas-2027-Calendar.pdf')
        qa_sheet(pages[:8], BASE + '/qa_cal.jpg', w=400)
        print('pdf', os.path.getsize(OUT + '/London-at-Christmas-2027-Calendar.pdf'), 'qa', os.path.getsize(BASE + '/qa_cal.jpg'))
