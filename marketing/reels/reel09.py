"""Reel 09 'Order for Christmas' (owner's deadlines: Fri Dec 18 shipping, Sun Dec 20 local delivery).
Midnight-blue night with a string of colored lights, mascot in a Santa hat, December calendar gag
(it circles the two deadline days), real tied-box photo, 'hurry' gag, midnight end card.
Run: python3 reel09.py out.mp4 | python3 reel09.py preview p.png"""
import sys, os, math, random, calendar, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tg import *
from PIL import Image, ImageDraw

NIGHT = (22, 34, 56); NIGHT_L = (40, 58, 88); SNOWW = (255, 255, 255); SANTA = (204, 30, 40); SANTA_D = (150, 18, 28)
PAPER = (252, 248, 238); GREEN = (40, 130, 80); GOLDL = (250, 210, 110)
BULBS = [(240, 80, 70), (250, 200, 70), (90, 190, 120), (90, 160, 240), (240, 140, 200)]
IMG = os.path.join(REPO, 'images') + '/'
BOX = Image.open(IMG + 'box-closed.jpg').convert('RGB')

def santa_hat(d, cx, cy, r, t=0.0):
    S = SS; hx, hy = cx + r * 0.05, cy - r * 1.30; sw = math.sin(t * 4) * r * 0.05
    tip = (hx + r * 0.75 + sw, hy - r * 0.55)
    d.polygon([((hx - r * 0.46) * S, hy * S), ((hx + r * 0.46) * S, hy * S), ((hx + r * 0.20) * S, (hy - r * 0.55) * S), (tip[0] * S, tip[1] * S), ((hx - r * 0.05) * S, (hy - r * 0.62) * S)], fill=SANTA)
    d.rounded_rectangle([(hx - r * 0.55) * S, (hy - r * 0.08) * S, (hx + r * 0.55) * S, (hy + r * 0.14) * S], radius=r * 0.1 * S, fill=SNOWW)
    d.ellipse([(tip[0] - r * 0.13) * S, (tip[1] - r * 0.13) * S, (tip[0] + r * 0.13) * S, (tip[1] + r * 0.13) * S], fill=SNOWW)

def lights(d, t, y0=150, sag=70):
    S = SS; pts = [(x, y0 + sag * math.sin(math.pi * ((x % 360) / 360))) for x in range(-20, W + 30, 10)]
    d.line([(x * S, y * S) for x, y in pts], fill=(30, 40, 30), width=4 * S)
    for i, x in enumerate(range(20, W, 90)):
        y = y0 + sag * math.sin(math.pi * ((x % 360) / 360)) + 18
        col = BULBS[i % len(BULBS)]; on = 0.55 + 0.45 * math.sin(t * 4 + i * 1.7)
        d.ellipse([(x - 30) * S, (y - 22) * S, (x + 30) * S, (y + 38) * S], fill=col + (int(70 * on),))
        d.ellipse([(x - 12) * S, (y - 8) * S, (x + 12) * S, (y + 24) * S], fill=col + (int(150 + 105 * on),))
        d.rectangle([(x - 7) * S, (y - 14) * S, (x + 7) * S, (y - 6) * S], fill=(90, 90, 90))

random.seed(9)
STARS = [(random.uniform(0, W), random.uniform(250, 1300), random.uniform(2, 5), random.uniform(0, 6.3)) for _ in range(40)]
def stars(d, t):
    for x, y, r, ph in STARS:
        a = int(120 + 120 * math.sin(t * 2 + ph))
        d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=(255, 255, 255, max(0, a)))

def scribble_circle(d, cx, cy, rx, ry, col, k):
    n = int(60 * k)
    pts = [(cx + rx * (1 + 0.06 * math.sin(i * 0.9)) * math.cos(-1.9 + 2 * math.pi * 1.1 * i / 60), cy + ry * (1 + 0.06 * math.cos(i * 1.3)) * math.sin(-1.9 + 2 * math.pi * 1.1 * i / 60)) for i in range(n + 1)]
    if len(pts) > 1: d.line([(x * SS, y * SS) for x, y in pts], fill=col, width=9 * SS, joint='curve')

def calendar_page(d, u):
    S = SS; x0, y0, cw, ch = 90, 330, 900, 900
    d.rounded_rectangle([x0 * S, y0 * S, (x0 + cw) * S, (y0 + ch) * S], radius=30 * S, fill=PAPER)
    d.rounded_rectangle([x0 * S, y0 * S, (x0 + cw) * S, (y0 + 150) * S], radius=30 * S, fill=SANTA)
    d.rectangle([x0 * S, (y0 + 110) * S, (x0 + cw) * S, (y0 + 150) * S], fill=SANTA)
    for rx in (x0 + 200, x0 + cw - 200):   # rings
        d.ellipse([(rx - 18) * S, (y0 - 30) * S, (rx + 18) * S, (y0 + 30) * S], outline=(120, 120, 120), width=8 * S)
    f = font('serif', 80, 600); tw = d.textlength('December', font=f); d.text(((x0 + cw / 2) * S - tw / 2, (y0 + 22) * S), 'December', font=f, fill=SNOWW)
    fh = font('sans', 32, 700); fd = font('sans', 44, 700)
    colw = cw / 7; gy = y0 + 180
    for i, h in enumerate('SMTWTFS'):
        tw = d.textlength(h, font=fh); d.text(((x0 + colw * i + colw / 2) * S - tw / 2, gy * S), h, font=fh, fill=(120, 110, 100))
    calendar.setfirstweekday(6); weeks = calendar.monthcalendar(2026, 12); pos = {}
    for r, wk in enumerate(weeks):
        for c, day in enumerate(wk):
            if not day: continue
            cx = x0 + colw * c + colw / 2; cy = gy + 90 + r * 120
            pos[day] = (cx, cy)
            col = SANTA if day == 25 else INK
            s = str(day); tw = d.textlength(s, font=fd); d.text((cx * S - tw / 2, (cy - 26) * S), s, font=fd, fill=col)
    return pos

DUR = 17.5
CUTS = [3.2, 9.0, 12.0, 14.6]
def frame(t):
    if t < 3.2:
        # 1. night + lights, Santa-hat mascot hurries in with a list
        im = Image.new('RGB', (W * SS, H * SS), NIGHT); d = ImageDraw.Draw(im, 'RGBA')
        stars(d, t); lights(d, t)
        d.rectangle([0, 1560 * SS, W * SS, H * SS], fill=(235, 240, 248))
        text(d, 'Christmas', 420, 130, 'serif', SNOWW, 600, alpha=clamp01(t / 0.4))
        text(d, 'is coming!', 560, 110, 'serif-i', GOLDL, 600, alpha=clamp01((t - 0.3) / 0.4))
        k = ease(clamp01((t - 0.3) / 1.0)); x = -200 + 740 * k; hop = abs(math.sin(t * 9)) * 40 * (1 - clamp01((t - 1.3) / 0.3))
        draw_meringue(d, x, 1600 - hop, 230, blink=blink_at(t, [2.5]), mood='open' if 1.5 < t < 2.3 else 'smile', look=(0.4, -0.6)); santa_hat(d, x, 1600 - hop, 230, t)
        if t > 1.5:
            bubble(d, 120, 840, 840, 220, 'Did you order your\nPETITES yet?', size=58, alpha=clamp01((t - 1.5) / 0.3))
    elif t < 9.0:
        # 2. calendar gag: circles Dec 18 (shipping) then Dec 20 (local)
        u = t - 3.2
        im = Image.new('RGB', (W * SS, H * SS), NIGHT); d = ImageDraw.Draw(im, 'RGBA')
        stars(d, t); lights(d, t, y0=90, sag=50)
        pos = calendar_page(d, u)
        k1 = clamp01((u - 0.6) / 0.7); k2 = clamp01((u - 2.8) / 0.7)
        (x18, y18), (x20, y20) = pos[18], pos[20]
        scribble_circle(d, x18, y18, 62, 50, SANTA, k1)
        scribble_circle(d, x20, y20, 62, 50, GREEN, k2)
        text(d, 'Shipping across California:', 1300, 48, 'sans', (200, 212, 230), 600, alpha=clamp01((u - 1.0) / 0.3))
        text(d, 'order by Fri, Dec 18', 1365, 70, 'serif', SNOWW, 600, alpha=clamp01((u - 1.2) / 0.3))
        text(d, 'Free local delivery (Temecula area):', 1490, 48, 'sans', (200, 212, 230), 600, alpha=clamp01((u - 3.2) / 0.3))
        text(d, 'order by Sun, Dec 20', 1555, 70, 'serif', GOLDL, 600, alpha=clamp01((u - 3.4) / 0.3))
        # mascot with a giant red pencil, next to the circled day
        tx, ty = (x18, y18) if u < 2.8 else (x20, y20)
        mx = 160 if u < 2.8 else 900
        draw_meringue(d, mx, 1860, 95, blink=blink_at(u, [1.9, 4.6]), mood='smile', look=(0.6 if mx < 500 else -0.6, -1)); santa_hat(d, mx, 1860, 95, u)
    elif t < 12.0:
        # 3. real tied box: made to order
        u = t - 9.0
        im = Image.new('RGB', (W * SS, H * SS), PAPER); d = ImageDraw.Draw(im, 'RGBA'); S = SS
        lights(d, t, y0=60, sag=45)
        text(d, 'Made to order', 300, 100, 'serif', INK, 600)
        text(d, 'in small batches, tied by hand', 420, 54, 'serif-i', SANTA_D, 600)
        pw, ph = BOX.size; w, h = 940, 620; z = 1 + 0.06 * u / 3
        cw = min(pw, ph * w / h) / z; chh = cw * h / w; xx = (pw - cw) / 2; yy = (ph - chh) / 2
        pic = BOX.transform((w * S, h * S), Image.EXTENT, (xx, yy, xx + cw, yy + chh), Image.BICUBIC)
        d.rectangle([56 * S, 576 * S, 1024 * S, 1224 * S], fill=SNOWW, outline=(220, 210, 190), width=3 * S)
        im.paste(pic, (70 * S, 590 * S)); d = ImageDraw.Draw(im, 'RGBA')
        text(d, 'Classic · Coffee · Chocolate', 1330, 60, 'serif-i', INK, 600, alpha=clamp01((u - 0.4) / 0.4))
        draw_meringue(d, 900, 1690, 130, blink=blink_at(u, [1.6]), mood='smile', look=(-0.8, -0.8)); santa_hat(d, 900, 1690, 130, u)
    elif t < 14.6:
        # 4. hurry gag: mascot dashes across with a gift, clock ticking
        u = t - 12.0
        im = Image.new('RGB', (W * SS, H * SS), NIGHT_L); d = ImageDraw.Draw(im, 'RGBA'); S = SS
        stars(d, t)
        cx, cy, R = W / 2, 620, 210
        d.ellipse([(cx - R) * S, (cy - R) * S, (cx + R) * S, (cy + R) * S], fill=PAPER, outline=SANTA, width=14 * S)
        for i in range(12):
            a = i * math.pi / 6; d.line([((cx + math.cos(a) * R * 0.82) * S, (cy + math.sin(a) * R * 0.82) * S), ((cx + math.cos(a) * R * 0.92) * S, (cy + math.sin(a) * R * 0.92) * S)], fill=INK, width=6 * S)
        a1 = -math.pi / 2 + u * 3.0; a2 = -math.pi / 2 + u * 0.4
        d.line([(cx * S, cy * S), ((cx + math.cos(a1) * R * 0.75) * S, (cy + math.sin(a1) * R * 0.75) * S)], fill=SANTA, width=8 * S)
        d.line([(cx * S, cy * S), ((cx + math.cos(a2) * R * 0.5) * S, (cy + math.sin(a2) * R * 0.5) * S)], fill=INK, width=12 * S)
        text(d, 'Tick, tock...', 920, 90, 'serif-i', GOLDL, 600)
        x = -250 + (u / 2.6) * 1600; hop = abs(math.sin(u * 12)) * 50
        draw_meringue(d, x, 1550 - hop, 170, mood='open', look=(1, 0)); santa_hat(d, x, 1550 - hop, 170, u * 3)
        S2 = SS; gx, gy = x + 190, 1450 - hop   # little gift carried
        d.rectangle([(gx - 60) * S2, (gy - 55) * S2, (gx + 60) * S2, (gy + 55) * S2], fill=(204, 166, 120))
        d.rectangle([(gx - 8) * S2, (gy - 55) * S2, (gx + 8) * S2, (gy + 55) * S2], fill=GREEN)
        for k in range(3):
            d.line([((x - 220 - k * 30) * S, (1450 + k * 40) * S), ((x - 330 - k * 30) * S, (1450 + k * 40) * S)], fill=(255, 255, 255, 140), width=6 * S)
        text(d, "Don't miss Christmas!", 1720, 60, 'sans', SNOWW, 750)
    else:
        # 5. midnight end card with lights
        u = t - 14.6
        im = Image.new('RGB', (W * SS, H * SS), NIGHT); d = ImageDraw.Draw(im, 'RGBA')
        stars(d, t); lights(d, t, y0=120, sag=60)
        cross(d, W / 2, 400, 66)
        text(d, 'MERINGUE SUISSE', 500, 92, 'serif', SNOWW, 500)
        text(d, 'meringuesuisse.com', 630, 60, 'sans', SNOWW, 700, alpha=clamp01((u - 0.2) / 0.4))
        text(d, 'Shipping: order by Dec 18', 760, 50, 'sans', (200, 212, 230), 600, alpha=clamp01((u - 0.5) / 0.4))
        text(d, 'Local delivery: order by Dec 20', 830, 50, 'sans', GOLDL, 650, alpha=clamp01((u - 0.7) / 0.4))
        y = 1500 - abs(math.sin(u * 5)) * 26
        draw_meringue(d, W / 2, y, 210, blink=blink_at(u, [1.5]), mood='smile', look=(0, -0.3)); santa_hat(d, W / 2, y, 210, u)
        text(d, 'Merry Christmas!', 1600, 66, 'serif-i', SNOWW, 600, alpha=clamp01((u - 1.0) / 0.4))
    out = im.resize((W, H), Image.LANCZOS)
    if t < 0.25: out = Image.blend(Image.new('RGB', (W, H), NIGHT), out, t / 0.25)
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
        ts = [2.6, 5.2, 8.6, 11.0, 13.4, 16.5]
        ims = [frame(t).resize((300, 533)) for t in ts]
        c = Image.new('RGB', (310 * len(ims), 533), 'white')
        for i, im in enumerate(ims): c.paste(im, (i * 310, 0))
        c.save(sys.argv[2])
    else:
        render(sys.argv[1])
