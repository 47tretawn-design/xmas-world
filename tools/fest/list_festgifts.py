"""Festival gifts via Printful (auto-fulfilled through merch_pf.order): Mother's Day name mugs in 7 languages (£12.99) and
personalised ceramic ornaments for Valentine's, Lunar New Year and Eid (£13.99). Writes free_bonus.json (free card + song per gift). 9 Dec 2026."""
import sys, json, requests, io, time, boto3, importlib
sys.path.insert(0, '/srv/etsylister'); sys.path.insert(0, '/srv/etsylister/gen'); import app
c = json.load(open('/srv/etsylister/s3.json'))
s3 = boto3.client('s3', endpoint_url=c['endpoint'], aws_access_key_id=c['key'], aws_secret_access_key=c['secret'], region_name='auto', config=boto3.session.Config(s3={'addressing_style': 'path'}))
K = open('/srv/etsylister/printful_token.txt').read().strip(); H = {'Authorization': 'Bearer ' + K, 'X-PF-Store-Id': '19138880'}
ORN = dict(prod=881, var=22782, place='front', pos={'area_width': 954, 'area_height': 954, 'width': 954, 'height': 954, 'top': 0, 'left': 0}, tax=['Ornaments', 'Christmas Ornaments'])
MUG = dict(prod=19, var=1320, place='default', pos={'area_width': 2700, 'area_height': 1050, 'width': 2700, 'height': 1050, 'top': 0, 'left': 0}, tax=['Mugs'])
FREE = "🎁 FREE with this gift: a personalised printable card in your language + a free song download, emailed to you after you order.\n\n"
MUGTXT = "\n\nWhite glossy ceramic mug, 11oz, design printed on both sides. Dishwasher and microwave safe. Printed in the UK/EU/US by our print partner.\n\nMade to order just for you, please allow a few days for printing before dispatch.\n\nFrom xmas-world.com"
ORNTXT = "\n\nRound glossy ceramic ornament (about 7.5 cm) with a gold string for hanging, printed on the front. A keepsake to bring out every year. Printed in the UK/EU/US by our print partner.\n\nMade to order just for you, please allow a few days for printing before dispatch.\n\nFrom xmas-world.com"
MUMDATES = "Mother's Day 2027: UK and Nigeria 7 March; Arab world 21 March; USA, Canada, India, Australia, Brazil 9 May; Mexico 10 May. Order early."
MT = ['mothers day mug', 'mothers day gift', 'gift for mum', 'personalised mug', 'custom name mug', 'mum mug', 'best mum mug']
def mum(lang, lname, phrase, mumword, tagx, sample):
    return dict(key=f'fg_mum_{lang}', ga={'theme': f'mum_{lang}', 'kind': 'mug'}, kind=MUG, samples=[sample], price=12.99, cmax=30,
                title=f"Personalised {lname} Mother's Day Mug, World's Best {mumword} Mug with Name, {phrase}, Gift for {mumword}"[:140],
                desc=FREE + f"A personalised Mother's Day mug in {lname}: \"{phrase}\" with \"World's Best {mumword}\" and your own line underneath (e.g. {sample}).\n\nHOW TO ORDER: type the line exactly as you want it, e.g. {sample}. Up to 30 characters, English letters.\n\n" + MUMDATES + MUGTXT,
                tags=(tagx + MT)[:13], instr=f'Your line under the design, e.g. {sample} (English letters)', card=f'mothers_{lang}', bonus_lang=lang)
P = [
    mum('en', 'English', "World's Best Mum", 'Mum', ['mothering sunday', 'worlds best mum', 'mum birthday gift', 'new mum gift', 'mum coffee mug', 'gift from kids'], 'Love, Ravi & Priya'),
    mum('hi', 'Hindi', 'Duniya ki Sabse Acchi Maa', 'Maa', ['hindi mug', 'gift for maa', 'indian mum gift', 'desi mum mug', 'mothers day india', 'hindi gift'], 'Love, Arjun'),
    mum('es', 'Spanish', 'La Mejor Mama del Mundo', 'Mamá', ['spanish mug', 'dia de las madres', 'regalo mama', 'mejor mama mug', 'mexican mum gift', 'spanish gift'], 'Te quiero, Sofia'),
    mum('ar', 'Arabic', 'Afdal Um fi al-Alam', 'Mama', ['arabic mug', 'gift for mama', 'arabic gift', 'eid al umm', 'muslim mum gift', 'arab mum mug'], 'Love, Omar'),
    mum('ur', 'Urdu', 'Duniya ki Behtareen Maa', 'Ammi', ['urdu mug', 'gift for ammi', 'pakistani gift', 'urdu gift', 'desi mum mug', 'muslim mum gift'], 'Love, Ayesha'),
    mum('yo', 'Yoruba', 'Iya mi, mo nife re', 'Mama', ['yoruba mug', 'nigerian gift', 'naija mum gift', 'yoruba gift', 'african mum mug', 'gift for mama'], 'Love, Tunde'),
    mum('gu', 'Gujarati', 'Duniyani Shreshth Ma', 'Ba', ['gujarati mug', 'gift for ba', 'gujarati gift', 'indian mum gift', 'desi mum mug', 'mummy mug'], 'Love, Kiran'),
    dict(key='fg_val_orn', ga={'theme': 'val', 'kind': 'orn'}, kind=ORN, samples=['Raj & Priya'], price=13.99, cmax=30,
         title="Personalised Valentine's Ornament with Couple Names, Be Mine Heart Keepsake 2027, Valentines Gift for Him or Her, Anniversary",
         desc=FREE + "A personalised Valentine's keepsake: two hearts, \"Be Mine\", your two names and 2027 on a glossy ceramic ornament.\n\nHOW TO ORDER: type your names, e.g. Raj & Priya. Up to 30 characters.\n\nValentine's Day is Sunday 14 February 2027 - order by 4 February for UK delivery." + ORNTXT,
         tags=['valentines gift', 'couple ornament', 'personalised gift', 'gift for her', 'gift for him', 'anniversary gift', 'be mine', 'keepsake ornament', 'valentines 2027', 'couple gift', 'heart ornament', 'custom name gift', 'love keepsake'],
         instr='Your two names, e.g. Raj & Priya', card='valentine_en', bonus_lang='en'),
    dict(key='fg_lny_orn', ga={'theme': 'lny', 'kind': 'orn'}, kind=ORN, samples=['The Chen Family'], price=13.99, cmax=30,
         title='Personalised Lunar New Year Ornament 2027 with Name, Chinese New Year Keepsake, Red Lantern Decoration, Year of the Goat Gift',
         desc=FREE + "A personalised Lunar New Year 2027 keepsake: red lanterns, 新年快乐 (Happy New Year), your name or family name and 2027 on a glossy ceramic ornament.\n\nHOW TO ORDER: type the name, e.g. The Chen Family. Up to 30 characters.\n\nLunar New Year is Saturday 6 February 2027 - order early." + ORNTXT,
         tags=['lunar new year', 'chinese new year', 'year of the goat', 'new year ornament', 'red lantern', 'chinese gift', 'personalised gift', 'family ornament', 'cny 2027', 'keepsake ornament', 'asian gift', 'seollal gift', 'custom name gift'],
         instr='Name or family name, e.g. The Chen Family', card='lunar_en', bonus_lang='zh'),
    dict(key='fg_eid_orn', ga={'theme': 'eid', 'kind': 'orn'}, kind=ORN, samples=['Aisha'], price=13.99, cmax=30,
         title='Personalised Eid Mubarak Ornament 2027 with Name, Eid Keepsake Decoration, Crescent Moon, Eid al-Fitr Gift for Kids and Family',
         desc=FREE + "A personalised Eid keepsake: a golden crescent moon, عيد مبارك (Eid Mubarak), your name and 2027 on a glossy ceramic ornament - lovely for an Eid tree, gift box or bedroom.\n\nHOW TO ORDER: type the name, e.g. Aisha or The Khan Family. Up to 30 characters.\n\nEid al-Fitr is expected around 9-10 March 2027 - order early." + ORNTXT,
         tags=['eid gift', 'eid mubarak', 'eid ornament', 'eid decoration', 'ramadan gift', 'muslim gift', 'islamic gift', 'eid al fitr', 'personalised gift', 'eid for kids', 'crescent moon', 'eid 2027', 'custom name gift'],
         instr='Name, e.g. Aisha or The Khan Family', card='eid_ar', bonus_lang='ar'),
]
d = app.load(); shop = d['shop_id']; md = d.setdefault('merch_done', {}); M = d.setdefault('merch', {})
bonus = {}
def ok(r, w):
    if r.status_code >= 300: raise RuntimeError(f"{w} {r.status_code}: {r.text[:400]}")
    return r
only = sys.argv[1:]  # optional keys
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
        form = {'quantity': 999, 'title': p['title'], 'description': p['desc'], 'price': p['price'], 'who_made': 'i_did', 'when_made': 'made_to_order',
                'taxonomy_id': app.find_taxonomy(d, k['tax']), 'is_supply': 'false', 'type': 'physical', 'tags': ','.join(t[:20] for t in p['tags'][:13]),
                'shipping_profile_id': 321455078615, 'readiness_state_id': 1539295702719, 'is_personalizable': 'true',
                'personalization_is_required': 'true', 'personalization_char_count_max': p['cmax'], 'personalization_instructions': p['instr']}
        if d.get('rp'): form['return_policy_id'] = d['rp']
        lid = ok(app.call(d, 'POST', f'/shops/{shop}/listings', data=form), 'create').json()['listing_id']
        for rank, u in enumerate(imgs[:8], 1):
            b = requests.get(u, timeout=60).content
            ok(app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (f"{p['key']}{rank}.jpg", io.BytesIO(b), 'image/jpeg')}, data={'rank': rank}), 'image')
        ok(app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active'}), 'publish')
        d = app.load(); md = d.setdefault('merch_done', {}); M = d.setdefault('merch', {})
        md[p['key']] = lid; M[str(lid)] = {'kind': p['key'], 'variants': {'one': k['var']}, 'gen': 'festgift', 'gen_args': p['ga'], 'place': k['place'], 'pos': k['pos'], 'price': p['price']}
        app.save(d); print('OK', p['key'], lid, flush=True)
    except Exception as e:
        print('ERR', p['key'], e, flush=True)
d = app.load()
for kk in bonus: bonus[kk]['listing_id'] = d.get('merch_done', {}).get(kk)
# existing festival mugs also get the bonus
for kk, card, lang in (('ramadanmug', 'ramadan_ar', 'ar'), ('goatmug', 'lunar_en', 'zh')):
    if kk in d.get('merch_done', {}): bonus[kk] = {'card': card, 'lang': lang, 'listing_id': d['merch_done'][kk]}
json.dump(bonus, open('/srv/etsylister/free_bonus.json', 'w'), indent=1)
print('RESULT', json.dumps({k: v.get('listing_id') for k, v in bonus.items()}))
