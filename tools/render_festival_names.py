#!/usr/bin/env python3
"""Render festival name-greeting videos ("Eid Mubarak, AISHA!"), 720x1280, ~8 s.
Usage: python3 render_festival_names.py FEST OUTDIR NAME [NAME ...]
FEST: eid | ramadan | val | lny | reyes. Output: OUTDIR/<prefix>_<name>.mp4 (eidname / ramname / valname / lnyname / reyesname).
Same pattern as render_santa_names.py: an animated background (festival_art.py, drawn in code,
synthesised music) with "? ? ?" until 2.4 s, then a chime and the name reveal.
Needs: Pillow, numpy, ffmpeg, Poppins-Bold.ttf (downloaded if missing)."""
import os, sys, subprocess, urllib.request, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import festival_art as fa

CACHE = os.environ.get('FEST_CACHE', '/tmp/festival_cache')
FONT = os.path.join(CACHE, 'Poppins-Bold.ttf')
FONT_URL = 'https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-Bold.ttf'
FFMPEG = '/usr/local/bin/ffmpeg' if os.path.exists('/usr/local/bin/ffmpeg') else 'ffmpeg'
DUR, FPS, W, H, REVEAL = 8.0, 30, 720, 1280, 2.4

STYLE = {
    'eid': dict(prefix='eidname', greet='Eid Mubarak,', panel=(10, 26, 60, 235), line=(232, 190, 92), name=(250, 222, 150), pill=(196, 146, 52), tag='EID NAME OF THE DAY'),
    'val': dict(prefix='valname', greet="Happy Valentine's,", panel=(110, 8, 40, 235), line=(255, 205, 220), name=(255, 255, 255), pill=(225, 30, 80), tag='VALENTINE NAME OF THE DAY'),
    'ramadan': dict(prefix='ramname', greet='Ramadan Mubarak,', panel=(8, 22, 58, 235), line=(232, 190, 92), name=(250, 222, 150), pill=(30, 110, 120), tag='RAMADAN NAME OF THE DAY'),
    'reyes': dict(prefix='reyesname', greet='¡Felices Reyes,', panel=(40, 12, 80, 235), line=(255, 214, 100), name=(255, 226, 130), pill=(150, 40, 170), tag='NOMBRE DEL DÍA', q='¿Es TU nombre?', nxt=['¿El tuyo es el siguiente?', 'Escribe tu nombre abajo']),
    'lny': dict(prefix='lnyname', greet='Happy Lunar New Year,', panel=(96, 6, 14, 235), line=(245, 196, 70), name=(255, 214, 90), pill=(200, 20, 30), tag='LUCKY NAME OF THE DAY'),
}

def ensure():
    os.makedirs(CACHE, exist_ok=True)
    if not os.path.exists(FONT): urllib.request.urlretrieve(FONT_URL, FONT)

def F(s): return ImageFont.truetype(FONT, s)

def background(fest):
    out = os.path.join(CACHE, f'bg_{fest}.mp4')
    if os.path.exists(out): return out
    wav = os.path.join(CACHE, f'music_{fest}.wav')
    a = (fa.music(fest, DUR) * 32767).astype(np.int16)
    with wave.open(wav, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(fa.SR); w.writeframes(a.tobytes())
    p = subprocess.Popen([FFMPEG, '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(fa.draw_bg(fest, i / FPS, W, H).tobytes())
    p.stdin.close(); p.wait()
    return out

def card(st, big, bottom, path):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    top, bot = 500, 760
    d.rounded_rectangle((40, top, 680, bot), 30, fill=st['panel'], outline=st['line'] + (255,), width=4)
    gs = 44
    while F(gs).getlength(st['greet']) > 560: gs -= 2
    d.text((360, top + 70), st['greet'], font=F(gs), fill='white', anchor='mm')
    s = 96
    while F(s).getlength(big) > 590: s -= 4
    d.text((360, top + 175), big, font=F(s), fill=st['name'], anchor='mm')
    tag = st['tag']; w = F(22).getlength(tag)
    d.rounded_rectangle((360 - w/2 - 18, top - 20, 360 + w/2 + 18, top + 18), 16, fill=st['pill'] + (255,))
    d.text((360, top - 1), tag, font=F(22), fill='white', anchor='mm')
    d.rounded_rectangle((44, 1010, 676, 1176), 26, fill=st['panel'])
    ys = (1093,) if len(bottom) == 1 else (1058, 1128)
    for y, t in zip(ys, bottom):
        fs = 38
        while F(fs).getlength(t) > 560: fs -= 2
        w = F(fs).getlength(t)
        d.rounded_rectangle((360 - w/2 - 22, y - 30, 360 + w/2 + 22, y + 30), 14, fill=st['pill'] + (255,))
        d.text((360, y), t, font=F(fs), fill='white', anchor='mm')
    t = 'xmas-world.com/festivals'
    d.text((360, 1222), t, font=F(24), fill=(255, 255, 255, 230), anchor='mm')
    im.save(path)

def make(fest, name, outdir):
    st = STYLE[fest]
    clean = ''.join(c for c in name.strip() if c.isalpha() or c in " -'")[:20].strip()
    if not clean: return None
    key = clean.lower().replace(' ', '_')
    a, b = os.path.join(CACHE, f'{fest}_{key}_a.png'), os.path.join(CACHE, f'{fest}_{key}_b.png')
    card(st, '? ? ?', [st.get('q', 'Is it YOUR name?')], a)
    card(st, clean.upper() + '!', st.get('nxt', ['Is YOUR name next?', 'Comment your name below']), b)
    out = os.path.join(outdir, f"{st['prefix']}_{key}.mp4")
    subprocess.run([FFMPEG, '-y', '-loglevel', 'error', '-i', background(fest), '-i', a, '-i', b, '-f', 'lavfi', '-t', '1.6', '-i', 'sine=f=1568:d=1.6',
        '-filter_complex', f"[0:v][1:v]overlay=0:0:enable='lt(t,{REVEAL})'[v1];[v1][2:v]overlay=0:0:enable='gte(t,{REVEAL})',format=yuv420p[v];"
        f"[3:a]volume=0.10,afade=t=out:st=0.05:d=1.5,adelay={int(REVEAL*1000)}|{int(REVEAL*1000)}[bell];[0:a][bell]amix=inputs=2:normalize=0[aout]",
        '-map', '[v]', '-map', '[aout]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
    return out

if __name__ == '__main__':
    ensure(); fest, outdir = sys.argv[1], sys.argv[2]; os.makedirs(outdir, exist_ok=True)
    for n in sys.argv[3:]:
        p = make(fest, n, outdir)
        if p: print(p)
