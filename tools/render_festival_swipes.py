#!/usr/bin/env python3
"""Render festival swipe photo sets (5 x 1080x1920 JPGs) plus a slideshow video of each set
(720x1280, music bed from festival_art.py) for TikTok, where photo posts without sound get little reach.
Usage: python3 render_festival_swipes.py OUTDIR [set ...]   sets: lny val ram (default all)
Output: OUTDIR/<set>_1.jpg … <set>_5.jpg and OUTDIR/<set>_swipe.mp4"""
import os, sys, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import festival_art as fa
from render_festival_names import ensure, FONT, FFMPEG, CACHE

SETS = {
    'lny': dict(bg='lny', panel=(96, 6, 14, 225), accent=(255, 214, 90), slides=[
        ('LUNAR NEW YEAR · 6 FEB 2027', '5 Lunar New Year traditions', 'Save this before 6 February'),
        ('1 · RED ENVELOPES', 'Lucky money in red', 'Red envelopes of money are given for good luck, usually by elders and married couples to children and younger family.'),
        ('2 · CLEAN BEFORE, NOT ON', 'Sweep out the old year', "Homes are cleaned before New Year. Many people don't sweep on the day itself, so the good luck stays in."),
        ('3 · FOOD WITH MEANING', 'Dumplings & long noodles', 'Dumplings are shaped like old gold ingots for wealth. Long noodles stand for a long life, so don\'t cut them.'),
        ('4 · SAY IT', 'Xin nian kuai le!', '"Happy New Year" in Mandarin. Comment your name for your own Lunar New Year greeting video.\nxmas-world.com/festivals'),
    ]),
    'val': dict(bg='val', panel=(110, 8, 40, 225), accent=(255, 205, 220), slides=[
        ("VALENTINE'S · 14 FEB 2027", "5 Valentine's ideas that aren't just roses", 'Save this for February'),
        ('1 · WRITE IT DOWN', 'A real letter', "Say one thing you've never said out loud. It costs nothing and gets kept for years."),
        ('2 · COOK THEIR FAVOURITE', 'A childhood dish', 'Ask their family for the recipe of the dish they grew up loving.'),
        ('3 · YOUR SONGS', 'Make a playlist', 'The song from your first date, your first trip, your first argument you laughed about.'),
        ('4 · PUT BOTH NAMES ON IT', 'Personalised gifts', "Comment your name for a free Valentine's name video.\nGift ideas at xmas-world.com/festivals"),
    ]),
    'ram': dict(bg='ramadan', panel=(10, 26, 60, 225), accent=(250, 222, 150), slides=[
        ('RAMADAN · FROM 7–8 FEB 2027', 'Ramadan: 5 kind things to know', 'Dates depend on the moon sighting'),
        ('1 · SUHOOR', 'The meal before dawn', 'Fasting runs from dawn to sunset, so the day starts with an early meal before first light.'),
        ('2 · IFTAR', 'Opening the fast at sunset', 'The fast is often opened with dates and water, then a meal shared with family and friends.'),
        ('3 · GIVING', 'Charity and kindness', 'Giving to those in need is a big part of the month, including a gift of charity before Eid prayers.'),
        ('4 · EID AL-FITR · ~9 MAR', 'Eid Mubarak!', 'Greet friends with "Ramadan Mubarak" now and "Eid Mubarak" at the end. Comment your name for your Eid greeting video.\nxmas-world.com/festivals'),
    ]),
}

def F(s): return ImageFont.truetype(FONT, s)

def wrap(text, font, width):
    out = []
    for para in text.split('\n'):
        line = ''
        for w in para.split():
            t = (line + ' ' + w).strip()
            if font.getlength(t) <= width: line = t
            else: out.append(line); line = w
        out.append(line)
    return out

def slide(cfg, i, tag, title, body):
    W, H = 1080, 1920
    im = fa.draw_bg(cfg['bg'], 1.3 + i * 0.9, W, H).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    ft, fb = F(74 if i == 0 else 66), F(42)
    tl = wrap(title, ft, 880); bl = wrap(body, fb, 860)
    h = 80 + len(tl) * 92 + 40 + len(bl) * 60 + 70
    top = 780 - h // 2 + 120
    d.rounded_rectangle((70, top, 1010, top + h), 40, fill=cfg['panel'], outline=cfg['accent'] + (255,), width=5)
    ftag = F(32); w = ftag.getlength(tag)
    d.rounded_rectangle((540 - w/2 - 26, top - 30, 540 + w/2 + 26, top + 30), 24, fill=cfg['accent'] + (255,))
    d.text((540, top), tag, font=ftag, fill=cfg['panel'][:3], anchor='mm')
    y = top + 80
    for l in tl:
        d.text((540, y + 46), l, font=ft, fill='white', anchor='mm'); y += 92
    y += 40
    for l in bl:
        d.text((540, y + 30), l, font=fb, fill=cfg['accent'], anchor='mm'); y += 60
    d.text((540, 1800), 'XMAS-WORLD.COM', font=F(40), fill=cfg['accent'], anchor='mm')
    d.text((540, 1850), f'{i + 1}/5  ·  swipe', font=F(28), fill=(255, 255, 255, 200), anchor='mm')
    im.alpha_composite(ov)
    return im.convert('RGB')

def render(key, outdir):
    cfg = SETS[key]; paths = []
    for i, s in enumerate(cfg['slides']):
        p = os.path.join(outdir, f'{key}_{i + 1}.jpg'); slide(cfg, i, *s).save(p, quality=88); paths.append(p)
    per = 3.2; dur = per * 5
    wav = os.path.join(CACHE, f'swipe_{key}.wav')
    a = (fa.music(cfg['bg'], dur) * 32767).astype(np.int16)
    with wave.open(wav, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(fa.SR); w.writeframes(a.tobytes())
    args = [FFMPEG, '-y', '-loglevel', 'error']
    for p in paths: args += ['-loop', '1', '-t', str(per + 0.5), '-i', p]
    args += ['-i', wav]
    fc = ''.join(f'[{i}:v]scale=720:1280,setsar=1,fps=30,format=yuv420p[s{i}];' for i in range(5))
    last = 's0'
    for i in range(1, 5):
        fc += f'[{last}][s{i}]xfade=transition=slideleft:duration=0.5:offset={per * i:.2f}[x{i}];'; last = f'x{i}'
    out = os.path.join(outdir, f'{key}_swipe.mp4')
    args += ['-filter_complex', fc.rstrip(';'), '-map', f'[{last}]', '-map', '5:a', '-t', str(dur), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21',
             '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out]
    subprocess.run(args, check=True)
    return paths + [out]

if __name__ == '__main__':
    ensure(); outdir = sys.argv[1]; os.makedirs(outdir, exist_ok=True)
    for k in (sys.argv[2:] or list(SETS)):
        for p in render(k, outdir): print(p)
