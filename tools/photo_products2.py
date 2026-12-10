"""Second batch of photo products from Urvesh's 10 Dec 2026 London photos (Soho neon, Chinatown lanterns,
Christmas light arches): mugs, ornaments, A3 posters, kiss-cut stickers via Printful.
Runs on srv_9c211adb with /srv/etsylister/venv/bin/python, next to photo_products.py.
Usage: photo_products2.py files          -> make print files + a QA sheet of them (tmp/qa2.txt, base64)
       photo_products2.py mock [keys..]  -> Printful mockups for the print files, QA sheet of the mockups
       list with list_photo2.py after checking the mockups"""
import sys, os, io, json, base64, requests
sys.path.insert(0, '/srv/etsylister'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import photo_products as pp
from PIL import Image

OUT = pp.OUT; BASE = pp.BASE
STICK = dict(prod=358, var=10164, place='default', pos={'area_width': 1200, 'area_height': 1200, 'width': 1200, 'height': 1200, 'top': 0, 'left': 0})


def poster_spec():
    pf = requests.get('https://api.printful.com/mockup-generator/printfiles/1', headers=pp.H, timeout=60).json()['result']
    pfid = next(v['placements']['default'] for v in pf['variant_printfiles'] if v['variant_id'] == pp.POSTER['var'])
    pw, ph = next((p['width'], p['height']) for p in pf['printfiles'] if p['printfile_id'] == pfid)
    pw, ph = min(pw, ph), max(pw, ph)
    k = dict(pp.POSTER); k['pos'] = {'area_width': pw, 'area_height': ph, 'width': pw, 'height': ph, 'top': 0, 'left': 0}
    return k, pw, ph


def designs():
    P = []
    soho = pp.pop(pp.photo(1364)); print('1364', soho.size)
    m = pp.two_panel(pp.crop(soho, 1.0, 0.5, 0.42, 1.0), bg=(10, 6, 12)); m.save(f'{OUT}/soho_neon_mug.png')
    P.append(('soho_neon_mug', pp.MUG, 12.99, m, 'png'))
    s = pp.crop(soho, 1.0, 0.5, 0.42, 1.0).resize((1200, 1200), Image.LANCZOS); s.save(f'{OUT}/soho_neon_sticker.png')
    P.append(('soho_neon_sticker', STICK, 3.49, s, 'png'))
    K, pw, ph = poster_spec()
    p = pp.crop(soho, pw / ph, 0.5, 0.45, 1.0).resize((pw, ph), Image.LANCZOS); p.save(f'{OUT}/soho_neon_poster.jpg', quality=93)
    P.append(('soho_neon_poster', K, 19.99, p, 'jpg'))
    lan = pp.pop(pp.photo(1349)); print('1349', lan.size)
    p = pp.crop(lan, pw / ph, 0.5, 0.5, 1.0).resize((pw, ph), Image.LANCZOS); p.save(f'{OUT}/ct_lantern_poster.jpg', quality=93)
    P.append(('ct_lantern_poster', K, 19.99, p, 'jpg'))
    lan2 = pp.pop(pp.photo(1350))
    s = pp.crop(lan2, 1.0, 0.5, 0.14, 1.6).resize((1200, 1200), Image.LANCZOS); s.save(f'{OUT}/ct_lantern_sticker.png')
    P.append(('ct_lantern_sticker', STICK, 3.49, s, 'png'))
    xl = pp.pop(pp.photo(1305)); print('1305', xl.size)
    o = pp.crop(xl, 1.0, 0.5, 0.35, 1.0).resize((1800, 1800), Image.LANCZOS); o.save(f'{OUT}/xmas_lights_orn.png')
    P.append(('xmas_lights_orn', pp.ORN, 13.99, o, 'png'))
    m = pp.two_panel(pp.crop(xl, 1.0, 0.5, 0.35, 1.0)); m.save(f'{OUT}/xmas_lights_mug.png')
    P.append(('xmas_lights_mug', pp.MUG, 12.99, m, 'png'))
    arch = pp.pop(pp.photo(1326)); print('1326', arch.size)
    o = pp.crop(arch, 1.0, 0.5, 0.40, 1.0).resize((1800, 1800), Image.LANCZOS); o.save(f'{OUT}/arch_lights_orn.png')
    P.append(('arch_lights_orn', pp.ORN, 13.99, o, 'png'))
    return P


def put_b64(key, path):
    pp.s3.put_object(Bucket=pp.c['bucket'], Key=key, Body=base64.b64encode(open(path, 'rb').read()), ContentType='text/plain')


if __name__ == '__main__':
    step = sys.argv[1]; only = sys.argv[2:]
    P = designs()
    if step == 'files':
        pp.qa_sheet([x[3] for x in P], BASE + '/qa2_files.jpg', w=300)
        put_b64('tmp/qa2.txt', BASE + '/qa2_files.jpg'); print('qa', os.path.getsize(BASE + '/qa2_files.jpg'))
    if step == 'mock':
        dj = BASE + '/designs.json'; res = json.load(open(dj))
        done = []
        for key, k, price, im, ext in P:
            if only and key not in only: continue
            url = pp.upload(f'merch/photo/{key}.{ext}', f'{OUT}/{key}.{ext}', 'image/jpeg' if ext == 'jpg' else 'image/png')
            mk = pp.mockups(k, url)
            res[key] = {'file': url, 'mockups': mk, 'price': price, 'k': {kk: k[kk] for kk in ('prod', 'var', 'place', 'pos')}}
            json.dump(res, open(dj, 'w'), indent=1); done.append(key); print('mock', key, len(mk), flush=True)
        thumbs = [Image.open(io.BytesIO(requests.get(res[kk]['mockups'][0], timeout=60).content)).convert('RGB') for kk in done]
        pp.qa_sheet(thumbs, BASE + '/qa2_mock.jpg', w=300)
        put_b64('tmp/qa2m.txt', BASE + '/qa2_mock.jpg'); print('qa', os.path.getsize(BASE + '/qa2_mock.jpg'))
