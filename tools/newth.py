import os, sys, json, subprocess, re
sys.path.insert(0, '/tmp')
import sheets
from PIL import Image, ImageDraw, ImageFont, ImageOps
FF = '/usr/local/bin/ffmpeg'
W = '/dev/shm/st2'; os.makedirs(W, exist_ok=True)
old = json.load(open('/tmp/th/meta.json'))
try: prev = json.load(open(W + '/info.json'))
except Exception: prev = {}
old.update({'IMG_' + k: 1 for k in prev})
ks = sorted(k for k in sheets.keys() if k[len(sheets.P):].split('.')[0] not in old)
f = ImageFont.truetype('/opt/santa/Poppins-Bold.ttf', 20)
tiles = []; info = {}
for k in ks:
    name = k[len(sheets.P):]; n, ext = name.rsplit('.', 1); ext = ext.upper(); code = n[4:]
    src = W + '/src.' + ext.lower()
    subprocess.run(['curl', '-sS', '-o', src, sheets.presign('GET', k)], check=True, timeout=900)
    outs = []
    try:
        if ext == 'MOV':
            pr = subprocess.run([FF, '-hide_banner', '-i', src], capture_output=True, text=True).stderr
            h, m, s = re.search(r'Duration: (\d+):(\d+):([\d.]+)', pr).groups(); dur = int(h) * 3600 + int(m) * 60 + float(s)
            for tag, fr in (('a', 0.3), ('b', 0.65)):
                o = f'{W}/{code}{tag}.jpg'
                subprocess.run([FF, '-v', 'error', '-y', '-ss', f'{dur * fr:.2f}', '-i', src, '-frames:v', '1', '-q:v', '2', o], check=True, timeout=120)
                outs.append((code + tag, o))
            info[code] = ['mov', round(dur, 1)]
        else:
            o = f'{W}/{code}p.jpg'
            if ext == 'HEIC':
                subprocess.run([FF, '-v', 'error', '-y', '-i', src, '-q:v', '2', o], check=True, timeout=120)
                im = Image.open(o)
            else:
                im = ImageOps.exif_transpose(Image.open(src)).convert('RGB'); im.save(o, quality=93)
            outs.append((code + 'p', o)); info[code] = [ext.lower(), Image.open(o).size]
    except Exception as e:
        info[code] = ['err', str(e)[:80]]
    for lab, o in outs:
        try:
            t = Image.open(o).convert('RGB'); t.thumbnail((200, 200)); c = Image.new('RGB', (200, 200), 'gray'); c.paste(t, ((200 - t.width) // 2, (200 - t.height) // 2))
            d = ImageDraw.Draw(c); d.rectangle([0, 0, 72, 26], fill='black'); d.text((3, 0), lab, font=f, fill='yellow'); tiles.append(c)
        except Exception: pass
    os.remove(src)
prev.update(info); json.dump(prev, open(W + '/info.json', 'w'))
cols = 10
for i in range(0, len(tiles), 40):
    part = tiles[i:i + 40]; rows = (len(part) + cols - 1) // cols
    S = Image.new('RGB', (cols * 200, rows * 200), 'gray')
    for j, t in enumerate(part): S.paste(t, ((j % cols) * 200, (j // cols) * 200))
    S.save(f'{W}/new{i // 40}.jpg', quality=72)
print(json.dumps(info)); print(len(tiles))
