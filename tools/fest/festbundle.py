"""Festival card bundles (5 / 10 / 20 personalised printable cards + a FREE song download). 9 Dec 2026.
Slug: fbundle_<fest>_<n>  (fest = valentine | lunar | eid | mothers).
Buyer personalisation: names separated by commas, then the language, e.g. "Aisha, Omar, Zainab - Arabic".
make(slug, text) -> ZIP with one PDF per name + "FREE song - <title>.pdf" (download link to the full track in the Ample bucket).
Used by orders.py (draw) so the twice-daily order task emails the ZIP like any other card."""
import os, re, json, zipfile
from PIL import Image, ImageDraw, ImageFont
HERE = '/srv/etsylister'
F = HERE + '/fonts/'
# card slugs available per festival (theme_lang); the first is the default
CARDS = {
    'valentine': ['valentine_en', 'valentine_es', 'valentine_fr', 'valentine_de'],
    'lunar': ['lunar_en', 'lunar_zh', 'seollal_ko'],
    'eid': ['eid_en', 'eid_ar', 'eid_ur', 'ramadan_en', 'ramadan_ar', 'ramadan_ur'],
    'mothers': ['mothers_en', 'mothers_hi', 'mothers_es', 'mothers_ar', 'mothers_ur', 'mothers_yo', 'mothers_pt', 'mothers_gu'],
}
LANGWORDS = {'english': 'en', 'spanish': 'es', 'espanol': 'es', 'español': 'es', 'french': 'fr', 'german': 'de', 'chinese': 'zh',
             'mandarin': 'zh', 'korean': 'ko', 'arabic': 'ar', 'urdu': 'ur', 'hindi': 'hi', 'yoruba': 'yo', 'portuguese': 'pt',
             'brazilian': 'pt', 'gujarati': 'gu'}
FESTNAME = {'valentine': "Valentine's", 'lunar': 'Lunar New Year', 'eid': 'Eid', 'mothers': "Mother's Day"}

def songs():
    try:
        return json.load(open(HERE + '/fest_songs.json'))  # {"key": {"title":..., "url":...}}
    except Exception:
        return {}

def song_key(fest, lang):
    if fest == 'lunar': return 'lunar'
    if lang in ('es', 'pt'): return 'latin'
    if lang in ('yo', 'ig', 'ha', 'pcm'): return 'afro'
    if lang in ('hi', 'gu', 'pa', 'ur'): return 'bollywood'
    if fest == 'valentine': return 'valentine'
    if fest == 'eid': return 'drums'
    return 'feelgood'

def parse(fest, text, n):
    text = (text or '').strip()
    lang = 'en'; body = text
    m = re.search(r'[-–—:|(]\s*([A-Za-zñ]+)\)?\s*$', text)
    if m and m.group(1).lower() in LANGWORDS:
        lang = LANGWORDS[m.group(1).lower()]; body = text[:m.start()]
    else:
        for w, c in LANGWORDS.items():
            if re.search(r'\b' + w + r'\b', text, re.I):
                lang = c; body = re.sub(r'\b' + w + r'\b', '', text, flags=re.I); break
    body = re.sub(r'\b(ramadan|eid|design|cards?|language)\b', '', body, flags=re.I)
    ST = ' .-\u2013\u2014:|()'
    names = [x.strip(ST) for x in re.split(r'[,;\n/]|\band\b|&', body) if x.strip(ST)][:n]
    theme = 'ramadan' if (fest == 'eid' and re.search(r'ramadan', text, re.I)) else ('seollal' if (fest == 'lunar' and lang == 'ko') else fest)
    slug = f'{theme}_{lang}'
    if slug not in CARDS[fest]:
        slug = f'{theme}_en' if f'{theme}_en' in CARDS[fest] else CARDS[fest][0]
    return names, slug, lang

def song_pdf(fest, lang, out):
    s = songs().get(song_key(fest, lang)) or songs().get('feelgood') or {}
    W, H = 1240, 1754
    im = Image.new('RGB', (W, H), (252, 247, 238)); d = ImageDraw.Draw(im)
    big = ImageFont.truetype(F + 'Poppins-Bold.ttf', 64); mid = ImageFont.truetype(F + 'Poppins-Bold.ttf', 40); sm = ImageFont.truetype(F + 'DejaVuSerif-Bold.ttf', 30)
    d.text((W / 2, 260), 'Your FREE song 🎵'.replace(' 🎵', ''), font=big, fill=(170, 22, 36), anchor='mm')
    d.text((W / 2, 380), f'A thank-you for your {FESTNAME[fest]} cards', font=mid, fill=(60, 60, 60), anchor='mm')
    d.text((W / 2, 520), s.get('title', 'Xmas-world song'), font=big, fill=(22, 84, 58), anchor='mm')
    d.text((W / 2, 660), 'Download the full track (MP3) here:', font=mid, fill=(60, 60, 60), anchor='mm')
    url = s.get('url', 'https://www.xmas-world.com/music.html')
    y = 760
    for i in range(0, len(url), 52):
        d.text((W / 2, y), url[i:i + 52], font=sm, fill=(20, 60, 160), anchor='mm'); y += 50
    d.text((W / 2, 1150), 'Music made by Xmas-world (made with AI). For personal use.', font=sm, fill=(90, 90, 90), anchor='mm')
    d.text((W / 2, 1220), 'More songs and cards in your language: xmas-world.com', font=sm, fill=(90, 90, 90), anchor='mm')
    im.save(out, 'PDF', resolution=150)
    # make the URL clickable too
    try:
        from pypdf import PdfReader, PdfWriter
        from pypdf.annotations import Link
        r = PdfReader(out); w = PdfWriter(); w.append(r)
        w.add_annotation(page_number=0, annotation=Link(rect=(40, 400, 555, 480), url=url))
        w.write(out)
    except Exception:
        pass
    return out

def make(slug, text, tx=None):
    import orders  # draw() for single cards
    _, fest, n = slug.split('_'); n = int(n)
    names, card, lang = parse(fest, text, n)
    if not names: return None
    safe0 = re.sub(r'[^A-Za-z0-9]+', '-', names[0]).strip('-')[:20] or 'names'
    out = os.path.join(HERE, 'orders', f'{slug}_{safe0}.zip')
    with zipfile.ZipFile(out, 'w') as z:
        for i, nm in enumerate(names, 1):
            p = orders.draw(card, nm)
            safe = re.sub(r'[^A-Za-z0-9]+', '-', nm).strip('-')[:30] or f'card{i}'
            z.write(p, f'{i:02d} {FESTNAME[fest]} card - {safe}.pdf')
        sp = song_pdf(fest, lang, os.path.join(HERE, 'orders', f'{slug}_{safe0}_song.pdf'))
        z.write(sp, 'FREE song download.pdf')
    return out

if __name__ == '__main__':
    import sys
    print(parse(sys.argv[1], sys.argv[2], 20))
