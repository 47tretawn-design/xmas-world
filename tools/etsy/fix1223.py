"""23 Dec 2026: name box + 2nd photo for the 9 new festival bundles; 2nd photo for the Easter ornament."""
import sys, io, json, time
sys.path.insert(0, '/srv/etsylister'); sys.path.insert(0, '/srv/etsylister/gen'); import os; os.chdir('/srv/etsylister')
import app, orders
from PIL import Image, ImageDraw, ImageFont
F = '/srv/etsylister/fonts/'
d = app.load(); shop = d['shop_id']; done = d['done']
print('ref', json.dumps(app.call(d, 'GET', '/listings/4636037602/personalization').json())[:400])
B = {'easter': ('Olivia', 'Easter'), 'stpatrick': ('Siobhan', "St Patrick's Day"), 'holi': ('Priya', 'Holi')}
for fest, (nm, fname) in B.items():
    p = orders.cards.make(fest, nm, '_order')
    im = Image.open(p); w, h = im.size; front = im.crop((w // 2, 0, w, h))
    S = Image.new('RGB', (1600, 1600), (250, 246, 240)); dd = ImageDraw.Draw(S)
    fh = 1050; fw = int(fh * front.width / front.height); S.paste(front.resize((fw, fh)), ((1600 - fw) // 2, 330))
    big = ImageFont.truetype(F + 'Poppins-Bold.ttf', 70); mid = ImageFont.truetype(F + 'Poppins-Bold.ttf', 44)
    dd.text((800, 110), 'HOW IT WORKS', font=big, fill=(170, 22, 36), anchor='mm')
    dd.text((800, 210), '1. Type the names  2. ZIP emailed within 24h', font=mid, fill=(60, 60, 60), anchor='mm')
    dd.text((800, 1470), '3. Print on A4 card and fold  +  FREE song', font=mid, fill=(22, 84, 58), anchor='mm')
    buf = io.BytesIO(); S.save(buf, 'JPEG', quality=88); data = buf.getvalue()
    for n in (5, 10, 20):
        lid = done[f'fbundle_{fest}_{n}']
        r = app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (f'{fest}{n}_how.jpg', io.BytesIO(data), 'image/jpeg')}, data={'rank': 2})
        ins = f"Up to {n} names separated by commas, e.g. {nm}, Sam, Grandma"
        Q = {'personalization_questions': [{'question_text': 'Names for your cards', 'question_type': 'text_input', 'required': True,
             'max_allowed_characters': 120 if n == 5 else (240 if n == 10 else 480), 'instructions': ins}]}
        q = app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/personalization', json=Q)
        chk = app.call(d, 'GET', f'/listings/{lid}/personalization').json().get('personalization_questions') or []
        print(fest, n, lid, 'img', r.status_code, 'pers', q.status_code, q.text[:150] if q.status_code >= 300 else '', len(chk)); time.sleep(0.3)
# Easter ornament: add the flat design as photo 2
lid = d['merch_done']['fg_easter_orn']
with open('/srv/etsylister/orders/easterorn_Olivia_sample.png', 'rb') as fh:
    im = Image.open(fh).convert('RGB'); S = Image.new('RGB', (1400, 1400), (255, 255, 255)); S.paste(im.resize((1100, 1100)), (150, 150))
    buf = io.BytesIO(); S.save(buf, 'JPEG', quality=90)
r = app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': ('easter_orn_design.jpg', io.BytesIO(buf.getvalue()), 'image/jpeg')}, data={'rank': 2})
print('orn img', r.status_code)
# verify all new listings
for lid in [4646930670, 4646930766, 4646931334, 4646940115, 4646940677] + [done[f'fbundle_{f}_{n}'] for f in B for n in (5, 10, 20)]:
    j = app.call(d, 'GET', f'/listings/{lid}?includes=Images').json()
    print(lid, j.get('state'), j.get('price', {}).get('amount'), len(j.get('tags', [])), j.get('shop_section_id'), len(j.get('images') or []), j.get('title')[:60])
