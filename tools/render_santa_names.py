#!/usr/bin/env python3
"""Render "Santa says your name" videos.
Usage: python3 render_santa_names.py OUTDIR NAME [NAME ...]
Needs: Pillow, ffmpeg, Poppins-Bold.ttf at FONT, source clip at SRC (downloaded if missing)."""
import os, sys, subprocess, urllib.request
from PIL import Image, ImageDraw, ImageFont
RAW = 'https://raw.githubusercontent.com/47tretawn-design/xmas-world/main/social/santareply_josh.mp4'
SRC = '/opt/santa/santareply_josh.mp4'
FONT = '/opt/santa/Poppins-Bold.ttf'
FONT_URL = 'https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-Bold.ttf'
FFMPEG = '/usr/local/bin/ffmpeg' if os.path.exists('/usr/local/bin/ffmpeg') else 'ffmpeg'

def ensure():
    os.makedirs('/opt/santa', exist_ok=True)
    if not os.path.exists(SRC): urllib.request.urlretrieve(RAW, SRC)
    if not os.path.exists(FONT): urllib.request.urlretrieve(FONT_URL, FONT)

def F(s): return ImageFont.truetype(FONT, s)

def card(big, bottom, path):
    im = Image.new('RGBA', (720, 1280), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((36, 170, 684, 340), 28, fill=(18, 24, 20, 255), outline=(230, 190, 90, 255), width=4)
    d.text((360, 212), "Merry Christmas,", font=F(34), fill='white', anchor='mm')
    s = 84
    while F(s).getlength(big) > 600: s -= 4
    d.text((360, 284), big, font=F(s), fill=(245, 200, 80), anchor='mm')
    tag = "SANTA'S NAME OF THE DAY"; w = F(22).getlength(tag)
    d.rounded_rectangle((360 - w/2 - 16, 150, 360 + w/2 + 16, 184), 14, fill=(190, 30, 45, 255))
    d.text((360, 167), tag, font=F(22), fill='white', anchor='mm')
    d.rounded_rectangle((44, 1036, 676, 1200), 26, fill=(18, 24, 20, 250))
    ys = (1118,) if len(bottom) == 1 else (1085, 1150)
    for y, t in zip(ys, bottom):
        w = F(40).getlength(t)
        d.rounded_rectangle((360 - w/2 - 22, y - 30, 360 + w/2 + 22, y + 30), 14, fill=(190, 30, 45, 255))
        d.text((360, y), t, font=F(40), fill='white', anchor='mm')
    im.save(path)

def make(name, outdir):
    clean = ''.join(c for c in name.strip() if c.isalpha() or c in " -'")[:20].strip()
    if not clean: return None
    key = clean.lower().replace(' ', '_')
    a, b = f'/tmp/sn_{key}_a.png', f'/tmp/sn_{key}_b.png'
    card('? ? ?', ['Is it YOUR name?'], a)
    card(clean.upper() + '!', ['Is YOUR name next?', 'Follow + comment your name'], b)
    out = os.path.join(outdir, f'santaname_{key}.mp4')
    subprocess.run([FFMPEG, '-y', '-loglevel', 'error', '-i', SRC, '-i', a, '-i', b, '-f', 'lavfi', '-t', '1.2', '-i', 'sine=f=1568:d=1.2',
        '-filter_complex', "[0:v][1:v]overlay=0:0:enable='lt(t,2.4)'[v1];[v1][2:v]overlay=0:0:enable='gte(t,2.4)',format=yuv420p[v];"
        "[0:a]volume=enable='between(t,2.36,3.0)':volume=0.04[va];[3:a]volume=0.12,afade=t=out:st=0.05:d=1.1,adelay=2400|2400[bell];[va][bell]amix=inputs=2:normalize=0[aout]",
        '-map', '[v]', '-map', '[aout]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-threads', '2', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
    return out

if __name__ == '__main__':
    ensure(); outdir = sys.argv[1]; os.makedirs(outdir, exist_ok=True)
    for n in sys.argv[2:]:
        p = make(n, outdir)
        if p: print(p)
