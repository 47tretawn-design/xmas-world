"""Etsy listings for the photo products made by photo_products.py (run after QA). Records merch entries for Printful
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
P = [
    dict(key='cg_tree_orn', title='London Christmas Tree Ornament - Covent Garden lights photo, ceramic bauble, London gift',
         price=13.99, desc="A real London Christmas on your tree: the giant lit tree at Covent Garden, printed on a glossy ceramic ornament." + SHOT + ORN + POD,
         tags=['london ornament', 'london christmas', 'covent garden', 'christmas ornament', 'london gift', 'ceramic ornament', 'london souvenir', 'christmas tree', 'uk christmas gift', 'photo ornament', 'london lover gift', 'travel ornament', 'english christmas']),
    dict(key='cg_tree_mug', title='London Christmas Tree Mug - Covent Garden lights photo, London gift mug',
         price=12.99, desc="The Covent Garden Christmas tree in full sparkle, on a mug for cold mornings." + SHOT + MUG + POD,
         tags=['london mug', 'christmas mug', 'covent garden', 'london gift', 'london souvenir', 'christmas tree mug', 'uk gift', 'photo mug', 'london lover gift', 'winter mug', 'english christmas', 'coffee mug', 'gift for her']),
    dict(key='ct_lantern_orn', title='Chinatown Lantern Ornament - London red lanterns, Lunar New Year 2027 decoration',
         price=13.99, desc="Rows of red lanterns over Chinatown, London - a lucky decoration for Lunar New Year (6 February 2027) or any time of year." + SHOT + ORN + POD,
         tags=['lunar new year', 'chinese new year', 'red lantern', 'chinatown london', 'lunar new year gift', 'year of the goat', 'cny decoration', 'london ornament', 'lantern ornament', 'ceramic ornament', 'asian decor', 'lucky gift', 'new year 2027']),
    dict(key='ct_lantern_mug', title='Chinatown Red Lanterns Mug - London, Lunar New Year 2027 gift',
         price=12.99, desc="Red lanterns strung over Chinatown in London, wrapped around a mug. A bright gift for Lunar New Year (6 February 2027)." + SHOT + MUG + POD,
         tags=['lunar new year', 'chinese new year', 'red lantern mug', 'chinatown london', 'lunar new year gift', 'year of the goat', 'cny gift', 'london mug', 'asian gift', 'lucky gift', 'new year 2027', 'photo mug', 'coffee mug']),
    dict(key='snowman_mug', title='Light-Up Snowman Mug - glowing Christmas snowman photo, winter mug',
         price=12.99, desc="A glowing light-up snowman we spotted on our December photo walk, on a mug for hot chocolate season." + SHOT + MUG + POD,
         tags=['snowman mug', 'christmas mug', 'winter mug', 'hot chocolate mug', 'snowman gift', 'christmas lights', 'festive mug', 'secret santa', 'stocking filler', 'photo mug', 'uk christmas gift', 'cosy mug', 'coffee mug']),
    dict(key='cg_tree_poster', title='London Christmas Tree Print A3 - Covent Garden lights photo poster, wall art',
         price=19.99, desc="The Covent Garden Christmas tree at night, as an A3 (29.7 x 42 cm) print. Lovely framed for the festive season or all year in a London-lover's home." + SHOT +
         "\n\nDETAILS\n- A3 matte paper poster (frame not included)\n- Portrait" + POD,
         tags=['london print', 'christmas print', 'covent garden', 'london poster', 'london wall art', 'christmas wall art', 'a3 print', 'london photo', 'london gift', 'festive decor', 'christmas decor', 'photo print', 'uk wall art']),
]
TAX = {'orn': ['Ornaments', 'Christmas Ornaments'], 'mug': ['Mugs'], 'poster': ['Posters', 'Prints', 'Art & Collectibles']}

def ok(r, w):
    if r.status_code >= 300: raise RuntimeError(f"{w} {r.status_code}: {r.text[:400]}")
    return r

def kind(key): return 'orn' if key.endswith('orn') else 'mug' if key.endswith('mug') else 'poster'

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

# digital calendar
mk = 'photo_calendar_2027'
if (not only or 'calendar' in only) and mk not in d.get('merch_done', {}):
    try:
        pdf = BASE + '/out/London-at-Christmas-2027-Calendar.pdf'
        form = {'quantity': 999, 'title': 'London at Christmas 2027 Printable Calendar - A4 landscape, UK bank holidays, instant download',
                'description': "A 2027 wall calendar filled with our own photos of London at Christmas: the Covent Garden tree, Regent Street lights, Chinatown lanterns and more.\n\n"
                               "WHAT YOU GET\n- 1 PDF: a cover + 12 month pages, A4 landscape (also prints fine on US Letter)\n- Weeks start on Monday, UK bank holidays marked\n- Print at home or at a print shop as many times as you like\n\n"
                               "This is a digital download - nothing is posted to you." + SHOT,
                'price': 3.99, 'who_made': 'i_did', 'when_made': 'made_to_order', 'taxonomy_id': app.find_taxonomy(d, ['Calendars & Planners', 'Calendars', 'Paper']),
                'is_supply': 'false', 'type': 'download',
                'tags': ','.join(['2027 calendar', 'printable calendar', 'london calendar', 'christmas calendar', 'uk calendar', 'a4 calendar', 'wall calendar 2027', 'photo calendar', 'london gift', 'digital download', 'bank holidays', 'monday start', 'london photos'])}
        if d.get('rp'): form['return_policy_id'] = d['rp']
        lid = ok(app.call(d, 'POST', f'/shops/{shop}/listings', data=form), 'create').json()['listing_id']
        for rank, n in enumerate([0, 1, 2, 12], 1):
            im = Image.open(f'{BASE}/out/cal_{n:02d}.jpg'); im.thumbnail((2000, 2000)); b = io.BytesIO(); im.save(b, 'JPEG', quality=88)
            ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (f'cal{rank}.jpg', io.BytesIO(b.getvalue()), 'image/jpeg')}, data={'rank': rank}), 'image')
        with open(pdf, 'rb') as f:
            ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/files', files={'file': ('London-at-Christmas-2027-Calendar.pdf', f, 'application/pdf')},
                        data={'name': 'London-at-Christmas-2027-Calendar.pdf'}), 'file')
        ok(app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active'}), 'publish')
        d = app.load(); d.setdefault('merch_done', {})[mk] = lid; app.save(d); print('OK calendar', lid, flush=True)
    except Exception as e:
        print('ERR calendar', e, flush=True)
d = app.load()
print('RESULT', json.dumps({kk: v for kk, v in d.get('merch_done', {}).items() if kk.startswith('photo_')}))
