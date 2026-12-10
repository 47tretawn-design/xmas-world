"""St Katharine Docks (10 Dec 2026) tall ship photo: Printful mug + printable digital card on Etsy.
Usage: skd_products.py mock | list"""
import sys, io, json, requests
sys.path.insert(0, '/srv/etsylister'); sys.path.insert(0, '/srv/etsylister')
import photo_products as pp, app
from PIL import Image

RAW = 'https://raw.githubusercontent.com/47tretawn-design/xmas-world/main/social/'
BASE = pp.BASE; OUT = pp.OUT; DJ = BASE + '/designs.json'
step = sys.argv[1]

if step == 'mock':
    im = Image.open(io.BytesIO(requests.get(RAW + 'skd_ship_bridge_original.jpg', timeout=60).content)).convert('RGB')
    sq = pp.crop(pp.pop(im), 1.0, 0.56, 0.45, 1.25)
    m = pp.two_panel(sq, bg=(18, 16, 20)); path = f'{OUT}/skd_ship_mug.png'; m.save(path)
    url = pp.upload('merch/photo/skd_ship_mug.png', path, 'image/png')
    mk = pp.mockups(pp.MUG, url)
    res = json.load(open(DJ)); res['skd_ship_mug'] = {'file': url, 'mockups': mk, 'price': 12.99, 'k': {kk: pp.MUG[kk] for kk in ('prod', 'var', 'place', 'pos')}}
    json.dump(res, open(DJ, 'w'), indent=1); print('MOCKS', json.dumps(mk))

SHOT = "\n\nThe photo was taken at St Katharine Docks, beside Tower Bridge, by the xmas-world.com team in December 2026 - it's our own picture, so you won't find this design anywhere else."

def ok(r, w):
    if r.status_code >= 300: raise RuntimeError(f"{w} {r.status_code}: {r.text[:400]}")
    return r

if step == 'list':
    d = app.load(); shop = d['shop_id']; out = {}
    # mug (Printful fulfilment via merch entry)
    if 'photo_skd_ship_mug' not in d.get('merch_done', {}):
        r = json.load(open(DJ))['skd_ship_mug']; k = r['k']
        form = {'quantity': 999, 'title': 'St Katharine Docks Christmas Mug - tall ship lights photo, London gift, Tower Bridge souvenir',
                'description': "A tall ship lit up for Christmas at St Katharine Docks in London, with the blue lifting bridge in front, printed on both sides of a mug." + SHOT +
                "\n\nDETAILS\n- White glossy ceramic mug, 11 oz (325 ml)\n- Dishwasher and microwave safe\n- Photo printed on both sides" +
                "\n\nMade to order for you and dispatched in about 2-5 working days. Printed by our production partner.",
                'price': 12.99, 'who_made': 'i_did', 'when_made': 'made_to_order', 'taxonomy_id': app.find_taxonomy(d, ['Mugs']),
                'is_supply': 'false', 'type': 'physical',
                'tags': ','.join(['london mug', 'christmas mug', 'tall ship mug', 'tower bridge', 'london gift', 'london souvenir', 'st katharine docks',
                                  'photo mug', 'sailing gift', 'nautical mug', 'secret santa', 'coffee mug', 'london lover gift']),
                'shipping_profile_id': pp.SHIP, 'readiness_state_id': pp.READY}
        if d.get('rp'): form['return_policy_id'] = d['rp']
        lid = ok(app.call(d, 'POST', f'/shops/{shop}/listings', data=form), 'create').json()['listing_id']
        for rank, u in enumerate(r['mockups'][:6], 1):
            b = requests.get(u, timeout=60).content
            ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (f'skdmug{rank}.jpg', io.BytesIO(b), 'image/jpeg')}, data={'rank': rank}), 'image')
        ok(app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active'}), 'publish')
        d = app.load(); d.setdefault('merch_done', {})['photo_skd_ship_mug'] = lid
        d.setdefault('merch', {})[str(lid)] = {'kind': 'photo_skd_ship_mug', 'variants': {'one': k['var']}, 'file': r['file'], 'place': k['place'], 'pos': k['pos'], 'price': 12.99}
        app.save(d); out['mug'] = lid
    # printable card (instant download)
    if 'skd_card' not in d.get('merch_done', {}):
        form = {'quantity': 999, 'title': 'Printable Christmas Card - St Katharine Docks tall ship photo, London Christmas card, instant download',
                'description': "A Christmas card you print at home: a tall ship lit up for Christmas at St Katharine Docks in London, beside Tower Bridge." + SHOT +
                "\n\nWHAT YOU GET\n- 1 PDF, 2 pages: print page 1 (front and back) and page 2 (inside message) on both sides of one A4 sheet, then fold in half to A5\n- Inside: 'Wishing you a Merry Christmas and a Happy New Year'\n- Print on card stock (200-300 gsm) for the best result\n\nThis is a digital download - nothing is posted. Colours may vary slightly with your printer.\n\nMore London Christmas at xmas-world.com",
                'price': 1.99, 'who_made': 'i_did', 'when_made': 'made_to_order', 'taxonomy_id': app.find_taxonomy(d, ['Digital Prints']),
                'is_supply': 'false', 'type': 'download',
                'tags': ','.join(['printable card', 'christmas card', 'london christmas', 'tower bridge', 'st katharine docks', 'london card', 'tall ship',
                                  'instant download', 'digital card', 'nautical christmas', 'print at home card', 'london gift', 'uk christmas card'])}
        if d.get('rp'): form['return_policy_id'] = d['rp']
        dr = ok(app.call(d, 'GET', f'/shops/{shop}/listings', params={'state': 'draft', 'limit': 100}), 'drafts').json()['results']
        old = [x['listing_id'] for x in dr if x['title'].startswith('Printable Christmas Card - St Katharine Docks')]
        if old:
            lid = old[0]
        else:
            lid = ok(app.call(d, 'POST', f'/shops/{shop}/listings', data=form), 'create').json()['listing_id']
        imgs = ok(app.call(d, 'GET', f'/shops/{shop}/listings/{lid}/images'), 'imgs').json().get('count', 0)
        for rank, n in ([] if imgs else list(enumerate(['listing_card_1.jpg', 'listing_card_2.jpg'], 1))):
            b = requests.get(RAW + 'skd_card/' + n, timeout=60).content
            ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (n, io.BytesIO(b), 'image/jpeg')}, data={'rank': rank}), 'image')
        pdf = requests.get(RAW + 'skd_card/SKD_Christmas_Card_A4_printable.pdf', timeout=60).content
        ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/files', files={'file': ('St_Katharine_Docks_Christmas_Card.pdf', io.BytesIO(pdf), 'application/pdf')}, data={'rank': 1, 'name': 'St_Katharine_Docks_Christmas_Card.pdf'}), 'file')
        ok(app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active'}), 'publish')
        d = app.load(); d.setdefault('merch_done', {})['skd_card'] = lid; app.save(d); out['card'] = lid
    print('RESULT', json.dumps(out))
