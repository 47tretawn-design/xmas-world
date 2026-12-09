#!/usr/bin/env python3
"""Shared festival artwork for Xmas-world festival videos and swipe photos.
Respectful festival visuals only: lanterns, crescent moon, stars, hearts, red envelopes.
No religious figures. Everything is drawn in code (no stock images), so it is free to use.
draw_bg(fest, t, W, H) returns an RGB PIL image of the animated background at time t (seconds).
music(fest, seconds) returns a stereo float32 numpy array at 44.1 kHz (synthesised, royalty-free)."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SR = 44100

def gradient(W, H, top, bottom):
    t = np.linspace(0, 1, H)[:, None]
    a = np.array(top, float); b = np.array(bottom, float)
    rows = (a * (1 - t) + b * t).astype(np.uint8)
    return Image.fromarray(np.repeat(rows[:, None, :], W, axis=1).reshape(H, W, 3), 'RGB')

def glow(W, H, cx, cy, r, col, alpha):
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (alpha,))
    return g.filter(ImageFilter.GaussianBlur(r * 0.6))

# ---------- shapes ----------
def heart(d, cx, cy, s, fill):
    pts = []
    for i in range(60):
        a = 2 * math.pi * i / 60
        x = 16 * math.sin(a) ** 3
        y = 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)
        pts.append((cx + x * s / 16, cy - y * s / 16))
    d.polygon(pts, fill=fill)

def eid_lantern(scale):
    """Arabic-style lantern (fanous) on its own RGBA canvas; hang point at top centre."""
    w, h = int(120 * scale), int(330 * scale)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = scale; cx = w / 2
    gold = (232, 190, 92, 255); dark = (150, 105, 40, 255)
    d.ellipse((cx - 10*s, 0, cx + 10*s, 20*s), outline=gold, width=max(2, int(4*s)))
    d.polygon([(cx, 18*s), (cx - 30*s, 60*s), (cx + 30*s, 60*s)], fill=gold)
    d.rectangle((cx - 38*s, 60*s, cx + 38*s, 72*s), fill=dark)
    body = [(cx - 38*s, 72*s), (cx + 38*s, 72*s), (cx + 52*s, 150*s), (cx + 38*s, 230*s), (cx - 38*s, 230*s), (cx - 52*s, 150*s)]
    d.polygon(body, fill=(255, 196, 90, 255))
    inner = [(cx - 28*s, 84*s), (cx + 28*s, 84*s), (cx + 40*s, 150*s), (cx + 28*s, 218*s), (cx - 28*s, 218*s), (cx - 40*s, 150*s)]
    d.polygon(inner, fill=(255, 236, 170, 255))
    for k in (-1, 0, 1):  # window bars
        d.line((cx + k*18*s, 84*s, cx + k*22*s, 218*s), fill=dark, width=max(2, int(4*s)))
    d.line((cx - 50*s, 150*s, cx + 50*s, 150*s), fill=dark, width=max(2, int(4*s)))
    d.polygon(body, outline=gold, width=max(2, int(5*s)))
    d.rectangle((cx - 38*s, 230*s, cx + 38*s, 242*s), fill=dark)
    d.polygon([(cx - 30*s, 242*s), (cx + 30*s, 242*s), (cx, 290*s)], fill=gold)
    d.ellipse((cx - 7*s, 286*s, cx + 7*s, 300*s), fill=gold)
    return im

def lny_lantern(scale):
    w, h = int(200 * scale), int(330 * scale)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = scale; cx = w / 2
    gold = (245, 196, 70, 255); red = (214, 30, 36, 255); dred = (150, 14, 22, 255)
    d.rectangle((cx - 4*s, 0, cx + 4*s, 30*s), fill=gold)
    d.rounded_rectangle((cx - 40*s, 28*s, cx + 40*s, 48*s), 6*s, fill=gold)
    d.ellipse((cx - 92*s, 40*s, cx + 92*s, 220*s), fill=red)
    for k in (-0.62, -0.3, 0, 0.3, 0.62):  # ribs
        rx = abs(k) * 92 * s
        if k == 0:
            d.line((cx, 42*s, cx, 218*s), fill=dred, width=max(2, int(4*s)))
        else:
            box = (cx - rx if k < 0 else cx - rx, 42*s, cx + rx, 218*s)
            d.arc(box, 90, 270, fill=dred, width=max(2, int(4*s))) if k < 0 else d.arc(box, 270, 90, fill=dred, width=max(2, int(4*s)))
    d.ellipse((cx - 50*s, 80*s, cx + 10*s, 140*s), fill=(255, 90, 80, 90))
    d.rounded_rectangle((cx - 40*s, 212*s, cx + 40*s, 232*s), 6*s, fill=gold)
    for i in range(-4, 5):  # tassel
        d.line((cx + i*3*s, 232*s, cx + i*4*s, 320*s), fill=(232, 40, 40, 255), width=max(1, int(3*s)))
    d.ellipse((cx - 9*s, 228*s, cx + 9*s, 246*s), fill=gold)
    return im

def red_envelope(scale):
    w, h = int(70 * scale), int(100 * scale)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), int(8*scale), fill=(206, 22, 34, 255), outline=(245, 196, 70, 255), width=max(2, int(3*scale)))
    d.polygon([(0, 0), (w - 1, 0), (w / 2, h * 0.34)], fill=(176, 12, 26, 255))
    r = w * 0.16
    d.ellipse((w/2 - r, h*0.34 - r, w/2 + r, h*0.34 + r), fill=(245, 196, 70, 255))
    return im

_cache = {}
def sprite(kind, scale):
    k = (kind, round(scale, 2))
    if k not in _cache:
        _cache[k] = {'eid': eid_lantern, 'lny': lny_lantern, 'env': red_envelope}[kind](scale)
    return _cache[k]

def hang(base, spr, x, y, ang, string_col):
    """Paste sprite hanging from point (x, y) with a swing angle in degrees."""
    d = ImageDraw.Draw(base)
    d.line((x, 0, x, y), fill=string_col, width=2)
    w, h = spr.size
    pad = Image.new('RGBA', (w, h * 2), (0, 0, 0, 0)); pad.paste(spr, (0, h))
    rot = pad.rotate(ang, resample=Image.BICUBIC, center=(w / 2, h))
    base.alpha_composite(rot, (int(x - w / 2), int(y - h)))

# ---------- backgrounds ----------
def draw_bg(fest, t, W=720, H=1280, seed=7):
    rnd = random.Random(seed); k = W / 720
    if fest == 'eid' or fest == 'ramadan':
        im = gradient(W, H, (8, 20, 52), (16, 66, 78)).convert('RGBA'); d = ImageDraw.Draw(im)
        for i in range(140):
            x, y, ph = rnd.uniform(0, W), rnd.uniform(0, H * 0.8), rnd.uniform(0, 6.3)
            b = 0.45 + 0.55 * (0.5 + 0.5 * math.sin(t * 2.2 + ph)); r = rnd.choice((1, 1, 1.5, 2)) * k
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 244, 210, int(255 * b)))
        mx, my, mr = W * 0.76, H * 0.13, 70 * k
        im.alpha_composite(glow(W, H, int(mx), int(my), int(mr * 1.6), (255, 220, 140), 70))
        d = ImageDraw.Draw(im)
        mask = Image.new('L', (W, H), 0); md = ImageDraw.Draw(mask)
        md.ellipse((mx - mr, my - mr, mx + mr, my + mr), fill=255)
        md.ellipse((mx - mr * 0.55, my - mr * 1.08, mx + mr * 1.25, my + mr * 0.72), fill=0)
        im.paste((250, 222, 150, 255), (0, 0), mask)
        d = ImageDraw.Draw(im)
        # star beside the moon
        sx, sy, sr = mx + mr * 0.35, my - mr * 0.05, 14 * k
        pts = [(sx + (sr if j % 2 == 0 else sr * 0.42) * math.sin(j * math.pi / 5), sy - (sr if j % 2 == 0 else sr * 0.42) * math.cos(j * math.pi / 5)) for j in range(10)]
        d.polygon(pts, fill=(250, 222, 150, 255))
        for (x, y, sc, ph) in ((W * 0.14, H * 0.20, 0.9 * k, 0), (W * 0.36, H * 0.12, 0.65 * k, 1.7), (W * 0.58, H * 0.25, 0.55 * k, 3.1)):
            im.alpha_composite(glow(W, H, int(x), int(y + 150 * sc), int(70 * sc), (255, 190, 90), 90))
            hang(im, sprite('eid', sc), x, y, 4 * math.sin(t * 1.3 + ph), (200, 170, 100, 255))
        for i in range(26):  # rising golden bokeh
            x0, sp, ph = rnd.uniform(0, W), rnd.uniform(20, 55) * k, rnd.uniform(0, H)
            y = H - ((t * sp + ph) % (H * 0.7)); x = x0 + 10 * k * math.sin(t + i)
            r = rnd.uniform(2, 5) * k
            d = ImageDraw.Draw(im); d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 210, 120, 120))
        return im.convert('RGB')
    if fest == 'val':
        im = gradient(W, H, (255, 112, 150), (140, 10, 50)).convert('RGBA')
        im.alpha_composite(glow(W, H, W // 2, int(H * 0.45), int(300 * k), (255, 200, 215), 60))
        layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
        for i in range(34):
            x0, sp, ph, s = rnd.uniform(0, W), rnd.uniform(40, 110) * k, rnd.uniform(0, H + 200), rnd.uniform(14, 46) * k
            y = H + 100 - ((t * sp + ph) % (H + 200)); x = x0 + 22 * k * math.sin(t * 1.1 + i)
            col = rnd.choice(((255, 255, 255, 170), (255, 70, 110, 220), (220, 20, 60, 230), (255, 180, 200, 200)))
            heart(d, x, y, s, col)
        for i in range(40):
            x, y, ph = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(0, 6.3)
            b = max(0, math.sin(t * 3 + ph)); r = 2.2 * k
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(220 * b)))
        im.alpha_composite(layer)
        return im.convert('RGB')
    if fest == 'lny':
        im = gradient(W, H, (176, 16, 26), (78, 6, 12)).convert('RGBA')
        im.alpha_composite(glow(W, H, W // 2, int(H * 0.5), int(320 * k), (255, 120, 60), 50))
        for (x, y, sc, ph) in ((W * 0.15, H * 0.13, 0.75 * k, 0), (W * 0.5, H * 0.07, 0.6 * k, 2.0), (W * 0.85, H * 0.15, 0.8 * k, 4.0)):
            im.alpha_composite(glow(W, H, int(x), int(y + 130 * sc), int(110 * sc), (255, 120, 60), 110))
            hang(im, sprite('lny', sc), x, y, 3.5 * math.sin(t * 1.2 + ph), (245, 196, 70, 255))
        for i in range(16):  # falling red envelopes
            x0, sp, ph, sc = rnd.uniform(0, W), rnd.uniform(60, 120) * k, rnd.uniform(0, H + 200), rnd.uniform(0.6, 1.0) * k
            y = -120 + ((t * sp + ph) % (H + 240)); x = x0 + 30 * k * math.sin(t * 0.9 + i)
            spr = sprite('env', sc).rotate(25 * math.sin(t * 1.5 + i), resample=Image.BICUBIC, expand=True)
            im.alpha_composite(spr, (int(x), int(y)))
        d = ImageDraw.Draw(im)
        for i in range(50):
            x, y, ph = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(0, 6.3)
            b = max(0, math.sin(t * 2.6 + ph)); r = 2.4 * k
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 214, 90, int(230 * b)))
        return im.convert('RGB')
    if fest == 'reyes':  # Three Kings: night sky, guiding star, three gold crowns (no figures)
        im = gradient(W, H, (34, 14, 70), (90, 30, 120)).convert('RGBA'); d = ImageDraw.Draw(im)
        for i in range(150):
            x, y, ph = rnd.uniform(0, W), rnd.uniform(0, H * 0.85), rnd.uniform(0, 6.3)
            b = 0.4 + 0.6 * (0.5 + 0.5 * math.sin(t * 2.4 + ph)); r = rnd.choice((1, 1, 1.5, 2.2)) * k
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 240, 200, int(255 * b)))
        sx, sy = W * 0.5, H * 0.14
        im.alpha_composite(glow(W, H, int(sx), int(sy), int(150 * k), (255, 220, 120), 110)); d = ImageDraw.Draw(im)
        sr = (46 + 6 * math.sin(t * 3)) * k
        pts = [(sx + (sr if j % 2 == 0 else sr * 0.4) * math.sin(j * math.pi / 5), sy - (sr if j % 2 == 0 else sr * 0.4) * math.cos(j * math.pi / 5)) for j in range(10)]
        d.polygon(pts, fill=(255, 226, 130, 255))
        for a in range(8):
            ang = a * math.pi / 4 + t * 0.2; L = (90 + 20 * math.sin(t * 2 + a)) * k
            d.line((sx, sy, sx + L * math.cos(ang), sy + L * math.sin(ang)), fill=(255, 226, 130, 120), width=int(3 * k))
        for j, (cx, col) in enumerate(((W * 0.22, (240, 196, 70)), (W * 0.5, (255, 214, 100)), (W * 0.78, (230, 180, 60)))):
            cy = H * 0.9 + 8 * k * math.sin(t * 1.4 + j); s = 70 * k
            d.polygon([(cx - s, cy), (cx - s, cy - s * 0.9), (cx - s * 0.5, cy - s * 0.45), (cx, cy - s * 1.1), (cx + s * 0.5, cy - s * 0.45), (cx + s, cy - s * 0.9), (cx + s, cy)], fill=col + (255,))
            d.rectangle((cx - s, cy - s * 0.12, cx + s, cy + s * 0.12), fill=(200, 140, 40, 255))
            for gx, gc in ((-0.5, (200, 30, 60)), (0, (30, 120, 200)), (0.5, (40, 160, 90))):
                d.ellipse((cx + gx * s - 9 * k, cy - s * 0.42 - 9 * k, cx + gx * s + 9 * k, cy - s * 0.42 + 9 * k), fill=gc + (255,))
        for i in range(24):
            x0, sp, ph = rnd.uniform(0, W), rnd.uniform(20, 50) * k, rnd.uniform(0, H)
            y = H - ((t * sp + ph) % (H * 0.75)); x = x0 + 10 * k * math.sin(t + i); r = rnd.uniform(2, 5) * k
            d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 214, 120, 130))
        return im.convert('RGB')
    raise ValueError(fest)

# ---------- music ----------
def _note(f, dur, kind, vol):
    n = int(SR * dur); t = np.arange(n) / SR
    if kind == 'bell':
        y = (np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*f*2.01*t) + 0.12*np.sin(2*np.pi*f*3.0*t)) * np.exp(-t * 3.2)
    elif kind == 'box':  # music box
        y = (np.sin(2*np.pi*f*t) + 0.25*np.sin(2*np.pi*f*4*t)) * np.exp(-t * 4.5)
    elif kind == 'pluck':  # Karplus-Strong plucked string
        p = int(SR / f); buf = np.random.RandomState(int(f)).uniform(-1, 1, p); y = np.zeros(n)
        for i in range(n):
            y[i] = buf[i % p]; buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    else:  # pad
        y = (np.sin(2*np.pi*f*t) + 0.5*np.sin(2*np.pi*f*1.5*t + 0.3) + 0.3*np.sin(2*np.pi*f*2*t)) * np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 0.8 + 0.01)
    return y * vol

def _place(buf, y, at):
    i = int(at * SR); j = min(len(buf), i + len(y)); buf[i:j] += y[:j - i]

def music(fest, seconds):
    n = int(SR * seconds); L = np.zeros(n); R = np.zeros(n)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    if fest in ('eid', 'ramadan'):  # calm, sparse: soft pad drone and slow chimes
        for at, ch in ((0, (50, 57, 62)), (seconds / 2, (48, 55, 60))):
            for m in ch:
                y = _note(hz(m), seconds / 2 + 0.6, 'pad', 0.05); _place(L, y, at); _place(R, y, at)
        mel = [74, 77, 79, 81, 79, 77, 74, 72]
        for i, m in enumerate(mel):
            y = _note(hz(m), 2.5, 'bell', 0.07); _place(L if i % 2 else R, y, 0.4 + i * seconds / len(mel)); _place(R if i % 2 else L, y * 0.6, 0.42 + i * seconds / len(mel))
    elif fest == 'val':  # music box, I-vi-IV-V in C
        prog = [(60, 64, 67), (57, 60, 64), (53, 57, 60), (55, 59, 62)]
        step = 0.25
        for i in range(int(seconds / step)):
            ch = prog[(i // 8) % 4]; m = ch[[0, 1, 2, 1][i % 4]] + 12 + (12 if (i % 8) >= 4 else 0)
            y = _note(hz(m), 1.4, 'box', 0.09); _place(L, y, i * step); _place(R, y * 0.8, i * step + 0.01)
        for i in range(int(seconds / 2) + 1):
            y = _note(hz(prog[i % 4][0] - 12), 2.2, 'pad', 0.04); _place(L, y, i * 2); _place(R, y, i * 2)
    elif fest == 'lny':  # pentatonic plucked melody with a soft pulse
        scale = [62, 64, 66, 69, 71, 74, 76, 78]
        mel = [0, 2, 3, 4, 3, 2, 3, 5, 4, 3, 2, 1, 2, 3, 0, 0]
        step = 0.3
        for i in range(int(seconds / step)):
            m = scale[mel[i % len(mel)]] + 12
            y = _note(hz(m), 1.2, 'pluck', 0.22); _place(L if i % 2 else R, y, i * step); _place(R if i % 2 else L, y * 0.55, i * step + 0.02)
            if i % 4 == 0:
                b = _note(hz(50), 0.6, 'bell', 0.05); _place(L, b, i * step); _place(R, b, i * step)
    elif fest == 'reyes':  # bright festive bells, Spanish-style I-IV-V in D
        prog = [(62, 66, 69), (67, 71, 74), (69, 73, 76), (62, 66, 69)]
        step = 0.3
        for i in range(int(seconds / step)):
            ch = prog[(i // 6) % 4]; m = ch[[0, 1, 2, 1, 2, 0][i % 6]] + 12
            y = _note(hz(m), 1.6, 'bell', 0.08); _place(L if i % 2 else R, y, i * step); _place(R if i % 2 else L, y * 0.6, i * step + 0.02)
        for i in range(int(seconds / 1.8) + 1):
            y = _note(hz(prog[i % 4][0] - 12), 2.0, 'pad', 0.04); _place(L, y, i * 1.8); _place(R, y, i * 1.8)
    fade = np.minimum(1, np.minimum(np.arange(n) / (SR * 0.3), (n - np.arange(n)) / (SR * 1.2)))
    out = np.stack([L * fade, R * fade], 1)
    out /= max(1e-6, np.abs(out).max() / 0.6)
    return out.astype(np.float32)
