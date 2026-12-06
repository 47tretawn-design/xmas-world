"""London Christmas 2026 souvenirs, batch 2 (Urvesh's uploads of 5-6 Dec 2026).
Steps: design | mock <k> | list [k]. Physical items via Printful, plus a digital wallpaper pack."""
import sys, io, os, json, time, glob, zipfile, requests, boto3
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, '/srv/etsylister'); import app
STEP = sys.argv[1] if len(sys.argv) > 1 else 'design'
C = 'https://amp-acc-f3a9e2da18fe-xmas-world-social-f7043d43.cdn.ample.computer/social/london/'
c = json.load(open('/srv/etsylister/s3.json'))
s3 = boto3.client('s3', endpoint_url=c['endpoint'], aws_access_key_id=c['key'], aws_secret_access_key=c['secret'], region_name='auto',
                  config=boto3.session.Config(s3={'addressing_style': 'path'}))
K = open('/srv/etsylister/printful_token.txt').read().strip(); H = {'Authorization': 'Bearer ' + K, 'X-PF-Store-Id': '19138880'}
W = '/srv/etsylister/work/london2'; os.makedirs(W, exist_ok=True)
fonts = sorted(glob.glob('/srv/etsylister/fonts/*.ttf')) + sorted(glob.glob('/usr/share/fonts/**/*.ttf', recursive=True))
def font(kind, size):
    for f in fonts:
        if kind in f.lower(): return ImageFont.truetype(f, size)
    return ImageFont.truetype([f for f in fonts if 'bold' in f.lower()][0], size)
SERIF = lambda s: font('playfair', s) if any('playfair' in f.lower() for f in fonts) else font('serif-bold', s)
SANS = lambda s: font('poppins-bold', s) if any('poppins-bold' in f.lower() for f in fonts) else font('bold', s)
RED = (178, 24, 38); CREAM = (250, 245, 236); GOLD = (196, 152, 64); NAVY = (18, 28, 56)
def img(n): return Image.open(io.BytesIO(requests.get(C + n + '.jpg', timeout=60).content)).convert('RGB')
def ctext(d, y, t, f, fill, Wd):
    w = d.textlength(t, font=f); d.text(((Wd - w) / 2, y), t, font=f, fill=fill)
def fit(im, w, h, cy=0.5):
    """centre-crop im to aspect w:h (vertical anchor cy), then resize to w x h"""
    r = w / h
    if im.width / im.height > r:
        nw = int(im.height * r); x = (im.width - nw) // 2; im = im.crop((x, 0, x + nw, im.height))
    else:
        nh = int(im.width / r); y = int((im.height - nh) * cy); im = im.crop((0, y, im.width, y + nh))
    return im.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
def up(path, key, ct='image/png'):
    s3.upload_file(path, c['bucket'], key, ExtraArgs={'ContentType': ct}); return c['cdn'] + '/' + key

WALL = ['0892b', '0892a', '0927a', '0927b', '0965p', '0967a', '0914b', '0925a', '0918b', '0923a']

def designs():
    night = img('0965p'); arc = img('0892b'); bld = img('0967a')
    out = {}
    # A4 poster, navy band
    p = Image.new('RGB', (2480, 3544), NAVY)
    p.paste(fit(night, 2240, 2560, 0.45), (120, 120)); d = ImageDraw.Draw(p)
    ctext(d, 2800, 'LONDON AT NIGHT', SERIF(210), (255, 236, 190), 2480)
    ctext(d, 3090, 'Christmas 2026', SANS(110), (230, 230, 230), 2480)
    d.line([(940, 3290), (1540, 3290)], fill=GOLD, width=8)
    p.save(W + '/poster.png'); out['poster'] = up(W + '/poster.png', 'merch/london2/poster_night.png')
    # ornament 1: starlit arcade, band at bottom
    o = fit(arc, 954, 954, 0.25); d = ImageDraw.Draw(o)
    d.rectangle([0, 760, 954, 954], fill=(150, 20, 32)); ctext(d, 790, 'LONDON 2026', SANS(84), (255, 255, 255), 954)
    o.save(W + '/orn_arcade.png'); out['orn_arcade'] = up(W + '/orn_arcade.png', 'merch/london2/orn_arcade.png')
    # ornament 2: lit Victorian building at night (top of frame)
    o = fit(bld, 954, 954, 0.2); d = ImageDraw.Draw(o)
    d.rectangle([0, 760, 954, 954], fill=NAVY); ctext(d, 790, 'LONDON 2026', SANS(84), (255, 236, 190), 954)
    o.save(W + '/orn_night.png'); out['orn_night'] = up(W + '/orn_night.png', 'merch/london2/orn_night.png')
    # mug: three night panels + navy band
    m = Image.new('RGB', (2700, 1050), NAVY)
    m.paste(fit(night, 900, 900, 0.45), (0, 0)); m.paste(fit(arc, 900, 900, 0.25), (900, 0)); m.paste(fit(bld, 900, 900, 0.2), (1800, 0))
    d = ImageDraw.Draw(m); ctext(d, 915, 'LONDON AT NIGHT  ·  CHRISTMAS 2026', SANS(84), (255, 236, 190), 2700)
    m.save(W + '/mug.png'); out['mug'] = up(W + '/mug.png', 'merch/london2/mug_night.png')
    # digital wallpaper pack: 10 x 1080x1920 + preview images
    z = zipfile.ZipFile(W + '/London_Christmas_2026_Wallpapers.zip', 'w', zipfile.ZIP_DEFLATED)
    walls = []
    for i, n in enumerate(WALL, 1):
        wim = fit(img(n), 1080, 1920, 0.5); fn = f'{W}/wall{i:02d}.jpg'; wim.save(fn, quality=93); walls.append(wim)
        z.write(fn, f'London_Christmas_2026_{i:02d}.jpg')
    z.close()
    pv = Image.new('RGB', (2000, 2000), CREAM); d = ImageDraw.Draw(pv)
    ctext(d, 50, 'London Christmas 2026', SERIF(120), RED, 2000)
    ctext(d, 210, '10 phone wallpapers  ·  real photos  ·  instant download', SANS(54), (60, 60, 60), 2000)
    for i, wim in enumerate(walls):
        t = wim.resize((340, 604), Image.LANCZOS); pv.paste(t, (70 + (i % 5) * 380, 330 + (i // 5) * 830))
    pv.save(W + '/wall_preview.jpg', quality=88)
    pv2 = Image.new('RGB', (2000, 2000), NAVY)
    for i, k in enumerate((0, 4, 6)):
        t = walls[k].resize((560, 996), Image.LANCZOS); pv2.paste(t, (100 + i * 620, 500))
    d = ImageDraw.Draw(pv2); ctext(d, 150, 'Bring London home', SERIF(130), (255, 236, 190), 2000)
    ctext(d, 1600, 'iPhone + Android  ·  1080 x 1920', SANS(64), (255, 255, 255), 2000)
    pv2.save(W + '/wall_preview2.jpg', quality=88)
    out['wall_zip'] = W + '/London_Christmas_2026_Wallpapers.zip'
    out['wall_imgs'] = [W + '/wall_preview.jpg', W + '/wall_preview2.jpg'] + [f'{W}/wall{i:02d}.jpg' for i in (1, 5, 6, 7)]
    json.dump(out, open(W + '/files.json', 'w')); print(json.dumps(out, indent=1))

PROD = {
 'poster': dict(pid=268, vid=8947, place='default', area=(2480, 3544), price=11.99, tax=['Prints', 'Posters'],
   title='London at Night Christmas Print, Red Bus Christmas Lights Photo Print A4, London Wall Art 2026, London Gift, Christmas in London Poster',
   tags=['london print', 'london at night', 'christmas print', 'red bus print', 'london wall art', 'london gift', 'christmas 2026', 'london poster', 'city at night', 'london souvenir', 'london photo', 'uk wall art', 'travel print'],
   desc='London at Christmas after dark: a red double-decker bus heading down a lit West End street, a real photo we took in December 2026, printed as an A4 (21 x 30 cm) matte art print.\n\nA keepsake for anyone who loves London, has a trip coming up, or misses it at Christmas.\n\nPrinted on thick enhanced matte paper. Frame not included. Made to order and dispatched within a few days.'),
 'orn_arcade': dict(pid=881, vid=22782, place='front', area=(954, 954), price=14.99, tax=['Ornaments', 'Christmas Ornaments'],
   title='London Christmas Ornament 2026, Starlit Arcade Christmas Lights Ceramic Bauble, London Souvenir Tree Decoration, Mayfair Christmas Keepsake',
   tags=['london ornament', 'christmas ornament', 'london souvenir', 'london 2026', 'ceramic ornament', 'christmas stars', 'mayfair', 'tree decoration', 'london keepsake', 'christmas bauble', 'london gift', 'travel ornament', 'dated ornament'],
   desc='A round ceramic Christmas ornament with our own photo of a starlit London arcade at Christmas 2026, glowing with paper stars and fairy lights. Comes with a gold ribbon for hanging.\n\nA dated keepsake of a London Christmas. Made to order and dispatched within a few days.'),
 'orn_night': dict(pid=881, vid=22782, place='front', area=(954, 954), price=14.99, tax=['Ornaments', 'Christmas Ornaments'],
   title='London at Night Christmas Ornament 2026, Victorian London Building Ceramic Bauble, London Souvenir Tree Decoration, London Keepsake Gift',
   tags=['london ornament', 'christmas ornament', 'london at night', 'london souvenir', 'london 2026', 'ceramic ornament', 'tree decoration', 'london keepsake', 'christmas bauble', 'london gift', 'travel ornament', 'dated ornament', 'victorian london'],
   desc='A round ceramic Christmas ornament with our own photo of a grand Victorian London building lit up gold on a December night, Christmas 2026. Comes with a gold ribbon for hanging.\n\nA dated keepsake for anyone who has been to London or dreams of it. Made to order and dispatched within a few days.'),
 'mug': dict(pid=19, vid=1320, place='default', area=(2700, 1050), price=12.99, tax=['Mugs'],
   title='London at Night Christmas Mug 2026, Red Bus and Christmas Lights Photo Mug, London Souvenir Gift, 11oz Ceramic Coffee Mug, London Gift',
   tags=['london mug', 'london christmas', 'london at night', 'red bus', 'christmas lights', 'london souvenir', 'christmas mug', 'london gift', 'photo mug', 'coffee mug', 'christmas 2026', 'london 2026', 'west end'],
   desc='London at night, Christmas 2026, on a mug: our own photos of a red bus on a lit West End street, a starlit Mayfair arcade and a Victorian building glowing gold, wrapped round an 11oz white glossy ceramic mug.\n\nDishwasher and microwave safe. Made to order and dispatched within a few days.'),
}
WALLP = dict(price=1.99, tax=['Digital Prints'],
   title='London Christmas Phone Wallpapers, 10 Real Photo Lock Screens, London Christmas Lights 2026, iPhone Android Wallpaper Pack, Digital Download',
   tags=['london wallpaper', 'phone wallpaper', 'christmas wallpaper', 'iphone wallpaper', 'android wallpaper', 'lock screen', 'london christmas', 'christmas lights', 'digital download', 'london 2026', 'london aesthetic', 'stocking filler', 'london gift'],
   desc='Ten phone wallpapers of London at Christmas 2026, all real photos we took on the streets this December: Regent Street\'s angels, a starlit Mayfair arcade, giant Christmas trees, a red bus at night, Oxford Street lights and more.\n\n'
        'WHAT YOU GET\nA ZIP file with 10 high-resolution JPGs (1080 x 1920 pixels) that fit iPhone and Android lock screens. Instant download from Etsy once you pay.\n\n'
        'HOW TO SET IT\niPhone: save the image to Photos > Share > Use as Wallpaper. Android: open the image > menu > Set as wallpaper.\n\n'
        'This is a DIGITAL product: nothing will be posted. For personal use only.\n\nFrom Xmas-world.com - celebrations from around the world.')
def pos(a): return {'area_width': a[0], 'area_height': a[1], 'width': a[0], 'height': a[1], 'top': 0, 'left': 0}

def mockups(k, url):
    p = PROD[k]
    for _ in range(5):
        r = requests.post(f"https://api.printful.com/mockup-generator/create-task/{p['pid']}", headers=H,
                          json={'variant_ids': [p['vid']], 'format': 'jpg', 'files': [{'placement': p['place'], 'image_url': url, 'position': pos(p['area'])}]}).json()
        if isinstance(r.get('result'), dict): break
        print('wait', str(r)[:120]); time.sleep(62)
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

def base_form(d, title, desc, price, tags, taxname, typ):
    try: tax = app.find_taxonomy(d, taxname)
    except Exception: tax = app.find_taxonomy(d, ['Mugs'])
    f = {'quantity': 999, 'title': title, 'description': desc, 'price': price, 'who_made': 'i_did', 'when_made': 'made_to_order',
         'taxonomy_id': tax, 'is_supply': 'false', 'type': typ, 'tags': ','.join(t for t in tags if len(t) <= 20)}
    if typ == 'physical': f.update(shipping_profile_id=321455078615, readiness_state_id=1539295702719)
    if d.get('rp'): f['return_policy_id'] = d['rp']
    return f

def list_all(only=None):
    files = json.load(open(W + '/files.json'))
    d = app.load(); shop = d['shop_id']; md = d.setdefault('merch_done', {}); M = d.setdefault('merch', {})
    for k, p in PROD.items():
        if only and k != only: continue
        key = 'london2_' + k
        if key in md: print('already', k, md[key]); continue
        imgs = mockups(k, files[k])[:6]
        form = base_form(d, p['title'], p['desc'], p['price'], p['tags'], p['tax'], 'physical')
        lid = ok(app.call(d, 'POST', f'/shops/{shop}/listings', data=form), 'create ' + k).json()['listing_id']
        for rank, u in enumerate((imgs + [files[k]])[:8], 1):
            b = requests.get(u, timeout=60).content
            ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (f'{k}{rank}.jpg', io.BytesIO(b), 'image/jpeg')}, data={'rank': rank}), 'image')
        ok(app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active'}), 'publish')
        md[key] = lid; M[str(lid)] = {'kind': key, 'variants': {'one': p['vid']}, 'file': files[k], 'place': p['place'], 'pos': pos(p['area']), 'price': p['price']}
        app.save(d); print('OK', k, lid); sys.stdout.flush()
    if only and only != 'wall': return
    key = 'london2_wall'
    if key in md: print('already wall', md[key]); return
    p = WALLP
    form = base_form(d, p['title'], p['desc'], p['price'], p['tags'], p['tax'], 'download')
    lid = ok(app.call(d, 'POST', f'/shops/{shop}/listings', data=form), 'create wall').json()['listing_id']
    for rank, fn in enumerate(files['wall_imgs'][:8], 1):
        with open(fn, 'rb') as f:
            ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (os.path.basename(fn), f, 'image/jpeg')}, data={'rank': rank}), 'image')
    with open(files['wall_zip'], 'rb') as f:
        ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/files', files={'file': ('London_Christmas_2026_Wallpapers.zip', f, 'application/zip')},
                    data={'name': 'London_Christmas_2026_Wallpapers.zip'}), 'file')
    ok(app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active'}), 'publish')
    md[key] = lid; app.save(d); print('OK wall', lid)

if STEP == 'design': designs()
elif STEP == 'list': list_all(sys.argv[2] if len(sys.argv) > 2 else None)
