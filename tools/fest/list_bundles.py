"""Festival card bundles on Etsy: 5 (£7.99) / 10 (£13.99) / 20 (£24.99) personalised printable cards + FREE song,
for Valentine's, Lunar New Year, Eid & Ramadan, Mother's Day. Registers slugs fbundle_<fest>_<n> in data.json 'done'
so orders.py + festbundle.make deliver them automatically. 9 Dec 2026. Usage: list_bundles.py [--dry]"""
import os, sys, json, io, copy, time
HERE = '/srv/etsylister'; os.chdir(HERE); sys.path.insert(0, HERE); sys.path.insert(0, HERE + '/gen')
import app, festbundle as FB, orders
from PIL import Image, ImageDraw, ImageFont
F = HERE + '/fonts/'
PRICES = {5: 7.99, 10: 13.99, 20: 24.99}
META = {
    'valentine': dict(title="Valentine's Card Bundle, {n} Personalised Cards with Names, Any Language, Printable Valentine Cards + Free Song Download",
                      langs='English, Spanish, French or German', ex='Raj, Priya, Sophie - Spanish', samples=['valentine_en', 'valentine_es', 'valentine_fr'],
                      names=['Priya', 'Sofía', 'Chloé'], date="Valentine's Day is Sunday 14 February 2027.",
                      tags=['valentines cards', 'valentine bundle', 'class valentines', 'galentines card', 'valentine printable', 'card bundle']),
    'lunar': dict(title='Lunar New Year Card Bundle, {n} Personalised Cards with Names, Chinese Korean English, Printable + Free Song Download',
                  langs='English, Chinese or Korean', ex='Mei, Wei, Lily - Chinese', samples=['lunar_en', 'lunar_zh', 'seollal_ko'],
                  names=['Lily', 'Mei', 'Min-jun'], date='Lunar New Year (Year of the Goat) is Saturday 6 February 2027.',
                  tags=['lunar new year card', 'chinese new year', 'year of the goat', 'seollal card', 'red envelope', 'card bundle']),
    'eid': dict(title='Eid and Ramadan Card Bundle, {n} Personalised Cards with Names, Arabic Urdu English, Printable + Free Song Download',
                langs='English, Arabic or Urdu (Eid or Ramadan design)', ex='Aisha, Omar, Zainab - Arabic (add the word Ramadan for the Ramadan design)',
                samples=['eid_en', 'eid_ar', 'ramadan_ur'], names=['Aisha', 'Omar', 'Zainab'],
                date='Ramadan is expected to begin around 8 February 2027 and Eid al-Fitr around 9-10 March 2027.',
                tags=['eid cards', 'ramadan cards', 'eid mubarak', 'ramadan mubarak', 'urdu card', 'arabic card']),
    'mothers': dict(title="Mother's Day Card Bundle, {n} Personalised Cards with Names, Hindi Spanish Arabic Yoruba, Printable + Free Song",
                    langs='English, Hindi, Gujarati, Urdu, Arabic, Yoruba, Spanish or Portuguese', ex='Mum, Nani, Grandma - Hindi',
                    samples=['mothers_en', 'mothers_hi', 'mothers_yo'], names=['Mum', 'Maa', 'Mama'],
                    date="Mother's Day 2027: UK and Nigeria 7 March; Arab world 21 March; USA, Canada, India, Australia, Brazil 9 May; Mexico 10 May.",
                    tags=['mothers day card', 'mothers day bundle', 'card for mum', 'grandma card', 'nani card', 'mothering sunday']),
}
COMMON = ['card bundle', 'personalised card', 'printable card', 'name card', 'multi language', 'free song', 'digital card']

def photo(fest, n, out):
    m = META[fest]; Wp = 1600
    img = Image.new('RGB', (Wp, Wp), (250, 246, 240)); d = ImageDraw.Draw(img)
    for k, (slug, nm) in enumerate(zip(m['samples'], m['names'])):
        if slug.endswith('_en'):
            p = orders.cards.make(slug[:-3], nm, '_order')
        else:
            t_, l_, a_, b_, s_ = orders.LANGROW[slug]; p = orders.cards_lang.make(t_, l_, a_, b_, s_, nm)
        im = Image.open(p); w, h = im.size; front = im.crop((w // 2, 0, w, h)); fh = 900; fw = int(fh * front.width / front.height)
        front = front.resize((fw, fh)).rotate((k - 1) * -8, expand=True, fillcolor=(250, 246, 240))
        img.paste(front, (80 + k * 430, 380))
    big = ImageFont.truetype(F + 'Poppins-Bold.ttf', 96); mid = ImageFont.truetype(F + 'Poppins-Bold.ttf', 56)
    d.text((Wp / 2, 110), f'{n} PERSONALISED CARDS', font=big, fill=(170, 22, 36), anchor='mm')
    d.text((Wp / 2, 230), f'Any names · {m["langs"].split(" (")[0]}'[:60], font=mid, fill=(60, 60, 60), anchor='mm')
    d.rounded_rectangle((330, 1390, 1270, 1540), radius=40, fill=(22, 84, 58))
    d.text((Wp / 2, 1465), '+ FREE SONG DOWNLOAD', font=mid, fill=(255, 255, 255), anchor='mm')
    img.save(out, quality=85); return out

def howto_pdf(fest, n, out):
    W, H = 1240, 1754; im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(F + 'Poppins-Bold.ttf', 56); f2 = ImageFont.truetype(F + 'DejaVuSerif-Bold.ttf', 30)
    d.text((W / 2, 200), f'Your {FB.FESTNAME[fest]} card bundle ({n} cards)', font=f1, fill=(170, 22, 36), anchor='mm')
    y = 360
    for line in ['Thank you! Your personalised cards are being made.', 'We email a ZIP with one card per name, plus your FREE song,',
                 'within 24 hours (usually much sooner).', '', 'Print each card on A4 card, choose "Fit to page", fold in half.',
                 'Fits a C5 envelope.', '', 'Questions? Message us on Etsy - xmas-world.com']:
        d.text((W / 2, y), line, font=f2, fill=(50, 50, 50), anchor='mm'); y += 60
    im.save(out, 'PDF', resolution=150); return out

def desc(fest, n):
    m = META[fest]
    return (f"FREE personalised printable cards in your language + a FREE song download!\n\n"
            f"{n} personalised {FB.FESTNAME[fest]} cards, each with its own name, in {m['langs']}. "
            f"Mix any names - family, friends, the whole class or the office.\n\n"
            f"HOW TO ORDER: in the personalisation box type up to {n} names separated by commas, then the language, e.g. {m['ex']}.\n"
            f"We email you a ZIP with one print-ready card per name within 24 hours (usually much sooner), plus a FREE full song download "
            f"from Xmas-world matched to your language (Bollywood for Hindi/Gujarati/Urdu, Latin for Spanish/Portuguese, Afro for Yoruba).\n\n"
            f"Print on A4 card and fold in half. Fits a C5 envelope. This is a DIGITAL product - nothing will be posted.\n\n"
            f"{m['date']} Order early - printables arrive by email, no postage needed.\n\n"
            f"Price per card: £{PRICES[n] / n:.2f} (single cards £1.99).\n\nFrom xmas-world.com - cards, songs and gifts in your language.")

def tags(fest):
    out = []
    for t in META[fest]['tags'] + COMMON:
        t = t[:20].strip()
        if t not in out: out.append(t)
    return out[:13]

d = app.load(); shop = d['shop_id']; done = d.setdefault('done', {})
import list_labels as LL
print('PQ', json.dumps(LL.PQ)[:400])
os.makedirs(HERE + '/work/fbundles', exist_ok=True)
made = []
for fest in META:
    for n in (5, 10, 20):
        slug = f'fbundle_{fest}_{n}'
        if slug in done: print('exists', slug, done[slug]); continue
        title = META[fest]['title'].format(n=n); assert len(title) <= 140, (slug, len(title))
        ph = photo(fest, n, f'{HERE}/work/fbundles/{slug}.jpg'); pdf = howto_pdf(fest, n, f'{HERE}/work/fbundles/{slug}.pdf')
        if '--dry' in sys.argv: print('dry', slug, title); continue
        cmax = 120 if n == 5 else (240 if n == 10 else 480)
        form = {'quantity': 999, 'title': title, 'description': desc(fest, n), 'price': PRICES[n], 'who_made': 'i_did', 'when_made': '2020_2026',
                'taxonomy_id': 1322, 'is_supply': 'false', 'type': 'download', 'tags': ','.join(tags(fest)), 'is_personalizable': 'true',
                'personalization_is_required': 'true', 'personalization_char_count_max': cmax,
                'personalization_instructions': f'Up to {n} names separated by commas, then the language, e.g. {META[fest]["ex"]}'[:256],
                'should_auto_renew': 'false'}
        if d.get('rp'): form['return_policy_id'] = d['rp']
        r = app.call(d, 'POST', f'/shops/{shop}/listings', data=form)
        if r.status_code >= 300: print('ERR create', slug, r.status_code, r.text[:300]); continue
        lid = r.json()['listing_id']; done[slug] = lid; app.save(d)
        with open(ph, 'rb') as fh:
            r = app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/images', files={'image': (f'{slug}.jpg', fh, 'image/jpeg')})
        print('img', r.status_code)
        fn = f'{FB.FESTNAME[fest].replace(chr(39), "").replace(" ", "_")}_card_bundle_how_it_works.pdf'
        with open(pdf, 'rb') as fh:
            r = app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/files', files={'file': (fn, fh, 'application/pdf')}, data={'name': fn})
        print('file', r.status_code, r.text[:150] if r.status_code >= 300 else '')
        pq = copy.deepcopy(LL.PQ)
        def fix(o):
            if isinstance(o, dict):
                for k, v in list(o.items()):
                    if isinstance(v, str) and ('instruction' in k or k in ('question_text', 'instructions')):
                        o[k] = form['personalization_instructions']
                    elif 'max' in k and isinstance(v, int):
                        o[k] = cmax
                    else:
                        fix(v)
            elif isinstance(o, list):
                for x in o: fix(x)
        fix(pq)
        r = app.call(d, 'POST', f'/shops/{shop}/listings/{lid}/personalization', json=pq)
        print('pers', r.status_code, r.text[:200] if r.status_code >= 300 else '')
        r = app.call(d, 'PATCH', f'/shops/{shop}/listings/{lid}', data={'state': 'active'})
        print('publish', slug, lid, r.status_code, r.text[:200] if r.status_code >= 300 else ''); made.append((slug, lid))
        time.sleep(0.5)
print('RESULT', json.dumps({k: v for k, v in done.items() if k.startswith('fbundle_')}))
