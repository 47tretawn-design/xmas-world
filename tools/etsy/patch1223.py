"""23 Dec 2026 weekly festivals builder: add St Patrick's, St David's, Holi and Easter themes to gen/festgift.py
and Easter / St Patrick's / Holi to gen/festbundle.py. Backs up both first."""
import shutil, re
G = '/srv/etsylister/gen/'
shutil.copy(G + 'festgift.py', G + 'festgift.py.bak-1223')
shutil.copy(G + 'festbundle.py', G + 'festbundle.py.bak-1223')

s = open(G + 'festgift.py').read()
if "'stpatrick'" not in s:
    themes = """    'stpatrick': dict(bg=(22, 110, 62), deep=(190, 240, 170), gold=(255, 214, 102), namecol=(255, 255, 255), native='Lá Fhéile Pádraig Sona Duit', nfont='DejaVuSerif-Bold.ttf', title="HAPPY ST PATRICK'S DAY", default='Siobhan', motif='shamrock'),
    'stdavid': dict(bg=(176, 18, 42), deep=(255, 214, 40), gold=(255, 236, 180), namecol=(255, 255, 255), native='Dydd Gŵyl Dewi Hapus', nfont='DejaVuSerif-Bold.ttf', title="HAPPY ST DAVID'S DAY", default='Rhys', motif='daffodil'),
    'holi': dict(bg=(255, 250, 240), deep=(30, 90, 200), gold=(240, 150, 20), namecol=(205, 35, 125), native='होली की शुभकामनाएँ', nfont='NotoSansDevanagari-Bold.ttf', title='HAPPY HOLI 2027', default='Priya', motif='splash'),
    'easter': dict(bg=(240, 246, 255), deep=(60, 140, 100), gold=(240, 185, 70), namecol=(120, 70, 165), native='Happy Easter', nfont='GreatVibes-Regular.ttf', title='EASTER 2027', default='Olivia', motif='egg'),
}
"""
    i = s.index('\n}\n', s.index('TH = {'))
    s = s[:i + 1] + themes + s[i + 3:]
    motifs = '''
def shamrock(d, cx, cy, s, t):
    col = t['deep']
    d.line((cx, cy + s * 0.2, cx + s * 0.35, cy + s * 1.2), fill=col, width=max(6, int(s * 0.12)))
    for ox, oy in ((0, -0.62), (-0.55, 0.05), (0.55, 0.05)):
        heart(d, cx + ox * s, cy + oy * s, s * 0.5, col)

def daffodil(d, cx, cy, s, t):
    import math as _m
    d.line((cx, cy + s * 0.3, cx, cy + s * 1.4), fill=(70, 160, 60), width=max(6, int(s * 0.1)))
    for i in range(6):
        a = i * _m.pi / 3
        px, py = cx + s * 0.55 * _m.cos(a), cy + s * 0.55 * _m.sin(a)
        d.ellipse((px - s * 0.38, py - s * 0.38, px + s * 0.38, py + s * 0.38), fill=t['deep'])
    d.ellipse((cx - s * 0.36, cy - s * 0.36, cx + s * 0.36, cy + s * 0.36), fill=(245, 140, 20))
    d.ellipse((cx - s * 0.2, cy - s * 0.2, cx + s * 0.2, cy + s * 0.2), fill=(255, 190, 60))

def splash(d, cx, cy, s, t):
    import random as _r
    rnd = _r.Random(7)
    cols = [(236, 64, 140), (255, 196, 0), (40, 170, 90), (30, 120, 220), (250, 110, 30), (150, 70, 200)]
    for i in range(46):
        r = s * (0.08 + rnd.random() * 0.3)
        x = cx + (rnd.random() - 0.5) * s * 3.6
        y = cy + (rnd.random() - 0.5) * s * 1.5
        c = cols[i % len(cols)]
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)

def egg(d, cx, cy, s, t):
    for ox, sc, col, stripe in ((-0.6, 1.0, (250, 190, 210), t['namecol']), (0.6, 0.85, (190, 225, 250), t['deep'])):
        x, w, h = cx + ox * s, s * 0.55 * sc, s * 0.75 * sc
        d.ellipse((x - w, cy - h, x + w, cy + h), fill=col, outline=t['gold'], width=6)
        for k, yy in enumerate((-0.25, 0.2)):
            pts = []
            for j in range(9):
                pts.append((x - w * 0.92 + j * w * 0.23, cy + yy * h * 2 + (-1) ** j * h * 0.08))
            d.line(pts, fill=stripe, width=7)

'''
    s = s.replace('\ndef motif(d, t, cx, cy, s):', motifs + 'def motif(d, t, cx, cy, s):')
    s = s.replace("    elif m == 'star':\n        star(d, cx, cy, s * 0.8, t)",
                  "    elif m == 'star':\n        star(d, cx, cy, s * 0.8, t)\n    elif m == 'shamrock':\n        shamrock(d, cx, cy - s * 0.15, s * 0.75, t)\n"
                  "    elif m == 'daffodil':\n        daffodil(d, cx, cy - s * 0.2, s * 0.7, t)\n    elif m == 'splash':\n        splash(d, cx, cy, s * 0.7, t)\n"
                  "    elif m == 'egg':\n        egg(d, cx, cy, s * 0.85, t)")
    open(G + 'festgift.py', 'w').write(s)

b = open(G + 'festbundle.py').read()
if "'easter'" not in b:
    b = b.replace("    'mothers': ['mothers_en',", "    'easter': ['easter_en'],\n    'stpatrick': ['stpatrick_en'],\n    'holi': ['holi_en'],\n    'mothers': ['mothers_en',")
    b = b.replace("'orthodox': 'Orthodox Christmas'}", "'orthodox': 'Orthodox Christmas', 'easter': 'Easter', 'stpatrick': \"St Patrick's Day\", 'holi': 'Holi'}")
    b = b.replace("    if fest == 'lunar': return 'lunar'\n", "    if fest == 'lunar': return 'lunar'\n    if fest == 'holi': return 'bollywood'\n")
    open(G + 'festbundle.py', 'w').write(b)
print('patched')
