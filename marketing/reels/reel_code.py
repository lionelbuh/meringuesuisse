"""Reel 'Free box, code SWISSGIFT' (holiday giveaway, Dec 18 - Jan 10). NO music: every message is
on screen and each card stays long enough to read or screenshot.
Look: winter navy + falling snow, mascot in red earmuffs. Gag: the mascot stamps the code letter by
letter on a big golden ticket, then a little one pops out of the ticket holding a box.
Run: python3 reel_code.py out.mp4 | python3 reel_code.py preview p.png"""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tg import *
from PIL import Image, ImageDraw

NAVY = (24, 38, 70); NAVY_D = (15, 25, 50); ICE = (214, 228, 244); SNOW = (250, 252, 255)
GOLD = (240, 198, 92); GOLD_D = (196, 150, 52); MUFF = (200, 40, 48)
CODE = 'SWISSGIFT'
ZIPS = ['92590', '92591', '92592', '92562', '92563', '92595', '92596']

random.seed(7)
FLAKES = [(random.uniform(0, W), random.uniform(0, H), random.uniform(3, 9), random.uniform(40, 120), random.uniform(0, 6.3)) for _ in range(140)]
def snow(d, t, alpha=1.0):
    S = SS
    for x0, y0, r, sp, ph in FLAKES:
        y = (y0 + t * sp) % (H + 20) - 10; x = x0 + math.sin(t * 0.8 + ph) * 25
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=SNOW + (int(200 * alpha * (r / 9)),))

def earmuffs(d, cx, cy, r):
    S = SS
    d.arc([(cx - 0.72 * r) * S, (cy - 1.95 * r) * S, (cx + 0.72 * r) * S, (cy - 0.45 * r) * S], 190, 350, fill=MUFF, width=int(r * 0.09 * S))
    for sd in (-1, 1):
        x, y, rr = cx + sd * 0.74 * r, cy - 0.8 * r, 0.2 * r
        d.ellipse([(x - rr) * S, (y - rr) * S, (x + rr) * S, (y + rr) * S], fill=MUFF)
        d.ellipse([(x - rr * 0.55 - sd * rr * 0.2) * S, (y - rr * 0.55) * S, (x + rr * 0.35 - sd * rr * 0.2) * S, (y + rr * 0.1) * S], fill=(232, 96, 100))

def mascot(d, x, y, r, t, mood='smile', look=(0, 0), blinks=()):
    draw_meringue(d, x, y, r, blink=blink_at(t, blinks), mood=mood, look=look)
    earmuffs(d, x, y, r)

def ticket(d, cx, cy, w, h, n_letters, alpha=1.0, stamp=0.0):
    """golden ticket with notched ends; shows the first n_letters of CODE."""
    S = SS; a = int(255 * alpha)
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=26 * S, fill=GOLD + (a,))
    for x in (x0, x1):   # notches
        d.ellipse([(x - 38) * S, (cy - 38) * S, (x + 38) * S, (cy + 38) * S], fill=NAVY_D + (a,))
    # dashed inner border
    m = 28; step = 34
    for xx in range(int(x0 + m + 20), int(x1 - m - 20), step):
        for yy in (y0 + m, y1 - m):
            d.line([(xx * S, yy * S), ((xx + 18) * S, yy * S)], fill=GOLD_D + (a,), width=4 * S)
    fz = int(128 * min(1.0, w / 1000)); f = font('sans', fz, 850)
    full = d.textlength(CODE, font=f) + 8 * S * (len(CODE) - 1)
    x = cx * S - full / 2
    for i, ch in enumerate(CODE):
        cw = d.textlength(ch, font=f)
        if i < n_letters:
            k = 1.0 if i < n_letters - 1 else 1.0 + 0.35 * (1 - stamp)
            fs = font('sans', int(fz * k), 850); cw2 = d.textlength(ch, font=fs)
            d.text((x + cw / 2 - cw2 / 2, (cy - fz * 0.56 * k) * S), ch, font=fs, fill=NAVY + (a,))
        x += cw + 8 * S

def zip_chip(d, x, y, z, k):
    S = SS; a = int(255 * k); yy = y + (1 - ease(k)) * 60
    d.rounded_rectangle([x * S, yy * S, (x + 250) * S, (yy + 96) * S], radius=48 * S, fill=SNOW + (a,))
    f = font('sans', 54, 800); tw = d.textlength(z, font=f)
    d.text(((x + 125) * S - tw / 2, (yy + 18) * S), z, font=f, fill=NAVY + (a,))

def step_row(d, y, n, title, sub, k):
    S = SS; a = int(255 * k); x = 70 + (1 - ease(k)) * 500
    d.rounded_rectangle([x * S, y * S, (x + 940) * S, (y + 230) * S], radius=28 * S, fill=SNOW + (a,))
    d.ellipse([(x + 36) * S, (y + 65) * S, (x + 136) * S, (y + 165) * S], fill=MUFF + (a,))
    f = font('sans', 58, 800); tw = d.textlength(n, font=f)
    d.text(((x + 86) * S - tw / 2, (y + 78) * S), n, font=f, fill=SNOW + (a,))
    d.text(((x + 170) * S, (y + 50) * S), title, font=font('sans', 50, 780), fill=NAVY + (a,))
    d.text(((x + 170) * S, (y + 125) * S), sub, font=font('serif-i', 44, 600), fill=(120, 60, 64, a))

def mini_box(d, cx, by, w):
    S = SS; h = w * 0.55
    d.rectangle([(cx - w / 2) * S, (by - h) * S, (cx + w / 2) * S, by * S], fill=(204, 166, 120), outline=(160, 122, 80), width=3 * S)
    d.rectangle([(cx - w * 0.06) * S, (by - h) * S, (cx + w * 0.06) * S, by * S], fill=(52, 128, 78))
    d.rectangle([(cx - w / 2) * S, (by - h * 0.55) * S, (cx + w / 2) * S, (by - h * 0.45) * S], fill=(52, 128, 78))

DUR = 21.0
CUTS = [3.8, 9.4, 13.6, 17.4]
def frame(t):
    if t < 3.8:
        # 1. snowy navy, mascot in earmuffs: the headline
        im = Image.new('RGB', (W * SS, H * SS), NAVY); d = ImageDraw.Draw(im, 'RGBA')
        snow(d, t)
        text(d, 'A FREE box', 300, 132, 'serif', SNOW, 600, alpha=clamp01(t / 0.4))
        text(d, 'of 9 Swiss meringues', 450, 70, 'serif-i', GOLD, 600, alpha=clamp01((t - 0.3) / 0.4))
        k = clamp01((t - 0.9) / 0.4)
        if k > 0:
            S = SS; a = int(255 * k)
            d.rounded_rectangle([200 * S, 600 * S, 880 * S, 710 * S], radius=55 * S, fill=MUFF + (a,))
            text(d, 'NO PURCHASE NEEDED', 628, 52, 'sans', SNOW, 800, alpha=k)
        kk = ease(clamp01((t - 1.2) / 0.7)); my = 1900 - 300 * kk
        mascot(d, W / 2, my, 230, t, mood='open' if t > 2.2 else 'smile', look=(0, -0.4), blinks=[3.2])
        if t > 2.4:
            bubble(d, 120, 980, 520, 170, 'Really?!', size=70, alpha=clamp01((t - 2.4) / 0.3))
    elif t < 9.4:
        # 2. the code, stamped letter by letter on a golden ticket (hold for the screenshot)
        u = t - 3.8
        im = Image.new('RGB', (W * SS, H * SS), NAVY_D); d = ImageDraw.Draw(im, 'RGBA')
        snow(d, t, 0.6)
        text(d, 'Use code', 360, 84, 'serif-i', ICE, 600)
        per = 0.22; n = min(len(CODE), int(max(0, u - 0.5) / per) + 1) if u > 0.5 else 0
        stamp = clamp01(((u - 0.5) - (n - 1) * per) / 0.12) if n else 0
        if n >= len(CODE): stamp = 1
        ticket(d, W / 2, 680, 980, 340, n, alpha=clamp01(u / 0.3), stamp=stamp)
        done = 0.5 + per * len(CODE)
        if u > done:
            text(d, 'in your cart at checkout', 900, 64, 'sans', SNOW, 700, alpha=clamp01((u - done) / 0.4))
            text(d, 'until January 10', 990, 60, 'serif-i', GOLD, 600, alpha=clamp01((u - done - 0.3) / 0.4))
        # mascot with a rubber stamp, bonking along under the letters
        bonk = abs(math.sin(u * math.pi / per)) if 0.5 < u < done else 0
        mx = 250 + 580 * clamp01((u - 0.5) / (done - 0.5))
        mascot(d, mx, 1560 - bonk * 40, 190, u, mood='open' if u > done else 'o', look=(0.3, -0.8), blinks=[4.6])
        # a little one pops out of the bottom-right of the screen with a box
        if u > done + 0.7:
            k = ease(clamp01((u - done - 0.7) / 0.5)); px = -150 + 380 * k
            draw_meringue(d, px, 1760, 120, blink=blink_at(u, [5.3]), mood='smile', look=(0.6, -0.2))
            mini_box(d, px + 150, 1760, 130)
    elif t < 13.6:
        # 3. how to claim it
        u = t - 9.4
        im = Image.new('RGB', (W * SS, H * SS), ICE); d = ImageDraw.Draw(im, 'RGBA')
        text(d, 'How to claim it', 220, 96, 'serif', NAVY, 600)
        step_row(d, 430, '1', 'Go to your cart', 'meringuesuisse.com/cart', clamp01((u - 0.2) / 0.4))
        step_row(d, 710, '2', 'Enter SWISSGIFT', 'and pick your flavor', clamp01((u - 0.9) / 0.4))
        step_row(d, 990, '3', 'Check out', 'one free box per order', clamp01((u - 1.6) / 0.4))
        k = ease(clamp01((u - 2.2) / 0.5))
        mascot(d, W / 2, 1720 + 300 * (1 - k) - abs(math.sin(u * 4)) * 20, 170, u, mood='smile', look=(0, -0.5), blinks=[3.4])
    elif t < 17.4:
        # 4. delivery: free local ZIPs vs shipping elsewhere
        u = t - 13.6
        im = Image.new('RGB', (W * SS, H * SS), NAVY); d = ImageDraw.Draw(im, 'RGBA')
        snow(d, t, 0.5)
        text(d, 'Free delivery', 210, 100, 'serif', SNOW, 600)
        text(d, 'to your door in', 330, 64, 'serif-i', GOLD, 600)
        pos = [(130, 450), (415, 450), (700, 450), (130, 580), (415, 580), (700, 580), (415, 710)]
        for i, (z, (x, y)) in enumerate(zip(ZIPS, pos)):
            zip_chip(d, x, y, z, clamp01((u - 0.3 - 0.12 * i) / 0.3))
        text(d, 'Temecula · Murrieta · Wildomar · French Valley', 860, 40, 'sans', ICE, 600, alpha=clamp01((u - 1.3) / 0.4))
        k = clamp01((u - 1.9) / 0.4)
        if k > 0:
            S = SS; a = int(255 * k)
            d.rounded_rectangle([90 * S, 980 * S, 990 * S, 1170 * S], radius=30 * S, fill=NAVY_D + (a,), outline=GOLD + (a,), width=3 * S)
            text(d, 'Elsewhere in California:', 1010, 52, 'sans', SNOW, 700, alpha=k)
            text(d, 'just pay shipping', 1085, 56, 'serif-i', GOLD, 600, alpha=k)
        # mascot drives in on a sled with the box
        k2 = ease(clamp01((u - 0.6) / 1.2)); sx = -250 + 790 * k2
        S = SS
        d.rounded_rectangle([(sx - 260) * S, 1640 * S, (sx + 260) * S, 1690 * S], radius=20 * S, fill=MUFF)
        d.line([((sx + 260) * S, 1665 * S), ((sx + 320) * S, 1600 * S)], fill=MUFF, width=14 * S)
        mascot(d, sx - 80, 1640, 160, u, mood='open', look=(0.8, -0.2), blinks=[2.9])
        mini_box(d, sx + 150, 1640, 160)
    else:
        # 5. end card: cross, name, site, the code again
        u = t - 17.4
        im = Image.new('RGB', (W * SS, H * SS), NAVY_D); d = ImageDraw.Draw(im, 'RGBA')
        snow(d, t, 0.5)
        cross(d, W / 2, 300, 66)
        text(d, 'MERINGUE SUISSE', 400, 92, 'serif', SNOW, 500)
        text(d, 'meringuesuisse.com', 530, 60, 'sans', ICE, 700, alpha=clamp01((u - 0.2) / 0.4))
        ticket(d, W / 2, 800, 920, 300, len(CODE), alpha=clamp01((u - 0.4) / 0.4), stamp=1)
        text(d, 'Free box · until Jan 10', 1010, 58, 'serif-i', GOLD, 600, alpha=clamp01((u - 0.7) / 0.4))
        for i, x in enumerate((380, 700)):
            y = 1560 - abs(math.sin(u * 4.5 + i * 1.3)) * 28
            mascot(d, x, y, 170 if i == 0 else 140, u, mood='smile', look=(0.5 if i == 0 else -0.5, -0.2), blinks=[1.6 + 0.1 * i])
    out = im.resize((W, H), Image.LANCZOS)
    if t < 0.25: out = Image.blend(Image.new('RGB', (W, H), NAVY), out, t / 0.25)
    return out

def render(path):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path], stdin=subprocess.PIPE)
    X = 0.3
    for i in range(int(DUR * FPS)):
        t = i / FPS; f = frame(t)
        for c in CUTS:
            if c - X < t < c:
                f = Image.blend(f, frame(c + 0.001 + (t - (c - X))), (t - (c - X)) / X)
        p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        ts = [3.0, 5.0, 8.6, 12.8, 16.8, 20.0]
        ims = [frame(t).resize((300, 533)) for t in ts]
        c = Image.new('RGB', (310 * len(ims), 533), 'white')
        for i, im in enumerate(ims): c.paste(im, (i * 310, 0))
        c.save(sys.argv[2])
    else:
        render(sys.argv[1])
