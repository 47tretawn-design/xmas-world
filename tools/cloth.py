"""Baby bodysuits, pregnancy tees and menopause tees (8 Dec 2026). Printful prints on order (draft order flow in merch_pf.py).
Usage: cloth.py list [key]"""
import sys, io, json, time, requests, boto3
sys.path.insert(0, '/srv/etsylister'); import app
K = open('/srv/etsylister/printful_token.txt').read().strip(); H = {'Authorization': 'Bearer ' + K, 'X-PF-Store-Id': '19138880'}
c = json.load(open('/srv/etsylister/s3.json'))
s3 = boto3.client('s3', endpoint_url=c['endpoint'], aws_access_key_id=c['key'], aws_secret_access_key=c['secret'], region_name='auto',
                  config=boto3.session.Config(s3={'addressing_style': 'path'}))
GH = 'https://raw.githubusercontent.com/47tretawn-design/xmas-world/main/merch/clothes/'
SHIP = 321455078615; READY = 1539295702719
BABY = dict(pid=308, place='front', sizes={'3-6m': 9438, '6-12m': 9439, '12-18m': 9440}, price=16.99,
            tax=['Bodysuits', 'Baby Bodysuits', 'Baby One-Pieces'], kind='babysuit')
TEE = dict(pid=360, place='front', sizes={'S': 10252, 'M': 10253, 'L': 10254, 'XL': 10255, '2XL': 10256, '3XL': 10257}, price=19.99,
           tax=["Women's T-shirts", 'T-shirts', 'Tops & Tees'], kind='womentee')
BD = ("Soft 100% combed cotton baby bodysuit (Bella+Canvas 100B), white, with envelope neck and snap closure for easy changes. "
      "Printed with water-based inks, so it's gentle on baby's skin.\n\nSIZES: 3-6 months, 6-12 months, 12-18 months.\n\n"
      "A lovely baby shower or new baby gift. Made to order and dispatched within a few days.\n\nFrom Xmas-world.com")
TD = ("A soft, relaxed-fit women's T-shirt (Bella+Canvas 6400), white, in 100% airlume combed cotton. "
      "The roomy cut is comfy {who}.\n\nSIZES: S to 3XL. Size up for an extra-relaxed fit.\n\n"
      "Made to order and dispatched within a few days.\n\nFrom Xmas-world.com")
P = {
 'baby-hello-world': (BABY, "Hello World Baby Bodysuit, New Baby Gift, Baby Announcement Outfit, Coming Home Outfit, Baby Shower Gift, Cute Newborn Bodysuit",
   ['hello world baby', 'new baby gift', 'baby bodysuit', 'baby shower gift', 'coming home outfit', 'baby announcement', 'newborn outfit', 'cute baby clothes', 'baby vest', 'first outfit', 'new parents gift', 'baby gift uk', 'baby romper'], BD),
 'baby-little-bundle': (BABY, "Little Bundle of Joy Baby Bodysuit, New Baby Gift, Baby Shower Present, Newborn Outfit, Cute Baby Vest, Gender Neutral Baby Clothes",
   ['bundle of joy', 'new baby gift', 'baby bodysuit', 'baby shower gift', 'newborn outfit', 'baby vest', 'gender neutral baby', 'cute baby clothes', 'baby romper', 'baby gift uk', 'new parents gift', 'first outfit', 'baby one piece'], BD),
 'baby-new-to-the-crew': (BABY, "New to the Crew Baby Bodysuit, Funny New Baby Gift, Baby Shower Present, Newborn Outfit, Sibling Announcement, Cute Baby Vest",
   ['new to the crew', 'new baby gift', 'baby bodysuit', 'funny baby clothes', 'baby shower gift', 'newborn outfit', 'baby vest', 'new sibling', 'baby announcement', 'baby romper', 'baby gift uk', 'new parents gift', 'cute baby outfit'], BD),
 'baby-made-with-love': (BABY, "Made with Love Baby Bodysuit, New Baby Gift, Baby Shower Present, Rainbow Baby Outfit, Newborn Vest, Heart Baby Clothes",
   ['made with love', 'new baby gift', 'baby bodysuit', 'baby shower gift', 'rainbow baby', 'newborn outfit', 'baby vest', 'heart baby clothes', 'baby romper', 'baby gift uk', 'new parents gift', 'cute baby outfit', 'ivf baby gift'], BD),
 'preg-baby-loading': (TEE, "Baby Loading Pregnancy T-Shirt, Pregnancy Announcement Top, Funny Maternity Tee, Bump Shirt, Mum to Be Gift, Baby Shower Top",
   ['baby loading', 'pregnancy shirt', 'pregnancy reveal', 'maternity tee', 'bump shirt', 'mum to be gift', 'baby shower top', 'funny pregnancy', 'expecting mum', 'new mum gift', 'pregnant gift', 'announcement top', 'mama to be'], TD.format(who='over a growing bump and after the baby arrives')),
 'preg-eating-for-two': (TEE, "Eating for Two Pregnancy T-Shirt, Funny Maternity Top, Pregnancy Announcement Tee, Bump Shirt, Mum to Be Gift, Baby Shower Gift",
   ['eating for two', 'pregnancy shirt', 'funny pregnancy', 'maternity tee', 'bump shirt', 'mum to be gift', 'baby shower gift', 'pregnancy reveal', 'expecting mum', 'pregnant gift', 'food lover mum', 'new mum gift', 'announcement top'], TD.format(who='over a growing bump and after the baby arrives')),
 'preg-bump-ahead': (TEE, "Bump Ahead Please Give Way Pregnancy T-Shirt, Funny Maternity Top, Bump Shirt, Pregnancy Gift, Mum to Be Tee, Baby Shower Gift",
   ['bump ahead', 'pregnancy shirt', 'funny maternity', 'maternity tee', 'bump shirt', 'mum to be gift', 'baby shower gift', 'pregnancy gift', 'expecting mum', 'pregnant gift', 'new mum gift', 'baby on board', 'announcement top'], TD.format(who='over a growing bump and after the baby arrives')),
 'preg-mama-to-be': (TEE, "Mama to Be T-Shirt, Pregnancy Announcement Top, Maternity Tee, Baby Shower Outfit, Mum to Be Gift, Expecting Mum Heart Shirt",
   ['mama to be', 'mum to be', 'pregnancy shirt', 'maternity tee', 'baby shower top', 'pregnancy reveal', 'expecting mum', 'mum to be gift', 'bump shirt', 'pregnant gift', 'new mum gift', 'announcement top', 'heart tshirt'], TD.format(who='over a growing bump and after the baby arrives')),
 'meno-not-hot-flashing': (TEE, "I'm Not Hot I'm Flashing Menopause T-Shirt, Funny Menopause Gift, Hot Flush Tee, Perimenopause Top, Gift for Her, Women's Humour",
   ['menopause shirt', 'menopause gift', 'hot flush', 'hot flash shirt', 'perimenopause', 'funny menopause', 'gift for her', 'womens humour', 'fifty birthday', 'menopause humour', 'gift for mum', 'funny tshirt', 'midlife gift'], TD.format(who='on warm days and hot-flush nights')),
 'meno-out-of-office': (TEE, "Out of Office Back After the Menopause T-Shirt, Funny Menopause Gift, Perimenopause Top, Gift for Her, Women's Humour Tee",
   ['menopause shirt', 'menopause gift', 'out of office', 'perimenopause', 'funny menopause', 'gift for her', 'womens humour', 'menopause humour', 'gift for mum', 'funny tshirt', 'midlife gift', 'retirement gift', 'office humour'], TD.format(who='on warm days and hot-flush nights')),
 'meno-pause-and-effect': (TEE, "Pause and Effect Menopause T-Shirt, Funny Menopause Gift, Perimenopause Top, Gift for Her, Clever Women's Humour Tee",
   ['menopause shirt', 'menopause gift', 'pause and effect', 'perimenopause', 'funny menopause', 'gift for her', 'womens humour', 'menopause humour', 'gift for mum', 'funny tshirt', 'midlife gift', 'pun tshirt', 'fifty birthday'], TD.format(who='on warm days and hot-flush nights')),
 'meno-fabulous-flushed': (TEE, "Fabulous Flushed and Fifty T-Shirt, 50th Birthday Gift for Her, Funny Menopause Tee, Hot Flush Shirt, Women's Humour Top",
   ['50th birthday', 'fabulous fifty', 'menopause shirt', 'menopause gift', 'hot flush', 'funny menopause', 'gift for her', 'womens humour', 'fifty birthday', 'gift for mum', 'funny tshirt', 'midlife gift', 'birthday tshirt'], TD.format(who='on warm days and hot-flush nights')),
}

def ok(r, w):
    if r.status_code >= 300: raise RuntimeError(f"{w} {r.status_code}: {r.text[:400]}")
    return r

PF = {}
def printfile(pid, place):
    if pid in PF: return PF[pid]
    r = requests.get(f'https://api.printful.com/mockup-generator/printfiles/{pid}', headers=H, timeout=60).json()['result']
    pfid = next(v['placements'][place] for v in r['variant_printfiles'] if place in v['placements'])
    pf = next(p for p in r['printfiles'] if p['printfile_id'] == pfid)
    PF[pid] = (pf['width'], pf['height']); return PF[pid]

def pos(pid, place):
    aw, ah = printfile(pid, place); w = int(aw * 0.86); h = int(w * 4200 / 3600)
    if h > ah: h = ah; w = int(h * 3600 / 4200)
    return {'area_width': aw, 'area_height': ah, 'width': w, 'height': h, 'top': 0, 'left': (aw - w) // 2}

def mockups(p, url):
    vid = list(p['sizes'].values())[0]
    for _ in range(6):
        r = requests.post(f"https://api.printful.com/mockup-generator/create-task/{p['pid']}", headers=H,
                          json={'variant_ids': [vid], 'format': 'jpg', 'files': [{'placement': p['place'], 'image_url': url, 'position': pos(p['pid'], p['place'])}]}).json()
        if isinstance(r.get('result'), dict): break
        print('wait', str(r)[:150]); sys.stdout.flush(); time.sleep(62)
    tk = r['result']['task_key']
    for _ in range(40):
        time.sleep(6); rr = requests.get('https://api.printful.com/mockup-generator/task', params={'task_key': tk}, headers=H).json()['result']
        if rr['status'] == 'completed':
            return [m['mockup_url'] for m in rr['mockups']] + [x['url'] for m in rr['mockups'] for x in m.get('extra', [])]
        if rr['status'] == 'failed': raise RuntimeError(str(rr)[:400])
    raise RuntimeError('mockup timeout')

def run(only=None):
    d = app.load(); shop = d['shop_id']; md = d.setdefault('merch_done', {}); M = d.setdefault('merch', {})
    for k, (p, title, tags, desc) in P.items():
        if only and k != only: continue
        key = 'cloth_' + k
        if key in md: print('already', k, md[key]); continue
        try:
            png = requests.get(GH + k + '.png', timeout=60).content
            s3.put_object(Bucket=c['bucket'], Key=f'merch/clothes/{k}.png', Body=png, ContentType='image/png')
            url = c['cdn'] + f'/merch/clothes/{k}.png'
            imgs = mockups(p, url)[:6]
            try: tax = app.find_taxonomy(d, p['tax'])
            except Exception: tax = app.find_taxonomy(d, ['T-shirts'])
            form = {'quantity': 999, 'title': title[:140], 'description': desc, 'price': p['price'], 'who_made': 'i_did', 'when_made': 'made_to_order',
                    'taxonomy_id': tax, 'is_supply': 'false', 'type': 'physical', 'tags': ','.join(t for t in tags[:13] if len(t) <= 20),
                    'shipping_profile_id': SHIP, 'readiness_state_id': READY}
            if d.get('rp'): form['return_policy_id'] = d['rp']
            lid = ok(app.call(d, 'POST', f'/shops/{shop}/listings', data=form), 'create').json()['listing_id']
            for rank, u in enumerate(imgs, 1):
                b = requests.get(u, timeout=60).content
                ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (f'{k}{rank}.jpg', io.BytesIO(b), 'image/jpeg')}, data={'rank': rank}), 'image')
            prods = [{'sku': f'{k}-{s}', 'property_values': [{'property_id': 513, 'property_name': 'Size', 'value_ids': [], 'values': [s]}],
                      'offerings': [{'price': p['price'], 'quantity': 999, 'is_enabled': True, 'readiness_state_id': READY}]} for s in p['sizes']]
            ok(app.call(d, 'PUT', f'/listings/{lid}/inventory', json={'products': prods, 'price_on_property': [], 'quantity_on_property': [], 'sku_on_property': [513]}), 'inventory')
            ok(app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active'}), 'publish')
            md[key] = lid
            M[str(lid)] = {'kind': p['kind'], 'variants': p['sizes'], 'file': url, 'place': p['place'], 'pos': pos(p['pid'], p['place']), 'price': p['price']}
            app.save(d); print('OK', k, lid); sys.stdout.flush()
        except Exception as e:
            print('ERR', k, str(e)[:300]); sys.stdout.flush()

if __name__ == '__main__':
    run(sys.argv[2] if len(sys.argv) > 2 else None)
