"""Tower Bridge view from St Katharine Docks (10 Dec 2026): Printful mug + A3 poster on Etsy.
Usage: tb_products.py mock | list"""
import sys, io, json, requests
sys.path.insert(0, '/srv/etsylister')
import photo_products as pp, photo_products2 as pp2, app
from PIL import Image

RAW = 'https://raw.githubusercontent.com/47tretawn-design/xmas-world/main/social/'
DJ = pp.BASE + '/designs.json'; OUT = pp.OUT
SHOT = "\n\nThe photo was taken from St Katharine Docks by the xmas-world.com team in December 2026 - it's our own picture, so you won't find this design anywhere else."
POD = "\n\nMade to order for you and dispatched in about 2-5 working days. Printed by our production partner."
P = {
    'tb_view_mug': dict(title='Tower Bridge Christmas Mug - St Katharine Docks night photo, London gift, London souvenir mug', price=12.99, tax=['Mugs'],
        desc="Tower Bridge lit up at night, seen over the Christmas market and tall ship at St Katharine Docks, printed on both sides of a mug." + SHOT +
             "\n\nDETAILS\n- White glossy ceramic mug, 11 oz (325 ml)\n- Dishwasher and microwave safe\n- Photo printed on both sides" + POD,
        tags=['tower bridge mug', 'london mug', 'christmas mug', 'london gift', 'london souvenir', 'tower bridge', 'st katharine docks',
              'photo mug', 'london lover gift', 'secret santa', 'coffee mug', 'tall ship', 'uk gift']),
    'tb_view_poster': dict(title='Tower Bridge Print A3 - London at Christmas night photo, St Katharine Docks wall art, London poster', price=19.99,
        tax=['Posters', 'Prints', 'Art & Collectibles'],
        desc="Tower Bridge glowing at night, framed by the masts of a tall ship and the Christmas market at St Katharine Docks, as an A3 (29.7 x 42 cm) print." + SHOT +
             "\n\nDETAILS\n- A3 matte paper poster (frame not included)\n- Portrait" + POD,
        tags=['tower bridge print', 'london print', 'london poster', 'london wall art', 'a3 print', 'tower bridge', 'london at night',
              'st katharine docks', 'christmas print', 'london photo', 'london gift', 'tall ship print', 'uk wall art']),
}

def ok(r, w):
    if r.status_code >= 300: raise RuntimeError(f"{w} {r.status_code}: {r.text[:400]}")
    return r

step = sys.argv[1]
if step == 'mock':
    im = pp.pop(Image.open(io.BytesIO(requests.get(RAW + 'skd_towerbridge_up.jpg', timeout=60).content)).convert('RGB'))
    res = json.load(open(DJ))
    m = pp.two_panel(pp.crop(im, 1.0, 0.5, 0.42, 1.0), bg=(14, 14, 22)); m.save(f'{OUT}/tb_view_mug.png')
    K, pw, ph = pp2.poster_spec()
    p = pp.crop(im, pw / ph, 0.5, 0.5, 1.0).resize((pw, ph), Image.LANCZOS); p.save(f'{OUT}/tb_view_poster.jpg', quality=93)
    for key, k, ext in [('tb_view_mug', pp.MUG, 'png'), ('tb_view_poster', K, 'jpg')]:
        url = pp.upload(f'merch/photo/{key}_v2.{ext}', f'{OUT}/{key}.{ext}', 'image/png' if ext == 'png' else 'image/jpeg')
        mk = pp.mockups(k, url)
        res[key] = {'file': url, 'mockups': mk, 'price': P[key]['price'], 'k': {kk: k[kk] for kk in ('prod', 'var', 'place', 'pos')}}
        json.dump(res, open(DJ, 'w'), indent=1); print('MOCK', key, json.dumps(mk[:1]), flush=True)

if step == 'list':
    d = app.load(); shop = d['shop_id']; R = json.load(open(DJ))
    for key, p in P.items():
        mk = 'photo_' + key
        if mk in d.get('merch_done', {}): print('already', key); continue
        r = R[key]; k = r['k']
        form = {'quantity': 999, 'title': p['title'][:140], 'description': p['desc'], 'price': p['price'], 'who_made': 'i_did', 'when_made': 'made_to_order',
                'taxonomy_id': app.find_taxonomy(d, p['tax']), 'is_supply': 'false', 'type': 'physical', 'tags': ','.join(t[:20] for t in p['tags'][:13]),
                'shipping_profile_id': pp.SHIP, 'readiness_state_id': pp.READY}
        if d.get('rp'): form['return_policy_id'] = d['rp']
        lid = ok(app.call(d, 'POST', f'/shops/{shop}/listings', data=form), 'create').json()['listing_id']
        for rank, u in enumerate(r['mockups'][:6], 1):
            b = requests.get(u, timeout=60).content
            ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (f'{key}{rank}.jpg', io.BytesIO(b), 'image/jpeg')}, data={'rank': rank}), 'image')
        ok(app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active'}), 'publish')
        d = app.load(); d.setdefault('merch_done', {})[mk] = lid
        d.setdefault('merch', {})[str(lid)] = {'kind': mk, 'variants': {'one': k['var']}, 'file': r['file'], 'place': k['place'], 'pos': k['pos'], 'price': p['price']}
        app.save(d); print('OK', key, lid, flush=True)

if step == 'fix':
    # replace images + print file on already-listed items after the rotation fix
    d = app.load(); shop = d['shop_id']; R = json.load(open(DJ))
    for key in P:
        lid = d.get('merch_done', {}).get('photo_' + key)
        if not lid: continue
        r = R[key]
        old = ok(app.call(d, 'GET', f'/listings/{lid}/images'), 'imgs').json()['results']
        for rank, u in enumerate(r['mockups'][:6], 1):
            b = requests.get(u, timeout=60).content
            ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (f'{key}_v2_{rank}.jpg', io.BytesIO(b), 'image/jpeg')}, data={'rank': rank, 'overwrite': 'true'}), 'image')
        for im in old:
            app.call(d, 'DELETE', f"/shops/{shop}/listings/{lid}/images/{im['listing_image_id']}")
        d = app.load(); d['merch'][str(lid)]['file'] = r['file']; app.save(d); print('FIXED', key, lid, len(old), flush=True)
