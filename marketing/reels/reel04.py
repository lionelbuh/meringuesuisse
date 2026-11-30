"""Reel 04 'A little box of something special' (holiday gift idea). Pine-green + snow look,
gag: the mascot gets gift-wrapped with green/white twine and a big green bow, real tied-box
photos (coffee-tied, choc-tied), 'for hosts / holidays / thank-yous', pine end card.
Run: python3 reel04.py out.mp4 | python3 reel04.py preview p.png"""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tg import *
from tg import meringue_pts
from PIL import Image, ImageDraw

PINE = (31, 72, 54); PINE_D = (22, 54, 40); KRAFT = (214, 186, 146); KRAFT_L = (236, 220, 194)
TWINE = (46, 120, 74); BOW = (40, 128, 76); BOW_D = (26, 94, 54); SNOWC = (255, 255, 255)
IMG = os.path.join(REPO, 'images') + '/'
P1 = Image.open(IMG + 'coffee-tied.jpg').convert('RGB')
P2 = Image.open(IMG + 'choc-tied.jpg').convert('RGB')

random.seed(11)
FLAKES = [(random.uniform(0, W), random.uniform(0, H), random.uniform(4, 11), random.uniform(60, 140), random.uniform(0, 6.3)) for _ in range(70)]
def snow(d, t, alpha=1.0):
    for x0, y0, r, sp, ph in FLAKES:
        y = (y0 + t * sp) % (H + 40) - 20; x = x0 + math.sin(t * 1.3 + ph) * 25
        d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=SNOWC + (int(200 * alpha),))

def ribbon(im, cx, cy, r, kv, kh):
    """green & white twine bands clipped to the mascot's shape; kv/kh = progress of each band."""
    S = SS
    mask = Image.new('L', im.size, 0); md = ImageDraw.Draw(mask)
    md.polygon([(x * S, y * S) for x, y in meringue_pts(cx, cy, r)], fill=255)
    band = Image.new('L', im.size, 0); bd = ImageDraw.Draw(band)
    top = cy - 1.75 * r; bw = r * 0.11
    if kv > 0: bd.rectangle([(cx - bw) * S, top * S, (cx + bw) * S, (top + (cy - top) * kv) * S], fill=255)
    hy = cy - r * 0.16
    if kh > 0: bd.rectangle([(cx - r * 1.1) * S, (hy - bw) * S, (cx - r * 1.1 + 2.2 * r * kh) * S, (hy + bw) * S], fill=255)
    from PIL import ImageChops
    m = ImageChops.multiply(mask, band)
    im.paste(TWINE, (0, 0), m)
    # white twist marks along the bands
    stripes = Image.new('L', im.size, 0); sd = ImageDraw.Draw(stripes)
    for k in range(-40, 40):
        o = k * r * 0.09
        sd.line([((cx - bw + o) * S, (top) * S), ((cx + bw + o + r * 2) * S, (top + r * 2) * S)], fill=255, width=max(2, int(r * 0.025 * S)))
        sd.line([((cx - r * 1.1 + o) * S, (hy + bw) * S), ((cx - r * 1.1 + o + bw * 2) * S, (hy - bw) * S)], fill=255, width=max(2, int(r * 0.025 * S)))
    im.paste((245, 245, 240), (0, 0), ImageChops.multiply(m, stripes))

def bow(d, x, y, s, k=1.0):
    if k <= 0: return
    S = SS; s = s * (1 + 0.3 * math.sin(math.pi * k) if k < 1 else 1)
    for side in (-1, 1):
        pts = [(x, y), (x + side * s * 1.1, y - s * 0.65), (x + side * s * 1.25, y + s * 0.05), (x + side * s * 1.0, y + s * 0.55)]
        d.polygon([(px * S, py * S) for px, py in pts], fill=BOW)
        d.polygon([(x * S, y * S), ((x + side * s * 0.7) * S, (y + s * 1.1) * S), ((x + side * s * 0.4) * S, (y + s * 1.2) * S)], fill=BOW_D)
    d.ellipse([(x - s * 0.28) * S, (y - s * 0.28) * S, (x + s * 0.28) * S, (y + s * 0.28) * S], fill=BOW_D)

def tag(d, x, y, s, txt, ang_k=0.0):
    S = SS; sw = math.sin(ang_k) * 12
    d.line([(x * S, y * S), ((x + sw) * S, (y + s * 0.5) * S)], fill=TWINE, width=3 * S)
    tx, ty = x + sw, y + s * 0.5
    d.polygon([((tx - s * 0.5) * S, (ty + s * 0.25) * S), (tx * S, ty * S), ((tx + s * 0.5) * S, (ty + s * 0.25) * S),
               ((tx + s * 0.5) * S, (ty + s * 0.95) * S), ((tx - s * 0.5) * S, (ty + s * 0.95) * S)], fill=KRAFT_L, outline=(150, 120, 80))
    f = font('serif-i', int(s * 0.30), 600); tw = d.textlength(txt, font=f)
    d.text((tx * S - tw / 2, (ty + s * 0.40) * S), txt, font=f, fill=INK)

def framed(img, u, dur, w, h):
    pw, ph = img.size; z = 1 + 0.06 * u / dur
    cw = min(pw, ph * w / h) / z; ch = cw * h / w; x = (pw - cw) / 2; y = (ph - ch) / 2
    return img.transform((w * SS, h * SS), Image.EXTENT, (x, y, x + cw, y + ch), Image.BICUBIC)

DUR = 17.0
CUTS = [3.2, 7.6, 11.6, 14.2]
def frame(t):
    if t < 3.2:
        # 1. pine green + snow, mascot thinking about a gift idea
        im = Image.new('RGB', (W * SS, H * SS), PINE); d = ImageDraw.Draw(im, 'RGBA')
        snow(d, t)
        text(d, 'Looking for a', 360, 70, 'serif-i', KRAFT_L, 500, alpha=clamp01(t / 0.4))
        text(d, 'little gift idea?', 450, 110, 'serif', SNOWC, 600, alpha=clamp01((t - 0.3) / 0.4))
        k = ease(clamp01((t - 0.4) / 0.6))
        tilt = math.sin(t * 2.5) * 0.8
        draw_meringue(d, W / 2, 1520 + 400 * (1 - k), 240, blink=blink_at(t, [2.0]), mood='o' if t < 2.2 else 'open', look=(tilt, -1))
        for i, (qx, qy, t0) in enumerate([(300, 900, 1.0), (720, 840, 1.3)]):
            a = clamp01((t - t0) / 0.3)
            if a > 0 and t < 2.2:
                d.text((qx * SS, (qy + math.sin(t * 4 + i) * 10) * SS), '?', font=font('serif', 120, 700), fill=KRAFT_L + (int(255 * a),))
        if t > 2.2:   # idea! little sparkle
            a = clamp01((t - 2.2) / 0.2); S = SS
            for j in range(8):
                ang = j * math.pi / 4; r1, r2 = 70, 110 + 15 * math.sin(t * 10)
                d.line([((W / 2 + math.cos(ang) * r1) * S, (1000 + math.sin(ang) * r1) * S), ((W / 2 + math.cos(ang) * r2) * S, (1000 + math.sin(ang) * r2) * S)], fill=(250, 214, 110, int(255 * a)), width=8 * S)
    elif t < 7.6:
        # 2. wrapping gag: twine bands, big green bow, tag 'For you'
        u = t - 3.2
        im = Image.new('RGB', (W * SS, H * SS), KRAFT); d = ImageDraw.Draw(im, 'RGBA')
        S = SS
        for i in range(0, W, 60):   # kraft paper fibers
            d.line([(i * S, 0), ((i + 40) * S, H * S)], fill=(200, 170, 130, 60), width=2 * S)
        text(d, 'Wrap me up!', 300, 104, 'serif', PINE_D, 600)
        cx, cy, r = W / 2, 1450, 300
        spin = math.sin(clamp01(u / 1.6) * math.pi * 3) * 0.08 if u < 1.6 else 0
        draw_meringue(d, cx, cy, r, sx=1 + spin, blink=blink_at(u, [3.4]), mood='open' if u > 2.2 and u < 3.0 else 'smile', look=(0, -0.6))
        kv = ease(clamp01((u - 0.3) / 0.6)); kh = ease(clamp01((u - 0.9) / 0.6))
        ribbon(im, cx, cy, r, kv, kh); d = ImageDraw.Draw(im, 'RGBA')
        bow(d, cx + r * 0.10, cy - r * 1.72, r * 0.42, clamp01((u - 1.6) / 0.35))
        if u > 2.2:
            tag(d, cx + r * 0.85, cy - r * 0.16, 170, 'For you', u * 3)
            text(d, 'Ta-da!', 520, 90, 'serif-i', BOW_D, 600, alpha=clamp01((u - 2.2) / 0.3))
    elif t < 11.6:
        # 3. real tied boxes: coffee + chocolate, stacked polaroids
        u = t - 7.6
        im = Image.new('RGB', (W * SS, H * SS), KRAFT_L); d = ImageDraw.Draw(im, 'RGBA')
        S = SS
        text(d, 'THE REAL GIFT', 170, 40, 'sans', PINE, 700)
        text(d, 'Tied by hand', 230, 100, 'serif', INK, 600)
        for i, (img, y, t0) in enumerate([(P1, 430, 0.0), (P2, 960, 0.5)]):
            k = ease(clamp01((u - t0) / 0.5))
            if k <= 0: continue
            x = 70 + (1 - k) * (900 if i == 0 else -900)
            d.rectangle([x * S, y * S, (x + 940) * S, (y + 500) * S], fill='white')
            im.paste(framed(img, u, 4.0, 900, 460), (int((x + 20) * S), (y + 20) * S))
            d = ImageDraw.Draw(im, 'RGBA')
        text(d, 'Kraft box · green & white twine', 1530, 50, 'sans', INK, 600, alpha=clamp01((u - 1.0) / 0.4))
        text(d, 'a hand-tied tag and our little story card', 1600, 46, 'serif-i', PINE, 600, alpha=clamp01((u - 1.4) / 0.4))
        bow(d, 980, 470, 60, clamp01((u - 0.4) / 0.3))
    elif t < 14.2:
        # 4. who it's for: three wrapped mascots pop in with labels
        u = t - 11.6
        im = Image.new('RGB', (W * SS, H * SS), PINE); d = ImageDraw.Draw(im, 'RGBA')
        snow(d, t, 0.7)
        text(d, 'Perfect for...', 330, 96, 'serif', SNOWC, 600)
        for i, lab in enumerate(['Hosts', 'Holidays', 'Thank-yous']):
            k = clamp01((u - 0.3 - 0.4 * i) / 0.35)
            if k <= 0: continue
            pop = 1 + 0.25 * math.sin(math.pi * k) if k < 1 else 1
            cx, cy, r = 210 + i * 330, 1150 - (40 if i == 1 else 0), 120 * pop
            draw_meringue(d, cx, cy, r, blink=blink_at(u, [1.9 + 0.1 * i]), mood='smile', look=(0, -0.4))
            ribbon(im, cx, cy, r, 1, 1); d = ImageDraw.Draw(im, 'RGBA')
            bow(d, cx + r * 0.10, cy - r * 1.72, r * 0.42)
            text_x = font('sans', 46, 700); tw = d.textlength(lab, font=text_x)
            d.text((cx * SS - tw / 2, (cy + 70) * SS), lab, font=text_x, fill=KRAFT_L + (int(255 * k),))
        text(d, 'Free local delivery in Temecula', 1500, 50, 'sans', SNOWC, 650, alpha=clamp01((u - 1.4) / 0.4))
        text(d, 'Shipping across California', 1570, 50, 'sans', KRAFT_L, 600, alpha=clamp01((u - 1.6) / 0.4))
    else:
        # 5. pine end card with snow and the wrapped mascot
        u = t - 14.2
        im = Image.new('RGB', (W * SS, H * SS), PINE_D); d = ImageDraw.Draw(im, 'RGBA')
        snow(d, t, 0.45)
        cross(d, W / 2, 420, 66)
        text(d, 'MERINGUE SUISSE', 520, 92, 'serif', SNOWC, 500)
        text(d, 'PETITES · the little Swiss gift box', 650, 46, 'sans', KRAFT_L, 600)
        text(d, 'meringuesuisse.com', 740, 60, 'sans', SNOWC, 650, alpha=clamp01((u - 0.3) / 0.4))
        cy = 1480 - abs(math.sin(u * 5)) * 28; r = 200
        draw_meringue(d, W / 2, cy, r, blink=blink_at(u, [1.5]), mood='smile', look=(0, -0.3))
        ribbon(im, W / 2, cy, r, 1, 1); d = ImageDraw.Draw(im, 'RGBA')
        bow(d, W / 2 + r * 0.10, cy - r * 1.72, r * 0.42)
        text(d, 'Happy holidays!', 1580, 64, 'serif-i', SNOWC, 600, alpha=clamp01((u - 0.8) / 0.4))
    out = im.resize((W, H), Image.LANCZOS)
    if t < 0.25: out = Image.blend(Image.new('RGB', (W, H), PINE), out, t / 0.25)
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
        ts = [1.5, 2.8, 4.5, 6.5, 9.5, 13.5, 16.0]
        ims = [frame(t).resize((300, 533)) for t in ts]
        c = Image.new('RGB', (310 * len(ims), 533), 'white')
        for i, im in enumerate(ims): c.paste(im, (i * 310, 0))
        c.save(sys.argv[2])
    else:
        render(sys.argv[1])
