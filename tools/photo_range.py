"""Full Printful product range from Urvesh's own London photos (aprons, puzzles, cards, tea towels, coasters, totes, blankets, pillows).
Usage: photo_range.py info            -> variant, cost, placement and print size for each product
       photo_range.py mock  [keys..]  -> print files + Printful mockups into designs.json
       photo_range.py list  [keys..]  -> Etsy listings, recorded in merch for auto-fulfilment"""
import sys, io, json, requests
sys.path.insert(0, '/srv/etsylister')
import photo_products as pp, app
from PIL import Image

RAW = 'https://raw.githubusercontent.com/47tretawn-design/xmas-world/main/social/'
DJ = pp.BASE + '/designs.json'; OUT = pp.OUT; API = 'https://api.printful.com'
PHOTOS = {
    'tb': dict(file='skd_towerbridge_up.jpg', cx=0.5, cy=0.45, name='Tower Bridge at Christmas',
               what="Tower Bridge lit up at night, seen over the tall ship and Christmas market at St Katharine Docks, London",
               tags=['tower bridge', 'london gift', 'london souvenir', 'st katharine docks', 'london christmas', 'london lover gift']),
    'ship': dict(file='skd_ship_bridge_original.jpg', cx=0.56, cy=0.45, name='St Katharine Docks Tall Ship',
                 what="A tall ship strung with Christmas lights behind the blue lifting bridge at St Katharine Docks, London",
                 tags=['tall ship', 'london gift', 'st katharine docks', 'nautical gift', 'london christmas', 'sailing gift']),
}
# product key: printful product id, preferred variant words, GBP price, Etsy taxonomy, noun, extra tags, details
PROD = {
    'apron': dict(id=894, price=24.99, tax=['Aprons'], noun='Apron', tags=['apron', 'kitchen apron', 'cooking gift', 'bbq apron', 'baking gift', 'christmas apron', 'chef gift'],
                  det="- All-over print apron, one size with adjustable neck strap\n- Polyester, front pocket\n- Machine washable"),
    'puzzle': dict(id=534, pick='252', price=24.99, tax=['Puzzles'], noun='Jigsaw Puzzle', tags=['jigsaw puzzle', 'photo puzzle', 'puzzle gift', 'family puzzle', 'christmas puzzle', 'puzzle lover'],
                   det="- Jigsaw puzzle printed with our photo\n- Glossy finish, comes in a gift bag\n- A cosy Christmas-holiday activity"),
    'card': dict(id=568, pick='5', price=4.99, tax=['Greeting Cards'], noun='Christmas Card', tags=['christmas card', 'photo card', 'london card', 'greeting card', 'xmas card', 'blank card', 'holiday card'],
                 det="- Folded greeting card with envelope\n- Photo on the front, blank inside for your own message\n- Posted to you, ready to write"),
    'teatowel': dict(id=1743, price=12.99, tax=['Tea Towels'], noun='Tea Towel', tags=['tea towel', 'kitchen towel', 'london tea towel', 'kitchen gift', 'housewarming gift', 'dish towel', 'christmas tea towel'],
                     det="- Microfiber tea towel printed with our photo\n- Soft and absorbent\n- Machine washable"),
    'coaster': dict(id=611, price=8.99, tax=['Coasters'], noun='Coaster', tags=['coaster', 'photo coaster', 'drink coaster', 'cork coaster', 'stocking filler', 'secret santa', 'desk gift'],
                    det="- Cork-backed coaster with a glossy printed top\n- Wipe clean\n- A small Secret Santa or stocking filler gift"),
    'tote': dict(id=84, price=19.99, tax=['Tote Bags'], noun='Tote Bag', tags=['tote bag', 'shopping bag', 'london tote', 'photo tote', 'reusable bag', 'gift bag', 'market bag'],
                 det="- All-over print tote bag with black handles\n- Strong polyester, holds up to 20 kg\n- Printed on both sides"),
    'blanket': dict(id=395, pick='50', price=44.99, tax=['Blankets & Throws'], noun='Throw Blanket', tags=['throw blanket', 'photo blanket', 'fleece blanket', 'sofa throw', 'cosy gift', 'winter blanket', 'christmas blanket'],
                    det="- Soft fleece throw blanket printed with our photo\n- Machine washable\n- A cosy Christmas gift"),
    'pillow': dict(id=83, pick='18', price=26.99, tax=['Decorative Pillows'], noun='Cushion', tags=['cushion', 'photo cushion', 'throw pillow', 'sofa cushion', 'home decor gift', 'housewarming', 'christmas cushion'],
                   det="- Cushion with insert, photo printed on the front\n- Hidden zip\n- Spot clean"),
}
SHOT = "\n\nThe photo was taken in London by the xmas-world.com team in December 2026 - it's our own picture, so you won't find this design anywhere else."
POD = "\n\nMade to order for you and dispatched in about 2-5 working days. Printed by our production partner.\n\nMore London Christmas at xmas-world.com"
H = pp.H

def spec(pk):
    pr = PROD[pk]
    prod = requests.get(f"{API}/products/{pr['id']}", headers=H, timeout=60).json()['result']
    vs = prod['variants']
    v = next((x for x in vs if pr.get('pick') and pr['pick'] in x['name']), vs[0])
    pf = requests.get(f"{API}/mockup-generator/printfiles/{pr['id']}", headers=H, timeout=60).json()['result']
    vp = next(x for x in pf['variant_printfiles'] if x['variant_id'] == v['id'])
    place = 'front' if 'front' in vp['placements'] else ('default' if 'default' in vp['placements'] else list(vp['placements'])[0])
    f = next(p for p in pf['printfiles'] if p['printfile_id'] == vp['placements'][place])
    return dict(prod=pr['id'], var=v['id'], vname=v['name'], cost=v['price'], place=place,
                pos={'area_width': f['width'], 'area_height': f['height'], 'width': f['width'], 'height': f['height'], 'top': 0, 'left': 0})

def keys(only):
    return [(ph, pk) for ph in PHOTOS for pk in PROD if not only or f'{ph}_{pk}' in only or pk in only or ph in only]

def ok(r, w):
    if r.status_code >= 300: raise RuntimeError(f"{w} {r.status_code}: {r.text[:300]}")
    return r

step = sys.argv[1]; only = sys.argv[2:]
if step == 'info':
    for pk in PROD:
        try:
            s = spec(pk); print(pk, s['var'], s['vname'], 'cost', s['cost'], 'price', PROD[pk]['price'], s['place'], s['pos']['width'], 'x', s['pos']['height'], flush=True)
        except Exception as e: print('ERR', pk, e, flush=True)

if step == 'mock':
    ims = {}
    for ph, pk in keys(only):
        key = f'photo_{ph}_{pk}'
        try:
            if ph not in ims:
                ims[ph] = pp.pop(Image.open(io.BytesIO(requests.get(RAW + PHOTOS[ph]['file'], timeout=60).content)).convert('RGB'))
            s = spec(pk); w, h = s['pos']['width'], s['pos']['height']
            img = pp.crop(ims[ph], w / h, PHOTOS[ph]['cx'], PHOTOS[ph]['cy'], 1.0).resize((w, h), Image.LANCZOS)
            path = f'{OUT}/{ph}_{pk}.jpg'; img.save(path, quality=93)
            url = pp.upload(f'merch/photo/{ph}_{pk}_v2.jpg', path, 'image/jpeg')
            mk = pp.mockups(s, url)
            res = json.load(open(DJ)); res[key] = {'file': url, 'mockups': mk, 'price': PROD[pk]['price'], 'cost': s['cost'],
                                                   'k': {kk: s[kk] for kk in ('prod', 'var', 'place', 'pos')}}
            json.dump(res, open(DJ, 'w'), indent=1); print('MOCK', key, len(mk), mk[0] if mk else '', flush=True)
        except Exception as e: print('ERR', key, e, flush=True)

if step == 'list':
    d = app.load(); shop = d['shop_id']; R = json.load(open(DJ))
    for ph, pk in keys(only):
        key = f'photo_{ph}_{pk}'; P = PHOTOS[ph]; pr = PROD[pk]
        if key in d.get('merch_done', {}): print('already', key); continue
        if key not in R or not R[key]['mockups']: print('nomock', key); continue
        try:
            r = R[key]; k = r['k']
            title = f"{P['name']} {pr['noun']} - London Christmas photo gift, {pr['tags'][0]}, London souvenir"[:140]
            desc = f"{P['what']}, printed on a {pr['noun'].lower()}." + SHOT + "\n\nDETAILS\n" + pr['det'] + POD
            tags = [t[:20] for t in (pr['tags'] + P['tags'])][:13]
            form = {'quantity': 999, 'title': title, 'description': desc, 'price': pr['price'], 'who_made': 'i_did', 'when_made': 'made_to_order',
                    'taxonomy_id': app.find_taxonomy(d, pr['tax']), 'is_supply': 'false', 'type': 'physical', 'tags': ','.join(tags),
                    'shipping_profile_id': pp.SHIP, 'readiness_state_id': pp.READY}
            if d.get('rp'): form['return_policy_id'] = d['rp']
            lid = ok(app.call(d, 'POST', f'/shops/{shop}/listings', data=form), 'create').json()['listing_id']
            for rank, u in enumerate(r['mockups'][:6], 1):
                b = requests.get(u, timeout=60).content
                ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (f'{ph}{pk}{rank}.jpg', io.BytesIO(b), 'image/jpeg')}, data={'rank': rank}), 'image')
            ok(app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active'}), 'publish')
            d = app.load(); d.setdefault('merch_done', {})[key] = lid
            d.setdefault('merch', {})[str(lid)] = {'kind': key, 'variants': {'one': k['var']}, 'file': r['file'], 'place': k['place'], 'pos': k['pos'], 'price': pr['price']}
            app.save(d); print('OK', key, lid, flush=True)
        except Exception as e: print('ERR', key, e, flush=True)
