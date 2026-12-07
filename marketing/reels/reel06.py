"""Reel 06 'Free local delivery' (Temecula area). Sunny teal + yellow look, mascot in a tiny
delivery cap drives a little car, cartoon map route with town pins (not to scale), doorstep
delivery gag, phone mock-up with a real photo for 'choose local delivery + ZIP', yellow end card.
Run: python3 reel06.py out.mp4 | python3 reel06.py preview p.png"""
import sys, os, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tg import *
from PIL import Image, ImageDraw

TEAL = (22, 120, 128); TEAL_D = (14, 86, 92); SUN = (250, 204, 72); SUN_L = (255, 236, 170)
LAND = (238, 230, 206); LAND2 = (222, 214, 184); ROAD = (255, 255, 255); ROADL = (196, 186, 160)
CAR = (220, 70, 48); CAR_D = (168, 46, 30); GLASS = (190, 226, 236); TIRE = (40, 40, 44)
KRAFT = (200, 162, 116); TWINE_G = (60, 130, 80)
IMG = os.path.join(REPO, 'images') + '/'
PHOTO = Image.open(IMG + 'classic.jpg').convert('RGB')

def cap(d, cx, cy, r):
    """little delivery cap on the mascot's peak."""
    S = SS; hx, hy = cx + r * 0.05, cy - r * 1.30
    d.chord([(hx - r * 0.42) * S, (hy - r * 0.38) * S, (hx + r * 0.42) * S, (hy + r * 0.30) * S], 180, 360, fill=SUN)
    d.ellipse([(hx - r * 0.10) * S, (hy - r * 0.42) * S, (hx + r * 0.10) * S, (hy - r * 0.30) * S], fill=SUN)
    d.polygon([((hx + r * 0.25) * S, (hy - r * 0.04) * S), ((hx + r * 0.78) * S, (hy + r * 0.02) * S), ((hx + r * 0.70) * S, (hy + r * 0.10) * S), ((hx + r * 0.25) * S, (hy + r * 0.06) * S)], fill=TEAL_D)
    d.rectangle([(hx - r * 0.42) * S, (hy - r * 0.04) * S, (hx + r * 0.42) * S, (hy + r * 0.06) * S], fill=TEAL_D)

def giftbox(d, x, y, s):
    S = SS
    d.rectangle([(x - s) * S, (y - s * 0.9) * S, (x + s) * S, y * S], fill=KRAFT, outline=(150, 115, 75), width=max(1, int(s * 0.04 * S)))
    d.rectangle([(x - s * 0.08) * S, (y - s * 0.9) * S, (x + s * 0.08) * S, y * S], fill=TWINE_G)
    d.rectangle([(x - s) * S, (y - s * 0.52) * S, (x + s) * S, (y - s * 0.38) * S], fill=TWINE_G)
    d.ellipse([(x - s * 0.35) * S, (y - s * 1.15) * S, (x - s * 0.02) * S, (y - s * 0.85) * S], outline=TWINE_G, width=max(2, int(s * 0.07 * S)))
    d.ellipse([(x + s * 0.02) * S, (y - s * 1.15) * S, (x + s * 0.35) * S, (y - s * 0.85) * S], outline=TWINE_G, width=max(2, int(s * 0.07 * S)))

def car(d, x, y, s, t, face=1, moving=True, blink=0.0, mood='smile'):
    """tiny car facing right (face=1) or left (-1); mascot driver with cap; gift box on the roof rack.
    (x, y) = point on the road under the middle of the car, s = scale (car half-length)."""
    S = SS; f = face; bob = abs(math.sin(t * 14)) * s * 0.03 if moving else 0
    yb = y - s * 0.28 - bob
    # driver (drawn first, sits in the cabin)
    draw_meringue(d, x - f * s * 0.05, yb - s * 0.32, s * 0.34, blink=blink, mood=mood, look=(f * 0.8, 0), cheeks=True)
    cap(d, x - f * s * 0.05, yb - s * 0.32, s * 0.34)
    # cabin frame + windows (window cut-out so the driver shows through)
    d.line([((x - f * s * 0.55) * S, (yb - s * 0.05) * S), ((x - f * s * 0.42) * S, (yb - s * 0.55) * S), ((x + f * s * 0.30) * S, (yb - s * 0.55) * S), ((x + f * s * 0.50) * S, (yb - s * 0.05) * S)], fill=CAR_D, width=int(s * 0.06 * S))
    # body
    d.rounded_rectangle([(x - s) * S, (yb - s * 0.12) * S, (x + s) * S, (yb + s * 0.32) * S], radius=s * 0.14 * S, fill=CAR)
    d.rectangle([(x - s * 0.9) * S, (yb + s * 0.05) * S, (x + s * 0.9) * S, (yb + s * 0.09) * S], fill=CAR_D)
    hx = x + f * s * 0.93
    d.ellipse([(hx - s * 0.07) * S, (yb - s * 0.04) * S, (hx + s * 0.07) * S, (yb + s * 0.08) * S], fill=SUN_L)
    # little sign on the door
    fnt = font('sans', max(8, int(s * 0.10)), 800); txt = 'FREE DELIVERY'; tw = d.textlength(txt, font=fnt)
    d.text((x * S - tw / 2, (yb + s * 0.12) * S), txt, font=fnt, fill=(255, 255, 255))
    # wheels
    for wx in (x - s * 0.58, x + s * 0.58):
        d.ellipse([(wx - s * 0.2) * S, (y - s * 0.2 - s * 0.0) * S, (wx + s * 0.2) * S, (y + s * 0.2) * S], fill=TIRE)
        d.ellipse([(wx - s * 0.08) * S, (y - s * 0.08) * S, (wx + s * 0.08) * S, (y + s * 0.08) * S], fill=(200, 200, 205))
        if moving:
            a = t * 20; d.line([((wx + math.cos(a) * s * 0.16) * S, (y + math.sin(a) * s * 0.16) * S), ((wx - math.cos(a) * s * 0.16) * S, (y - math.sin(a) * s * 0.16) * S)], fill=(120, 120, 126), width=max(2, int(s * 0.03 * S)))
    # gift box on the roof
    giftbox(d, x - f * s * 0.72, yb - s * 0.12, s * 0.2)
    if moving:   # speed lines
        for k in range(3):
            ly = yb - s * 0.05 + k * s * 0.15
            d.line([((x - f * s * 1.15) * S, ly * S), ((x - f * s * (1.15 + 0.35 + 0.1 * k)) * S, ly * S)], fill=(255, 255, 255, 170), width=max(2, int(s * 0.04 * S)))

# cartoon map (not to scale): kitchen -> four towns
ROUTE = [(250, 1450), (250, 1180), (520, 1180), (520, 900), (800, 900), (800, 620), (420, 620), (420, 420)]
PINS = [((250, 1450), 'Our kitchen', SUN), ((520, 1180), 'Temecula', CAR), ((800, 900), 'French Valley', CAR), ((800, 620), 'Murrieta', CAR), ((420, 420), 'Wildomar', CAR)]
SEGL = [math.dist(ROUTE[i], ROUTE[i + 1]) for i in range(len(ROUTE) - 1)]; TOTAL = sum(SEGL)
def along(p):
    dist = p * TOTAL
    for i, l in enumerate(SEGL):
        if dist <= l:
            a, b = ROUTE[i], ROUTE[i + 1]; k = dist / l
            return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, (1 if b[0] >= a[0] else -1)
        dist -= l
    return ROUTE[-1][0], ROUTE[-1][1], -1

def map_bg(d):
    S = SS
    d.rectangle([0, 0, W * S, H * S], fill=LAND)
    for (x0, y0, x1, y1) in [(40, 260, 330, 520), (600, 300, 1040, 520), (60, 700, 400, 1000), (600, 1000, 1040, 1300), (380, 1320, 1040, 1560)]:
        d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=40 * S, fill=LAND2)
    for x in (250, 520, 800, 420):
        d.line([(x * S, 330 * S), (x * S, 1600 * S)], fill=ROADL, width=40 * S); d.line([(x * S, 330 * S), (x * S, 1600 * S)], fill=ROAD, width=30 * S)
    for y in (420, 620, 900, 1180, 1450):
        d.line([(60 * S, y * S), (1020 * S, y * S)], fill=ROADL, width=40 * S); d.line([(60 * S, y * S), (1020 * S, y * S)], fill=ROAD, width=30 * S)
    # vineyard rows, a little hint of wine country
    for j in range(6):
        y = 1010 + j * 45
        for i in range(8):
            d.ellipse([(630 + i * 50) * S, y * S, (655 + i * 50) * S, (y + 25) * S], fill=(140, 170, 100))

def pin(d, x, y, s, col, alpha=255):
    S = SS
    d.ellipse([(x - s) * S, (y - 2.6 * s) * S, (x + s) * S, (y - 0.6 * s) * S], fill=col + (alpha,))
    d.polygon([((x - s * 0.85) * S, (y - 1.3 * s) * S), ((x + s * 0.85) * S, (y - 1.3 * s) * S), (x * S, y * S)], fill=col + (alpha,))
    d.ellipse([(x - s * 0.38) * S, (y - 2.0 * s) * S, (x + s * 0.38) * S, (y - 1.24 * s) * S], fill=(255, 255, 255, alpha))

def label(d, x, y, s, alpha=255, col=INK):
    f = font('sans', 38, 750); tw = d.textlength(s, font=f) / SS
    S = SS; pad = 14
    d.rounded_rectangle([(x - tw / 2 - pad) * S, (y - 4) * S, (x + tw / 2 + pad) * S, (y + 52) * S], radius=14 * S, fill=(255, 255, 255, int(alpha * 0.92)))
    d.text(((x - tw / 2) * S, y * S), s, font=f, fill=col + (alpha,))

DUR = 17.0
CUTS = [3.2, 8.4, 11.6, 14.4]
def frame(t):
    if t < 3.2:
        # 1. teal sky, sunny road, the car drives in and honks
        im = Image.new('RGB', (W * SS, H * SS), TEAL); d = ImageDraw.Draw(im, 'RGBA'); S = SS
        d.ellipse([720 * S, 160 * S, 980 * S, 420 * S], fill=SUN)
        for k in range(3):   # rolling hills
            d.ellipse([(-300 + k * 480) * S, (1180 - 40 * k) * S, (500 + k * 480) * S, (1700) * S], fill=(120, 170, 110) if k % 2 else (100, 150, 96))
        d.rectangle([0, 1440 * S, W * S, H * S], fill=(70, 74, 80))
        for i in range(8):
            x = (i * 180 - t * 300) % (W + 180) - 90
            d.rectangle([x * S, 1555 * S, (x + 90) * S, 1570 * S], fill=SUN_L)
        text(d, 'Free local', 520, 120, 'serif', (255, 255, 255), 600, alpha=clamp01(t / 0.4))
        text(d, 'delivery!', 650, 120, 'serif-i', SUN, 600, alpha=clamp01((t - 0.3) / 0.4))
        k = ease(clamp01((t - 0.3) / 1.4)); x = -350 + 890 * k
        car(d, x, 1540, 300, t, face=1, moving=k < 1, blink=blink_at(t, [2.6]), mood='open' if 1.9 < t < 2.6 else 'smile')
        if 1.9 < t < 2.8:
            bubble(d, 560, 880, 420, 160, 'Beep beep!', size=62, alpha=clamp01((t - 1.9) / 0.2))
    elif t < 8.4:
        # 2. the cartoon map: route draws itself, car drives, town pins pop
        u = t - 3.2
        im = Image.new('RGB', (W * SS, H * SS), LAND); d = ImageDraw.Draw(im, 'RGBA'); S = SS
        map_bg(d)
        d.rectangle([0, 0, W * S, 250 * S], fill=TEAL)
        text(d, 'From our kitchen to your door', 80, 60, 'serif', (255, 255, 255), 600)
        text(d, 'in the Temecula area', 160, 48, 'serif-i', SUN, 600)
        p = clamp01((u - 0.3) / 4.2)
        # dotted travelled route
        n = int(p * 120)
        for i in range(n):
            x, y, _ = along(i / 120)
            if i % 2 == 0: d.ellipse([(x - 9) * S, (y - 9) * S, (x + 9) * S, (y + 9) * S], fill=CAR)
        for i, ((px, py), name, col) in enumerate(PINS):
            reach = (sum(SEGL[:ROUTE.index((px, py))]) / TOTAL) if (px, py) in ROUTE else 0
            k = clamp01((p - reach) / 0.06) if i else clamp01(u / 0.3)
            if k > 0:
                pin(d, px, py, 30 * (1 + 0.3 * math.sin(math.pi * k) if k < 1 else 1), col, int(255 * k))
                label(d, px + (0 if px < 900 else -60), py + 20, name, int(255 * k))
        x, y, f = along(p)
        car(d, x, y - 10, 95, u, face=f, moving=p < 1, blink=blink_at(u, [4.8]))
        text(d, 'Cartoon map, not to scale', 1640, 34, 'sans', (130, 120, 100), 500)
    elif t < 11.6:
        # 3. doorstep gag: knock knock, the mascot leaves the box, waves
        u = t - 8.4
        im = Image.new('RGB', (W * SS, H * SS), SUN_L); d = ImageDraw.Draw(im, 'RGBA'); S = SS
        d.rectangle([0, 1500 * S, W * S, H * S], fill=(170, 150, 120))
        d.rectangle([520 * S, 650 * S, 960 * S, 1500 * S], fill=TEAL_D)                  # door
        d.rectangle([560 * S, 700 * S, 920 * S, 1060 * S], outline=TEAL, width=8 * S)
        d.rectangle([560 * S, 1110 * S, 920 * S, 1450 * S], outline=TEAL, width=8 * S)
        d.ellipse([880 * S, 1080 * S, 910 * S, 1110 * S], fill=SUN)
        d.rounded_rectangle([600 * S, 1500 * S, 1000 * S, 1540 * S], radius=10 * S, fill=(140, 90, 70))   # doormat
        text(d, 'Right to your', 260, 90, 'serif', INK, 600)
        text(d, 'front door', 360, 110, 'serif-i', CAR_D, 600)
        k = ease(clamp01(u / 0.6)); x = -200 + 520 * k
        draw_meringue(d, x, 1510, 190, blink=blink_at(u, [2.4]), mood='open' if 0.7 < u < 1.5 else 'smile', look=(1 if u < 1.6 else 0, 0))
        cap(d, x, 1510, 190)
        if u < 1.6:
            giftbox(d, x + 150, 1380, 70)
            if u > 0.7:
                f = font('sans', 52, 800)
                for j, (kx, ky) in enumerate([(600, 820), (640, 940)]):
                    if u > 0.7 + 0.3 * j: d.text((kx * S, ky * S), 'knock!', font=f, fill=(255, 255, 255))
        else:
            giftbox(d, 800, 1500, 80)
            text(d, 'Made to order, ready in 3 to 5 business days', 1640, 40, 'sans', INK, 650, alpha=clamp01((u - 1.8) / 0.4))
    elif t < 14.4:
        # 4. how: phone mock-up with the real photo, 'Local delivery' toggle + ZIP code
        u = t - 11.6
        im = Image.new('RGB', (W * SS, H * SS), TEAL); d = ImageDraw.Draw(im, 'RGBA'); S = SS
        text(d, 'How?', 160, 100, 'serif', (255, 255, 255), 600)
        px0, py0, pw, ph = 250, 380, 580, 1180
        d.rounded_rectangle([px0 * S, py0 * S, (px0 + pw) * S, (py0 + ph) * S], radius=70 * S, fill=(30, 30, 34))
        d.rounded_rectangle([(px0 + 24) * S, (py0 + 24) * S, (px0 + pw - 24) * S, (py0 + ph - 24) * S], radius=50 * S, fill=(255, 255, 255))
        pwid, phh = pw - 48, 380
        sx, sy = PHOTO.size; cw = sx / (1 + 0.05 * u / 2.8); ch = cw * phh / pwid
        pic = PHOTO.transform((pwid * S, phh * S), Image.EXTENT, ((sx - cw) / 2, (sy - ch) / 2, (sx + cw) / 2, (sy + ch) / 2), Image.BICUBIC)
        im.paste(pic, ((px0 + 24) * S, (py0 + 70) * S)); d = ImageDraw.Draw(im, 'RGBA')
        f = font('sans', 36, 700); f2 = font('sans', 32, 600)
        d.text(((px0 + 60) * S, (py0 + 480) * S), 'Your cart', font=f, fill=INK)
        # toggle
        on = clamp01((u - 0.6) / 0.3)
        d.text(((px0 + 60) * S, (py0 + 570) * S), 'Free local delivery', font=f2, fill=INK)
        tx, ty = px0 + 410, py0 + 565
        col = tuple(int(200 + (c - 200) * on) for c in (60, 150, 90))
        d.rounded_rectangle([tx * S, ty * S, (tx + 90) * S, (ty + 50) * S], radius=25 * S, fill=col)
        kx = tx + 25 + 40 * on
        d.ellipse([(kx - 20) * S, (ty + 5) * S, (kx + 20) * S, (ty + 45) * S], fill=(255, 255, 255))
        # ZIP field types itself
        d.text(((px0 + 60) * S, (py0 + 670) * S), 'ZIP code', font=f2, fill=INK)
        d.rounded_rectangle([(px0 + 60) * S, (py0 + 720) * S, (px0 + pw - 60) * S, (py0 + 800) * S], radius=14 * S, fill=(245, 242, 235), outline=(200, 196, 186), width=3 * S)
        zip_ = '92591'[:max(0, int((u - 1.1) / 0.15))]
        d.text(((px0 + 84) * S, (py0 + 735) * S), zip_ + ('|' if int(u * 3) % 2 == 0 and len(zip_) < 5 else ''), font=font('sans', 40, 700), fill=INK)
        if u > 2.0:
            d.text(((px0 + 60) * S, (py0 + 840) * S), '✓ Free delivery'.replace('✓ ', ''), font=f, fill=(60, 150, 90))
        draw_meringue(d, 900, 1700, 130, blink=blink_at(u, [1.6]), mood='smile', look=(-1, -0.6)); cap(d, 900, 1700, 130)
        text(d, 'Choose local delivery + enter your ZIP', 300, 40, 'sans', SUN_L, 650, alpha=clamp01((u - 0.3) / 0.3))
    else:
        # 5. sunny yellow end card, car parked
        u = t - 14.4
        im = Image.new('RGB', (W * SS, H * SS), SUN); d = ImageDraw.Draw(im, 'RGBA'); S = SS
        cross(d, W / 2, 380, 70)
        text(d, 'MERINGUE SUISSE', 480, 92, 'serif', INK, 500)
        text(d, 'Temecula · Murrieta · Wildomar · French Valley', 610, 42, 'sans', TEAL_D, 700)
        text(d, 'meringuesuisse.com', 700, 60, 'sans', INK, 700, alpha=clamp01((u - 0.3) / 0.4))
        d.rectangle([0, 1500 * S, W * S, H * S], fill=TEAL)
        car(d, W / 2, 1500, 320, u, face=1, moving=False, blink=blink_at(u, [1.4]), mood='smile')
        text(d, 'Free local delivery', 1640, 66, 'serif-i', (255, 255, 255), 600, alpha=clamp01((u - 0.7) / 0.4))
    out = im.resize((W, H), Image.LANCZOS)
    if t < 0.25: out = Image.blend(Image.new('RGB', (W, H), TEAL), out, t / 0.25)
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
        ts = [2.3, 5.0, 7.9, 9.4, 11.2, 14.0, 16.2]
        ims = [frame(t).resize((300, 533)) for t in ts]
        c = Image.new('RGB', (310 * len(ims), 533), 'white')
        for i, im in enumerate(ims): c.paste(im, (i * 310, 0))
        c.save(sys.argv[2])
    else:
        render(sys.argv[1])
