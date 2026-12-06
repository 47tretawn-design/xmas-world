"""London Christmas 2026 photo souvenirs from Urvesh's own footage (6 Dec 2026)."""
import sys, io, json, time, glob, requests, boto3
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, '/srv/etsylister'); import app
STEP = sys.argv[1] if len(sys.argv) > 1 else 'design'
C = 'https://amp-acc-f3a9e2da18fe-xmas-world-social-f7043d43.cdn.ample.computer/social/london/'
c = json.load(open('/srv/etsylister/s3.json'))
s3 = boto3.client('s3', endpoint_url=c['endpoint'], aws_access_key_id=c['key'], aws_secret_access_key=c['secret'], region_name='auto',
                  config=boto3.session.Config(s3={'addressing_style': 'path'}))
K = open('/srv/etsylister/printful_token.txt').read().strip(); H = {'Authorization': 'Bearer ' + K, 'X-PF-Store-Id': '19138880'}
W = '/srv/etsylister/work/london'; import os; os.makedirs(W, exist_ok=True)
fonts = sorted(glob.glob('/srv/etsylister/fonts/*.ttf')) + sorted(glob.glob('/usr/share/fonts/**/*.ttf', recursive=True))
def font(kind, size):
    for f in fonts:
        n = f.lower()
        if kind in n: return ImageFont.truetype(f, size)
    return ImageFont.truetype([f for f in fonts if 'bold' in f.lower()][0], size)
SERIF = lambda s: font('playfair', s) if any('playfair' in f.lower() for f in fonts) else font('serif-bold', s)
SANS = lambda s: font('poppins-bold', s) if any('poppins-bold' in f.lower() for f in fonts) else font('bold', s)
RED = (178, 24, 38); CREAM = (250, 245, 236); GOLD = (196, 152, 64)
def img(n): return Image.open(io.BytesIO(requests.get(C + n + '.jpg', timeout=60).content)).convert('RGB')
def ctext(d, y, t, f, fill, W):
    w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=fill)
def up(path, key):
    s3.upload_file(path, c['bucket'], key, ExtraArgs={'ContentType': 'image/png'}); return c['cdn'] + '/' + key

def designs():
    ang = img('0923a'); oxf = img('0916a'); gar = img('0847a')
    out = {}
    # poster A4 portrait 2480x3544: photo top, cream band with title
    p = Image.new('RGB', (2480, 3544), CREAM)
    ph = ang.crop((0, 0, 1080, 1000)).resize((2240, 2074), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
    p.paste(ph, (120, 120)); d = ImageDraw.Draw(p)
    ctext(d, 2330, 'REGENT STREET', SERIF(230), RED, 2480)
    ctext(d, 2640, 'London  ·  Christmas 2026', SANS(110), (60, 60, 60), 2480)
    d.line([(940, 2860), (1540, 2860)], fill=GOLD, width=8)
    ctext(d, 2950, 'Under the angels on Regent Street', SANS(80), (110, 110, 110), 2480)
    p.save(W + '/poster.png'); out['poster'] = up(W + '/poster.png', 'merch/london/poster_a4.png')
    # card 5x7 front 1546x2146
    cd = Image.new('RGB', (1546, 2146), CREAM)
    cd.paste(ang.crop((0, 0, 1080, 1000)).resize((1426, 1320), Image.LANCZOS), (60, 60)); d = ImageDraw.Draw(cd)
    ctext(d, 1480, 'Merry Christmas', SERIF(138), RED, 1546)
    ctext(d, 1700, 'from London', SANS(100), (60, 60, 60), 1546)
    ctext(d, 1880, 'Regent Street · 2026', SANS(60), GOLD, 1546)
    cd.save(W + '/card.png'); out['card'] = up(W + '/card.png', 'merch/london/card_front.png')
    # ornament circle 954x954
    o = ang.crop((0, 0, 1080, 1080)).resize((954, 954), Image.LANCZOS); d = ImageDraw.Draw(o)
    d.rectangle([0, 760, 954, 954], fill=(150, 20, 32))
    ctext(d, 775, 'LONDON 2026', SANS(84), (255, 255, 255), 954)
    o.save(W + '/ornament.png'); out['ornament'] = up(W + '/ornament.png', 'merch/london/ornament.png')
    # mug 2700x1050: three photo panels + red band
    m = Image.new('RGB', (2700, 1050), RED)
    def panel(im, top): return im.crop((90, top, 990, top + 900)).resize((900, 900), Image.LANCZOS)
    m.paste(panel(ang, 0), (0, 0)); m.paste(panel(oxf, 0), (900, 0)); m.paste(panel(gar, 560), (1800, 0))
    d = ImageDraw.Draw(m); ctext(d, 915, 'LONDON  ·  CHRISTMAS 2026', SANS(88), (255, 255, 255), 2700)
    m.save(W + '/mug.png'); out['mug'] = up(W + '/mug.png', 'merch/london/mug.png')
    json.dump(out, open(W + '/files.json', 'w')); print(out)

PROD = {
 'poster': dict(pid=268, vid=8947, place='default', area=(2480, 3544), price=14.99, tax=['Prints', 'Posters'],
   title='Regent Street Christmas Lights Print, London Christmas 2026 Wall Art, Angel Lights Photo Print A4, London Gift, West End Christmas Poster',
   tags=['london christmas', 'regent street', 'christmas lights', 'angel lights', 'london print', 'london wall art', 'west end', 'london gift', 'christmas poster', 'london photo', 'christmas 2026', 'london souvenir', 'city print'],
   desc='A real photo of the famous angel lights over Regent Street, taken on Christmas shopping day, 5 December 2026, printed as an A4 (21 x 30 cm) matte art print.\n\nShot by us on the day the street was closed for the Christmas parade. A keepsake for anyone who loves London at Christmas or could not be there this year.\n\nPrinted on thick enhanced matte paper. Frame not included. Made to order and dispatched within a few days.'),
 'card': dict(pid=568, vid=14458, place='front', area=(1546, 2146), price=3.99, tax=['Greeting Cards', 'Christmas Cards'],
   title='London Christmas Card, Regent Street Angel Lights Photo Card, Merry Christmas from London, 5x7 Christmas Card, West End Christmas',
   tags=['london xmas card', 'regent street', 'christmas card', 'angel lights', 'merry christmas', 'from london', 'london card', 'west end', 'christmas 2026', 'photo card', 'uk christmas card', 'london gift', 'xmas card'],
   desc='Merry Christmas from London. A real photo of the Regent Street angel lights, taken by us on 5 December 2026, on a 5x7 inch folded greeting card with envelope. Blank inside for your own message.\n\nMade to order and dispatched within a few days.'),
 'ornament': dict(pid=881, vid=22782, place='front', area=(954, 954), price=14.99, tax=['Ornaments', 'Christmas Ornaments'],
   title='London Christmas Ornament 2026, Regent Street Angel Lights Ceramic Bauble, London Souvenir Tree Decoration, Christmas in London Keepsake',
   tags=['london ornament', 'christmas ornament', 'regent street', 'london souvenir', 'angel lights', 'ceramic ornament', 'london 2026', 'tree decoration', 'london keepsake', 'christmas bauble', 'london gift', 'west end', 'travel ornament'],
   desc='A round ceramic Christmas ornament with our own photo of the Regent Street angel lights, London, Christmas 2026. Comes with a gold ribbon for hanging.\n\nA lovely dated keepsake of a London Christmas. Made to order and dispatched within a few days.'),
 'mug': dict(pid=19, vid=1320, place='default', area=(2700, 1050), price=15.99, tax=['Mugs'],
   title='London Christmas Mug 2026, Regent Street Christmas Lights Photo Mug, London Souvenir Gift, 11oz Ceramic Coffee Mug',
   tags=['london mug', 'london christmas', 'regent street', 'mayfair', 'christmas lights', 'london souvenir', 'christmas mug', 'london gift', 'photo mug', 'coffee mug', 'west end', 'christmas 2026', 'london 2026'],
   desc='Christmas in London 2026 on a mug: our own photos of the Regent Street angel lights, Regent Street decked out on parade day and a garlanded Mayfair doorway, wrapped round an 11oz white glossy ceramic mug.\n\nDishwasher and microwave safe. Made to order and dispatched within a few days.'),
}
def pos(a): return {'area_width': a[0], 'area_height': a[1], 'width': a[0], 'height': a[1], 'top': 0, 'left': 0}

def mockups(k, url):
    p = PROD[k]
    for _ in range(4):
        r = requests.post(f"https://api.printful.com/mockup-generator/create-task/{p['pid']}", headers=H,
                          json={'variant_ids': [p['vid']], 'format': 'jpg', 'files': [{'placement': p['place'], 'image_url': url, 'position': pos(p['area'])}]}).json()
        if isinstance(r.get('result'), dict): break
        print('wait', str(r)[:200]); time.sleep(62)
    tk = r['result']['task_key']
    for i in range(30):
        time.sleep(6); rr = requests.get('https://api.printful.com/mockup-generator/task', params={'task_key': tk}, headers=H).json()['result']
        if rr['status'] == 'completed':
            return [m['mockup_url'] for m in rr['mockups']] + [x['url'] for m in rr['mockups'] for x in m.get('extra', [])]
        if rr['status'] == 'failed': raise RuntimeError(str(rr)[:400])
    raise RuntimeError('mockup timeout')

def ok(r, w):
    if r.status_code >= 300: raise RuntimeError(f"{w} {r.status_code}: {r.text[:400]}")
    return r

def list_all(only=None):
    files = json.load(open(W + '/files.json'))
    d = app.load(); shop = d['shop_id']; md = d.setdefault('merch_done', {}); M = d.setdefault('merch', {})
    for k, p in PROD.items():
        if only and k != only: continue
        key = 'london_' + k
        if key in md: print('already', k, md[key]); continue
        imgs = mockups(k, files[k])[:6]
        try: tax = app.find_taxonomy(d, p['tax'])
        except Exception: tax = app.find_taxonomy(d, ['Mugs'])
        form = {'quantity': 999, 'title': p['title'], 'description': p['desc'], 'price': p['price'], 'who_made': 'i_did', 'when_made': 'made_to_order',
                'taxonomy_id': tax, 'is_supply': 'false', 'type': 'physical', 'tags': ','.join(t for t in p['tags'] if len(t) <= 20),
                'shipping_profile_id': 321455078615, 'readiness_state_id': 1539295702719}
        if d.get('rp'): form['return_policy_id'] = d['rp']
        lid = ok(app.call(d, 'POST', f'/shops/{shop}/listings', data=form), 'create ' + k).json()['listing_id']
        srcs = imgs + [files[k]]
        for rank, u in enumerate(srcs[:8], 1):
            b = requests.get(u, timeout=60).content
            ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (f'{k}{rank}.jpg', io.BytesIO(b), 'image/jpeg')}, data={'rank': rank}), 'image')
        ok(app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active'}), 'publish')
        md[key] = lid; M[str(lid)] = {'kind': key, 'variants': {'one': p['vid']}, 'file': files[k], 'place': p['place'], 'pos': pos(p['area']), 'price': p['price']}
        app.save(d); print('OK', k, lid, imgs[0]); sys.stdout.flush()

if STEP == 'design': designs()
elif STEP == 'mock': print(mockups(sys.argv[2], json.load(open(W + '/files.json'))[sys.argv[2]]))
elif STEP == 'list': list_all(sys.argv[2] if len(sys.argv) > 2 else None)
