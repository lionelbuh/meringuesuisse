"""Reel 05 'How the Swiss eat meringues' (Gruyère double cream). Red-and-white gingham +
butter-cream look, mascot wears a tiny cowbell, gag: it dives into a bowl of double cream and
pops out with a cream hat and a raspberry, 3-step 'try it at home' card, close-up photo,
cream end card. Run: python3 reel05.py out.mp4 | python3 reel05.py preview p.png"""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tg import *
from PIL import Image, ImageDraw

BUTTER = (248, 236, 204); CREAM = (255, 251, 238); CREAM_SH = (214, 196, 158); GRED = (200, 40, 44)
BOWL = (120, 82, 54); BOWL_D = (92, 60, 40); RASP = (196, 34, 70); RASP_D = (150, 20, 52); BLUEB = (60, 70, 120)
GOLDB = (214, 168, 60); GOLDB_D = (160, 120, 36)
IMG = os.path.join(REPO, 'images') + '/'
CLOSE = Image.open(IMG + 'closeup.jpg').convert('RGB')

def gingham(d, y0, y1, sq=90, col=GRED):
    S = SS
    for i in range(0, W // sq + 2):
        d.rectangle([i * sq * S, y0 * S, (i * sq + sq / 2) * S, y1 * S], fill=col + (70,))
    for j in range(int((y1 - y0) // sq) + 2):
        y = y0 + j * sq
        if y >= y1: break
        d.rectangle([0, y * S, W * S, min(y1, y + sq / 2) * S], fill=col + (70,))

def cowbell(d, cx, cy, r, t):
    """tiny cowbell on a red strap, hanging under the smile."""
    S = SS; y = cy - r * 0.14; sw = math.sin(t * 6) * r * 0.04
    d.line([((cx - r * 0.75) * S, (y - r * 0.05) * S), (cx * S, (y + r * 0.04) * S), ((cx + r * 0.75) * S, (y - r * 0.05) * S)], fill=GRED, width=int(r * 0.07 * S))
    bx, by = cx + sw, y + r * 0.04
    d.polygon([((bx - r * 0.08) * S, by * S), ((bx + r * 0.08) * S, by * S), ((bx + r * 0.14) * S, (by + r * 0.22) * S), ((bx - r * 0.14) * S, (by + r * 0.22) * S)], fill=GOLDB)
    d.rectangle([(bx - r * 0.15) * S, (by + r * 0.20) * S, (bx + r * 0.15) * S, (by + r * 0.25) * S], fill=GOLDB_D)
    d.ellipse([(bx - r * 0.035) * S, (by + r * 0.23) * S, (bx + r * 0.035) * S, (by + r * 0.30) * S], fill=GOLDB_D)

def raspberry(d, x, y, s):
    S = SS
    for dx, dy in [(0, 0), (-0.5, 0.3), (0.5, 0.3), (0, 0.6), (-0.3, -0.35), (0.3, -0.35), (0, -0.1)]:
        d.ellipse([(x + dx * s - s * 0.38) * S, (y + dy * s - s * 0.38) * S, (x + dx * s + s * 0.38) * S, (y + dy * s + s * 0.38) * S], fill=RASP, outline=RASP_D, width=max(1, int(s * 0.05 * S)))
    d.polygon([((x - s * 0.4) * S, (y - s * 0.65) * S), (x * S, (y - s * 0.4) * S), ((x + s * 0.4) * S, (y - s * 0.65) * S), (x * S, (y - s * 0.95) * S)], fill=(80, 130, 60))

def blueberry(d, x, y, s):
    S = SS
    d.ellipse([(x - s) * S, (y - s) * S, (x + s) * S, (y + s) * S], fill=BLUEB)
    d.ellipse([(x - s * 0.25) * S, (y - s * 0.55) * S, (x + s * 0.25) * S, (y - s * 0.25) * S], fill=(35, 40, 75))

def dollop(d, x, y, s):
    S = SS
    for k, (dy, w) in enumerate([(0, 1.0), (-0.45, 0.75), (-0.82, 0.48)]):
        d.ellipse([(x - s * w) * S, (y + dy * s - s * 0.35) * S, (x + s * w) * S, (y + dy * s + s * 0.35) * S], fill=CREAM, outline=CREAM_SH, width=max(1, int(s * 0.04 * S)))
    d.polygon([((x - s * 0.2) * S, (y - s * 1.0) * S), ((x + s * 0.2) * S, (y - s * 1.0) * S), ((x + s * 0.1) * S, (y - s * 1.35) * S)], fill=CREAM)

def bowl_back(d, cx, cy, w):
    S = SS
    d.ellipse([(cx - w) * S, (cy - w * 0.26) * S, (cx + w) * S, (cy + w * 0.26) * S], fill=BOWL_D)
    d.ellipse([(cx - w * 0.92) * S, (cy - w * 0.21) * S, (cx + w * 0.92) * S, (cy + w * 0.21) * S], fill=(250, 240, 214))
    for k in range(5):   # thick cream swirls
        d.arc([(cx - w * (0.75 - k * 0.13)) * S, (cy - w * (0.16 - k * 0.025)) * S, (cx + w * (0.65 - k * 0.13)) * S, (cy + w * (0.12 - k * 0.02)) * S], 190, 350, fill=CREAM_SH, width=3 * S)

def bowl_front(d, cx, cy, w):
    S = SS
    d.chord([(cx - w) * S, (cy - w * 0.75) * S, (cx + w) * S, (cy + w * 0.75) * S], 0, 180, fill=BOWL)
    d.rectangle([(cx - w * 0.35) * S, (cy + w * 0.72) * S, (cx + w * 0.35) * S, (cy + w * 0.80) * S], fill=BOWL_D)
    f = font('serif-i', int(w * 0.16), 600); s = 'Double crème'; tw = d.textlength(s, font=f)
    d.text((cx * S - tw / 2, (cy + w * 0.25) * S), s, font=f, fill=BUTTER)

def framed(img, u, dur, w, h, fy=0.5):
    pw, ph = img.size; z = 1 + 0.08 * u / dur
    cw = min(pw, ph * w / h) / z; ch = cw * h / w; x = (pw - cw) / 2; y = min(max(fy * ph - ch / 2, 0), ph - ch)
    return img.transform((w * SS, h * SS), Image.EXTENT, (x, y, x + cw, y + ch), Image.BICUBIC)

random.seed(5)
DROPS = [(random.uniform(-1, 1), random.uniform(0.6, 1.4), random.uniform(10, 22)) for _ in range(16)]

DUR = 17.0
CUTS = [3.4, 8.0, 11.6, 14.2]
def frame(t):
    if t < 3.4:
        # 1. gingham + butter, mascot with cowbell hops in
        im = Image.new('RGB', (W * SS, H * SS), BUTTER); d = ImageDraw.Draw(im, 'RGBA')
        gingham(d, 1350, H)
        text(d, 'SWISS STORIES', 230, 42, 'sans', GRED, 750)
        text(d, 'How the Swiss', 300, 100, 'serif', INK, 600, alpha=clamp01(t / 0.4))
        text(d, 'eat meringues', 410, 100, 'serif-i', GRED, 600, alpha=clamp01((t - 0.3) / 0.4))
        k = ease(clamp01((t - 0.5) / 1.0))
        x = 1300 - 760 * k; hop = abs(math.sin(t * 8)) * 60 * (1 - clamp01((t - 1.5) / 0.3))
        draw_meringue(d, x, 1420 - hop, 250, blink=blink_at(t, [2.6]), mood='smile', look=(-0.6, -0.3))
        cowbell(d, x, 1420 - hop, 250, t)
        if t > 1.8:
            bubble(d, 200, 700, 680, 200, 'Grüezi! Hungry?', size=64, alpha=clamp01((t - 1.8) / 0.3))
    elif t < 8.0:
        # 2. the cream-bowl dive gag
        u = t - 3.4
        im = Image.new('RGB', (W * SS, H * SS), CREAM); d = ImageDraw.Draw(im, 'RGBA')
        gingham(d, 1500, H, sq=110)
        text(d, 'In the Gruyère region...', 260, 80, 'serif', INK, 600)
        text(d, '...meringues come with thick double cream.', 370, 48, 'serif-i', GRED, 600, alpha=clamp01((u - 0.6) / 0.4))
        bx, by, bw = 610, 1380, 320
        bowl_back(d, bx, by, bw)
        # mascot path: stands on the left, jumps up, dives in (hidden), pops out with cream hat
        if u < 1.4:
            x, y = 175, 1600; mood = 'smile' if u < 0.8 else 'open'
            draw_meringue(d, x, y, 125, blink=blink_at(u, [0.5]), mood=mood, look=(1, -0.5)); cowbell(d, x, y, 125, u)
        elif u < 2.1:
            k = (u - 1.4) / 0.7
            x = 175 + (bx - 175) * k; y = 1600 - math.sin(math.pi * k) * 620 + k * (by + 60 - 1600)
            draw_meringue(d, x, y, 125, sy=1.1, mood='open', look=(1, 1)); cowbell(d, x, y, 125, u)
        if 2.1 <= u < 2.9:   # splash droplets
            k = (u - 2.1) / 0.8
            for dx, sp, s in DROPS:
                px = bx + dx * 320 * k; py = by - 40 - sp * 520 * k + 700 * k * k
                d.ellipse([(px - s) * SS, (py - s) * SS, (px + s) * SS, (py + s) * SS], fill=CREAM + (255,), outline=CREAM_SH)
        if u >= 2.6:
            k = ease(clamp01((u - 2.6) / 0.5)); y = by + 200 - 330 * k
            draw_meringue(d, bx, y, 180, blink=blink_at(u, [3.9]), mood='open' if u < 3.6 else 'smile', look=(0, -0.3))
            dollop(d, bx + 18, y - 180 * 1.55, 80); raspberry(d, bx + 30, y - 180 * 1.55 - 150, 26)
            for cxo in (-0.6, 0.45, 0.7):   # cream smudges on the body
                d.ellipse([(bx + cxo * 180 - 26) * SS, (y - 180 * 0.95 - 16) * SS, (bx + cxo * 180 + 26) * SS, (y - 180 * 0.95 + 16) * SS], fill=CREAM)
        bowl_front(d, bx, by, bw)
        if u > 3.5:
            bubble(d, 560, 640, 400, 170, 'Mmm!', size=72, alpha=clamp01((u - 3.5) / 0.3))
    elif t < 11.6:
        # 3. try it at home: three steps
        u = t - 8.0
        im = Image.new('RGB', (W * SS, H * SS), BUTTER); d = ImageDraw.Draw(im, 'RGBA')
        S = SS
        d.rounded_rectangle([70 * S, 210 * S, 1010 * S, 1740 * S], radius=36 * S, fill=CREAM, outline=GRED, width=5 * S)
        gingham(d, 210, 330, sq=60)
        text(d, 'Try it at home', 380, 96, 'serif', INK, 600)
        steps = [('1', 'A spoon of thick cream'), ('2', 'A few berries'), ('3', 'Two PETITES')]
        for i, (n, lab) in enumerate(steps):
            k = clamp01((u - 0.4 - 0.7 * i) / 0.35)
            if k <= 0: continue
            y = 640 + i * 360; sc = 1 + 0.2 * math.sin(math.pi * k) if k < 1 else 1
            d.ellipse([130 * S, (y - 45) * S, 220 * S, (y + 45) * S], fill=GRED + (int(255 * k),))
            fn = font('sans', 54, 800); tw = d.textlength(n, font=fn)
            d.text((175 * S - tw / 2, (y - 34) * S), n, font=fn, fill=(255, 255, 255, int(255 * k)))
            fl = font('sans', 48, 650); d.text((260 * S, (y - 30) * S), lab, font=fl, fill=INK + (int(255 * k),))
            iy = y + 150
            if i == 0: dollop(d, 540, iy + 20, 70 * sc)
            elif i == 1:
                raspberry(d, 470, iy, 30 * sc); raspberry(d, 560, iy + 10, 30 * sc); blueberry(d, 640, iy - 5, 24 * sc); blueberry(d, 515, iy + 40, 22 * sc)
            else:
                draw_meringue(d, 460, iy + 70, 85 * sc, blink=blink_at(u, [3.0]), mood='smile', look=(0.6, 0))
                draw_meringue(d, 640, iy + 70, 85 * sc, blink=blink_at(u, [3.1]), mood='smile', look=(-0.6, 0))
    elif t < 14.2:
        # 4. real close-up photo
        u = t - 11.6
        im = Image.new('RGB', (W * SS, H * SS), CREAM); d = ImageDraw.Draw(im, 'RGBA')
        gingham(d, 0, 190, sq=70)
        im.paste(framed(CLOSE, u, 2.6, 1080, 1100), (0, 360 * SS)); d = ImageDraw.Draw(im, 'RGBA')
        text(d, 'Light & crisp', 220, 92, 'serif', INK, 600)
        text(d, 'Made for a spoon of cream.', 1520, 64, 'serif-i', GRED, 600, alpha=clamp01((u - 0.4) / 0.4))
        text(d, 'Handcrafted in Temecula, the Swiss way.', 1620, 44, 'sans', INK, 600, alpha=clamp01((u - 0.8) / 0.4))
    else:
        # 5. butter-cream end card with a red gingham band
        u = t - 14.2
        im = Image.new('RGB', (W * SS, H * SS), BUTTER); d = ImageDraw.Draw(im, 'RGBA')
        gingham(d, 1640, H)
        cross(d, W / 2, 380, 70)
        text(d, 'MERINGUE SUISSE', 480, 92, 'serif', INK, 500)
        text(d, 'Swiss meringues, handcrafted in Temecula', 610, 44, 'sans', GRED, 600)
        text(d, 'meringuesuisse.com', 700, 60, 'sans', INK, 700, alpha=clamp01((u - 0.3) / 0.4))
        y = 1360 - abs(math.sin(u * 5)) * 26
        draw_meringue(d, W / 2, y, 210, blink=blink_at(u, [1.6]), mood='smile', look=(0, -0.3)); cowbell(d, W / 2, y, 210, u)
        dollop(d, W / 2 + 21, y - 210 * 1.55, 90); raspberry(d, W / 2 + 34, y - 210 * 1.55 - 170, 30)
        text(d, 'Would you try it?', 1460, 70, 'serif-i', GRED, 600, alpha=clamp01((u - 0.8) / 0.4))
    out = im.resize((W, H), Image.LANCZOS)
    if t < 0.25: out = Image.blend(Image.new('RGB', (W, H), BUTTER), out, t / 0.25)
    return out

def render(path):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path], stdin=subprocess.PIPE)
    X = 0.35
    for i in range(int(DUR * FPS)):
        t = i / FPS; f = frame(t)
        for c in CUTS:
            if c - X < t < c:
                f = Image.blend(f, frame(c + 0.001 + (t - (c - X))), (t - (c - X)) / X)
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        ts = [2.6, 4.4, 5.2, 5.7, 7.5, 11.0, 13.2, 16.0]
        ims = [frame(t).resize((300, 533)) for t in ts]
        c = Image.new('RGB', (310 * len(ims), 533), 'white')
        for i, im in enumerate(ims): c.paste(im, (i * 310, 0))
        c.save(sys.argv[2])
    else:
        render(sys.argv[1])
