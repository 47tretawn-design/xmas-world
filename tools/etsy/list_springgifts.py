"""SPRING FESTIVAL gifts, 23 Dec 2026 (weekly festivals builder), copied from list_orthgifts.py.
Personalised Printful mugs for St David's Day (1 Mar), St Patrick's Day (17 Mar), Holi (22 Mar), Easter (28 Mar)
plus an Easter ceramic ornament. Auto-fulfilled through merch_pf.order (gen festgift). Sets the shop section,
adds the required name box (personalization_questions) and MERGES free_bonus.json (never overwrites it).
Usage: list_springgifts.py [--sample] [keys...]"""
import sys, json, requests, io, time, boto3, importlib
sys.path.insert(0, '/srv/etsylister'); sys.path.insert(0, '/srv/etsylister/gen'); import app
c = json.load(open('/srv/etsylister/s3.json'))
s3 = boto3.client('s3', endpoint_url=c['endpoint'], aws_access_key_id=c['key'], aws_secret_access_key=c['secret'], region_name='auto', config=boto3.session.Config(s3={'addressing_style': 'path'}))
K = open('/srv/etsylister/printful_token.txt').read().strip(); H = {'Authorization': 'Bearer ' + K, 'X-PF-Store-Id': '19138880'}
ORN = dict(prod=881, var=22782, place='front', pos={'area_width': 954, 'area_height': 954, 'width': 954, 'height': 954, 'top': 0, 'left': 0}, tax=['Ornaments', 'Christmas Ornaments'], section=61864422)
MUG = dict(prod=19, var=1320, place='default', pos={'area_width': 2700, 'area_height': 1050, 'width': 2700, 'height': 1050, 'top': 0, 'left': 0}, tax=['Mugs'], section=61880331)
FREE = "🎁 FREE with this gift: a personalised printable card in your language + a free song download, emailed to you after you order.\n\n"
MUGTXT = "\n\nWhite glossy ceramic mug, 11oz, design printed on both sides. Dishwasher and microwave safe. Printed in the UK/EU/US by our print partner.\n\nMade to order just for you, please allow a few days for printing before dispatch.\n\nFrom xmas-world.com"
ORNTXT = "\n\nRound glossy ceramic ornament (about 7.5 cm) with a gold string for hanging, printed on the front. Lovely on an Easter tree or in an Easter basket, and a keepsake to bring out every year. Printed in the UK/EU/US by our print partner.\n\nMade to order just for you, please allow a few days for printing before dispatch.\n\nFrom xmas-world.com"
ORDER = " Please order at least 10 days before to allow for printing and post (longer outside the UK)."

def item(key, theme, kind, title, body, when, tags, sample, card, lang, price):
    k = ORN if kind == 'orn' else MUG
    assert len(title) <= 140, (key, len(title))
    tags = [t[:20] for t in tags][:13]; assert len(tags) == 13, key
    return dict(key=key, ga={'theme': theme, 'kind': kind}, kind=k, samples=[sample], price=price, cmax=30, title=title,
                desc=FREE + body + f"\n\nHOW TO ORDER: type the name exactly as you want it, e.g. {sample}. Up to 30 characters, English letters.\n\n" + when + ORDER + (ORNTXT if kind == 'orn' else MUGTXT),
                tags=tags, instr=f'Name in English letters, e.g. {sample}', card=card, bonus_lang=lang)

P = [
    item('fg_stpatrick_mug', 'stpatrick', 'mug',
         "Personalised St Patrick's Day Mug with Name, Irish Gift, Shamrock Mug, Lá Fhéile Pádraig Sona Duit, Ireland Gift for Him or Her",
         "A personalised St Patrick's Day mug: a green shamrock, \"Lá Fhéile Pádraig Sona Duit\" (Happy St Patrick's Day in Irish), \"Happy St Patrick's Day\" and your name, printed on both sides.",
         "St Patrick's Day is Wednesday 17 March 2027.",
         ['st patricks day mug', 'st patricks gift', 'irish gift', 'shamrock mug', 'personalised mug', 'custom name mug', 'ireland gift', 'irish mug',
          'paddys day gift', 'lucky irish', 'gift for him', 'gift for her', 'irish name mug'], 'Siobhan', 'stpatrick_en', 'en', 12.99),
    item('fg_stdavid_mug', 'stdavid', 'mug',
         "Personalised St David's Day Mug with Name, Welsh Gift, Daffodil Mug, Dydd Gwyl Dewi Hapus, Wales Gift for Him or Her",
         "A personalised St David's Day mug: a yellow daffodil on Welsh red, \"Dydd Gŵyl Dewi Hapus\" (Happy St David's Day in Welsh), \"Happy St David's Day\" and your name, printed on both sides.",
         "St David's Day is Monday 1 March 2027.",
         ['st davids day gift', 'welsh gift', 'daffodil mug', 'wales gift', 'personalised mug', 'custom name mug', 'welsh mug', 'dydd gwyl dewi',
          'cymru gift', 'gift for him', 'gift for her', 'welsh name mug', 'st davids day mug'], 'Rhys', 'stdavid_cy', 'cy', 12.99),
    item('fg_holi_mug', 'holi', 'mug',
         "Personalised Holi Mug with Name, Happy Holi Gift, Festival of Colours Mug, Holi ki Shubhkamnayein in Hindi, Indian Gift for Family",
         "A personalised Holi mug: bright colour splashes, \"होली की शुभकामनाएँ\" (Happy Holi in Hindi), \"Happy Holi 2027\" and your name, printed on both sides.",
         "Holi is Monday 22 March 2027 (Holika Dahan the evening before).",
         ['holi gift', 'happy holi', 'holi mug', 'festival of colours', 'indian gift', 'hindi mug', 'personalised mug', 'custom name mug',
          'desi gift', 'holi 2027', 'gift for him', 'gift for her', 'family gift'], 'Priya', 'holi_en', 'hi', 12.99),
    item('fg_easter_mug', 'easter', 'mug',
         "Personalised Easter Mug with Name, Happy Easter Gift, Easter Egg Mug, Easter Basket Filler for Kids and Adults 2027",
         "A personalised Easter mug: two painted Easter eggs, \"Happy Easter\", \"Easter 2027\" and your name, printed on both sides. A lasting Easter basket filler instead of more chocolate.",
         "Easter Sunday is 28 March 2027 (Good Friday 26 March).",
         ['easter mug', 'easter gift', 'easter basket gift', 'personalised mug', 'custom name mug', 'easter egg mug', 'kids easter mug', 'happy easter',
          'easter 2027', 'gift for her', 'gift for him', 'spring mug', 'easter present'], 'Olivia', 'easter_en', 'en', 12.99),
    item('fg_easter_orn', 'easter', 'orn',
         "Personalised Easter Ornament 2027 with Name, Easter Tree Decoration, Easter Egg Keepsake, Easter Basket Gift for Kids",
         "A personalised Easter keepsake: two painted Easter eggs, \"Happy Easter\", your name and 2027 on a glossy ceramic ornament.",
         "Easter Sunday is 28 March 2027 (Good Friday 26 March).",
         ['easter ornament', 'easter tree decor', 'easter decoration', 'easter gift', 'name keepsake', 'easter basket gift', 'easter egg',
          'easter keepsake', 'happy easter', 'easter 2027', 'name ornament', 'kids easter gift', 'spring decor'], 'Olivia', 'easter_en', 'en', 13.99),
]

if '--sample' in sys.argv:
    g = importlib.import_module('festgift')
    for p in P:
        print(g.make(p['samples'][0], '_sample', **p['ga']))
    sys.exit()

d = app.load(); shop = d['shop_id']; md = d.setdefault('merch_done', {}); M = d.setdefault('merch', {})
bonus = {}
def ok(r, w):
    if r.status_code >= 300: raise RuntimeError(f"{w} {r.status_code}: {r.text[:400]}")
    return r
only = [a for a in sys.argv[1:] if not a.startswith('--')]
for p in P:
    bonus[p['key']] = {'card': p['card'], 'lang': p['bonus_lang']}
    if only and p['key'] not in only: continue
    if p['key'] in md: print('already', p['key'], md[p['key']]); continue
    try:
        g = importlib.import_module('festgift'); k = p['kind']; imgs = []
        for nm in p['samples']:
            f = g.make(nm, '_sample', **p['ga']); key = 'merch/samples/' + f.split('/')[-1]
            s3.upload_file(f, c['bucket'], key, ExtraArgs={'ContentType': 'image/png'}); url = c['cdn'] + '/' + key
            for _ in range(5):
                r = requests.post(f"https://api.printful.com/mockup-generator/create-task/{k['prod']}", headers=H, json={'variant_ids': [k['var']], 'format': 'jpg', 'files': [{'placement': k['place'], 'image_url': url, 'position': k['pos']}]}).json()
                if isinstance(r.get('result'), dict): break
                print('wait', str(r)[:100], flush=True); time.sleep(62)
            tk = r['result']['task_key']
            for i in range(30):
                time.sleep(6); rr = requests.get('https://api.printful.com/mockup-generator/task', params={'task_key': tk}, headers=H).json()['result']
                if rr['status'] == 'completed':
                    imgs += [m['mockup_url'] for m in rr['mockups']] + [x['url'] for m in rr['mockups'] for x in m.get('extra', [])][:4]; break
            print(p['key'], nm, len(imgs), flush=True)
        if not imgs: raise RuntimeError('no mockups')
        form = {'quantity': 999, 'title': p['title'], 'description': p['desc'], 'price': p['price'], 'who_made': 'i_did', 'when_made': 'made_to_order',
                'taxonomy_id': app.find_taxonomy(d, k['tax']), 'is_supply': 'false', 'type': 'physical', 'tags': ','.join(p['tags']),
                'shipping_profile_id': 321455078615, 'readiness_state_id': 1539295702719, 'is_personalizable': 'true',
                'personalization_is_required': 'true', 'personalization_char_count_max': p['cmax'], 'personalization_instructions': p['instr'],
                'shop_section_id': k['section']}
        if d.get('rp'): form['return_policy_id'] = d['rp']
        lid = ok(app.call(d, 'POST', f'/shops/{shop}/listings', data=form), 'create').json()['listing_id']
        for rank, u in enumerate(imgs[:8], 1):
            b = requests.get(u, timeout=60).content
            ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (f"{p['key']}{rank}.jpg", io.BytesIO(b), 'image/jpeg')}, data={'rank': rank}), 'image')
        Q = {'personalization_questions': [{'question_text': 'Name to print', 'question_type': 'text_input', 'required': True, 'max_allowed_characters': p['cmax'],
             'instructions': f"Type it exactly as you want it printed (English letters, up to {p['cmax']} characters). e.g. {p['samples'][0]}."}]}
        rq = app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/personalization', json=Q); print('pers', rq.status_code, rq.text[:150] if rq.status_code >= 300 else '')
        ok(app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active', 'shop_section_id': k['section']}), 'publish')
        d = app.load(); md = d.setdefault('merch_done', {}); M = d.setdefault('merch', {})
        md[p['key']] = lid; M[str(lid)] = {'kind': p['key'], 'variants': {'one': k['var']}, 'gen': 'festgift', 'gen_args': p['ga'], 'place': k['place'], 'pos': k['pos'], 'price': p['price']}
        app.save(d); print('OK', p['key'], lid, flush=True)
    except Exception as e:
        print('ERR', p['key'], e, flush=True)
d = app.load()
for kk in bonus: bonus[kk]['listing_id'] = d.get('merch_done', {}).get(kk)
_o = json.load(open('/srv/etsylister/free_bonus.json')); _o.update({k: v for k, v in bonus.items() if v.get('listing_id')}); json.dump(_o, open('/srv/etsylister/free_bonus.json', 'w'), indent=1)
print('RESULT', json.dumps({k: v.get('listing_id') for k, v in bonus.items()}))
