"""One-off setup 9 Dec 2026: free festival songs into the Ample bucket (full/fest-<hex>/, never GitHub) -> fest_songs.json,
and orders.py hook so fbundle_* orders are drawn by gen/festbundle.py."""
import json, boto3, zipfile, io, os, secrets, re
c = json.load(open('/srv/etsylister/s3_social.json'))
s3 = boto3.client('s3', endpoint_url=c['endpoint'], aws_access_key_id=c['key'], aws_secret_access_key=c['secret'], region_name='auto', config=boto3.session.Config(s3={'addressing_style': 'path'}))
B = c['bucket']; CDN = c.get('cdn') or 'https://amp-acc-f3a9e2da18fe-xmas-world-social-f7043d43.cdn.ample.computer'
path = '/srv/etsylister/fest_songs.json'
if not os.path.exists(path):
    keys = []
    for p in s3.get_paginator('list_objects_v2').paginate(Bucket=B, Prefix='full/'):
        keys += [o['Key'] for o in p.get('Contents', [])]
    get = lambda k: s3.get_object(Bucket=B, Key=k)['Body'].read()
    def fromzip(prefix, word):
        zk = next(k for k in keys if k.startswith(prefix) and k.endswith('album.zip'))
        z = zipfile.ZipFile(io.BytesIO(get(zk)))
        n = next((x for x in z.namelist() if word.lower() in x.lower() and x.lower().endswith('.mp3')), None)
        print(prefix, word, '->', n, [x for x in z.namelist()][:20])
        return z.read(n) if n else None
    bk = next(k for k in keys if 'valentines_full' in k).rsplit('/', 1)[0]
    patw = next(k for k in keys if k.startswith('full/patw-') and k.endswith('03.mp3')).rsplit('/', 1)[0]
    src = {
        'valentine': ("Valentine's Love Song", get(bk + '/valentines_full.mp3')),
        'lunar': ('Lunar New Year Celebration', get(bk + '/lunar_new_year_full.mp3')),
        'latin': ('Fiesta Latina', get(patw + '/05.mp3')),
        'drums': ('World Drums Party', get(patw + '/03.mp3')),
        'afro': ('Melodic Afro-House', fromzip('full/ibiza-', 'Melodic') or get(patw + '/04.mp3')),
        'bollywood': ('Bollywood Love Song', fromzip('full/nonxmas-', 'Bollywood Love') or get(patw + '/09.mp3')),
        'feelgood': ('Feel-Good Reggae-Pop', fromzip('full/nonxmas-', 'Feel') or get(patw + '/04.mp3')),
    }
    folder = 'full/fest-' + secrets.token_hex(8)
    out = {}
    for k, (title, data) in src.items():
        key = f"{folder}/{re.sub(r'[^A-Za-z0-9]+', '-', title).strip('-')}.mp3"
        s3.put_object(Bucket=B, Key=key, Body=data, ContentType='audio/mpeg')
        out[k] = {'title': title, 'url': f'{CDN}/{key}', 'bytes': len(data)}
    json.dump(out, open(path, 'w'), indent=1)
print(open(path).read())
o = open('/srv/etsylister/orders.py', encoding='utf-8').read()
if 'fbundle_' not in o:
    open('/srv/etsylister/orders.py.bak-fbundle', 'w', encoding='utf-8').write(o)
    o = o.replace('def draw(slug, name, tx=None):\n', 'def draw(slug, name, tx=None):\n    if slug.startswith("fbundle_"):  # festival card bundles + free song, 9 Dec 2026\n        import festbundle\n        return festbundle.make(slug, name, tx)\n', 1)
    open('/srv/etsylister/orders.py', 'w', encoding='utf-8').write(o)
print('orders hook', 'fbundle_' in open('/srv/etsylister/orders.py').read())
