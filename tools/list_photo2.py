"""Etsy listings for batch 2 (photo_products2.py) (run after QA). Records merch entries for Printful
fulfilment (merch_pf uses 'file'). Usage: list_photo.py [keys...]"""
import sys, io, json, requests
sys.path.insert(0, '/srv/etsylister'); import app
from PIL import Image

BASE = '/srv/etsylister/photo'
R = json.load(open(BASE + '/designs.json'))
SHIP = 321455078615; READY = 1539295702719
SHOT = "\n\nThe photo was taken on the streets of London by the xmas-world.com team in December 2026 - it's our own picture, so you won't find this design anywhere else."
POD = "\n\nMade to order for you and dispatched in about 2-5 working days. Printed by our production partner."
ORN = "\n\nDETAILS\n- Round glossy ceramic ornament\n- Printed on the front, ribbon included for hanging"
MUG = "\n\nDETAILS\n- White glossy ceramic mug, 11 oz (325 ml)\n- Dishwasher and microwave safe\n- Printed all the way round"
STICK = "\n\nDETAILS\n- Kiss-cut vinyl sticker, 4 x 4 in (10 x 10 cm)\n- Glossy, durable and water-resistant, easy to peel\n- Great on laptops, water bottles, notebooks and phone cases"
POST = "\n\nDETAILS\n- A3 matte paper poster (frame not included)\n- Portrait"
P = [
    dict(key='soho_neon_mug', title='Soho Neon Sign Mug - red SOHO lights photo, London gift mug',
         price=12.99, desc="The glowing red SOHO sign we photographed on a December night in London's West End, printed on both sides of a mug." + SHOT + MUG + POD,
         tags=['soho london', 'london mug', 'neon sign mug', 'soho gift', 'london gift', 'london souvenir', 'neon lights', 'west end london', 'photo mug', 'coffee mug', 'london lover gift', 'red neon', 'uk gift']),
    dict(key='soho_neon_sticker', title='Soho Neon Sign Sticker - red SOHO lights, London laptop sticker',
         price=3.49, desc="Our photo of the red neon SOHO sign in London, as a glossy kiss-cut sticker." + SHOT + STICK + POD,
         tags=['soho sticker', 'london sticker', 'neon sticker', 'laptop sticker', 'soho london', 'london souvenir', 'west end london', 'water bottle sticker', 'red neon', 'london gift', 'vinyl sticker', 'stocking filler', 'uk sticker']),
    dict(key='soho_neon_poster', title='Soho Neon Sign Print A3 - red SOHO lights London photo, wall art',
         price=19.99, desc="The red neon SOHO sign glowing over a London street at night, as an A3 (29.7 x 42 cm) print." + SHOT + POST + POD,
         tags=['soho print', 'london print', 'neon wall art', 'london poster', 'soho london', 'london wall art', 'a3 print', 'london photo', 'neon sign art', 'red neon', 'west end london', 'photo print', 'uk wall art']),
    dict(key='ct_lantern_poster', title='Chinatown Lanterns Print A3 - London red lanterns photo, Lunar New Year 2027 wall art',
         price=19.99, desc="Red lanterns strung over Gerrard Street in London's Chinatown, as an A3 (29.7 x 42 cm) print. A lucky picture for Lunar New Year (6 February 2027)." + SHOT + POST + POD,
         tags=['lunar new year', 'chinese new year', 'chinatown london', 'red lantern print', 'lunar new year gift', 'year of the goat', 'london print', 'london wall art', 'a3 print', 'asian wall art', 'cny decor', 'london photo', 'new year 2027']),
    dict(key='ct_lantern_sticker', title='Red Lanterns Sticker - Chinatown London, Lunar New Year 2027 laptop sticker',
         price=3.49, desc="A row of red lanterns from London's Chinatown, as a glossy kiss-cut sticker. A small lucky gift for Lunar New Year (6 February 2027)." + SHOT + STICK + POD,
         tags=['lunar new year', 'chinese new year', 'red lantern', 'chinatown london', 'lantern sticker', 'year of the goat', 'cny gift', 'laptop sticker', 'lucky gift', 'cny sticker', 'vinyl sticker', 'new year 2027', 'london sticker']),
    dict(key='xmas_lights_orn', title='London Christmas Lights Ornament - West End street lights photo, ceramic bauble',
         price=13.99, desc="Sparkling Christmas lights hung across a West End street in London, printed on a glossy ceramic ornament." + SHOT + ORN + POD,
         tags=['london ornament', 'london christmas', 'christmas lights', 'christmas ornament', 'london gift', 'ceramic ornament', 'london souvenir', 'west end london', 'uk christmas gift', 'photo ornament', 'london lover gift', 'travel ornament', 'english christmas']),
    dict(key='xmas_lights_mug', title='London Christmas Lights Mug - West End street lights photo, festive mug',
         price=12.99, desc="Christmas lights strung over a West End street in London, on a mug for cold December mornings." + SHOT + MUG + POD,
         tags=['london mug', 'christmas mug', 'christmas lights', 'london gift', 'london souvenir', 'festive mug', 'west end london', 'photo mug', 'london lover gift', 'winter mug', 'english christmas', 'coffee mug', 'secret santa']),
]
TAX = {'orn': ['Ornaments', 'Christmas Ornaments'], 'mug': ['Mugs'], 'poster': ['Posters', 'Prints', 'Art & Collectibles'], 'sticker': ['Stickers']}

def ok(r, w):
    if r.status_code >= 300: raise RuntimeError(f"{w} {r.status_code}: {r.text[:400]}")
    return r

def kind(key): return 'orn' if key.endswith('orn') else 'mug' if key.endswith('mug') else 'sticker' if key.endswith('sticker') else 'poster'

only = sys.argv[1:]
d = app.load(); shop = d['shop_id']
for p in P:
    key = p['key']; mk = 'photo_' + key
    if only and key not in only: continue
    if mk in d.get('merch_done', {}): print('already', key); continue
    try:
        r = R[key]; k = r['k']
        form = {'quantity': 999, 'title': p['title'][:140], 'description': p['desc'], 'price': p['price'], 'who_made': 'i_did', 'when_made': 'made_to_order',
                'taxonomy_id': app.find_taxonomy(d, TAX[kind(key)]), 'is_supply': 'false', 'type': 'physical', 'tags': ','.join(t[:20] for t in p['tags'][:13]),
                'shipping_profile_id': SHIP, 'readiness_state_id': READY}
        if d.get('rp'): form['return_policy_id'] = d['rp']
        lid = ok(app.call(d, 'POST', f'/shops/{shop}/listings', data=form), 'create').json()['listing_id']
        for rank, u in enumerate(r['mockups'][:6], 1):
            b = requests.get(u, timeout=60).content
            ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (f'{key}{rank}.jpg', io.BytesIO(b), 'image/jpeg')}, data={'rank': rank}), 'image')
        ok(app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active'}), 'publish')
        d = app.load(); md = d.setdefault('merch_done', {}); M = d.setdefault('merch', {})
        md[mk] = lid; M[str(lid)] = {'kind': mk, 'variants': {'one': k['var']}, 'file': r['file'], 'place': k['place'], 'pos': k['pos'], 'price': p['price']}
        app.save(d); print('OK', key, lid, flush=True)
    except Exception as e:
        print('ERR', key, e, flush=True)

d = app.load()
print('RESULT', json.dumps({kk: v for kk, v in d.get('merch_done', {}).items() if kk.startswith('photo_')}))
