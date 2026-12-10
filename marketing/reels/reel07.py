"""Reel 07 'An extra box, on us' (free box for waiting-list sign-ups). Plum + gold confetti look,
mascots in little party hats, gag: the mascot unwraps a big gift and a second mascot pops out,
3-step 'how to get it', the picnic photo (used ~1 reel in 4), plum end card.
Run: python3 reel07.py out.mp4 | python3 reel07.py preview p.png"""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tg import *
from PIL import Image, ImageDraw

PLUM = (82, 42, 86); PLUM_D = (58, 28, 62); LILAC = (232, 218, 236); GOLD = (236, 190, 80); GOLD_D = (190, 140, 40)
KRAFT = (204, 166, 120); KRAFT_D = (160, 122, 80); TWINE = (52, 128, 78)
CONF = [(236, 190, 80), (240, 120, 140), (120, 200, 170), (250, 250, 250), (170, 140, 230)]
IMG = os.path.join(REPO, 'images') + '/'
PICNIC = Image.open(IMG + 'picnic.jpg').convert('RGB')

random.seed(21)
CONFETTI = [(random.uniform(0, W), random.uniform(-H, 0), random.uniform(10, 20), random.choice(CONF), random.uniform(220, 420), random.uniform(0, 6.3)) for _ in range(90)]
def confetti(d, t, alpha=1.0, burst=None):
    S = SS
    for i, (x0, y0, s, col, sp, ph) in enumerate(CONFETTI):
        if burst:   # explode from a point
            bx, by, bt = burst
            if bt < 0: return
            ang = ph; v = sp * 2.2
            x = bx + math.cos(ang) * v * bt; y = by - abs(math.sin(ang)) * v * bt * 1.3 + 700 * bt * bt
        else:
            y = (y0 + t * sp) % (H + 60) - 30; x = x0 + math.sin(t * 2 + ph) * 30
        a = ph + t * 6; w, h = s, s * 0.45
        pts = [(x + math.cos(a) * w - math.sin(a) * h, y + math.sin(a) * w + math.cos(a) * h), (x - math.cos(a) * w - math.sin(a) * h, y - math.sin(a) * w + math.cos(a) * h),
               (x - math.cos(a) * w + math.sin(a) * h, y - math.sin(a) * w - math.cos(a) * h), (x + math.cos(a) * w + math.sin(a) * h, y + math.sin(a) * w - math.cos(a) * h)]
        d.polygon([(px * S, py * S) for px, py in pts], fill=col + (int(255 * alpha),))

def party_hat(d, cx, cy, r, tilt=0.0):
    S = SS; hx, hy = cx + r * 0.12, cy - r * 1.55; h = r * 0.75; w = r * 0.30
    tip = (hx + tilt * h, hy - h)
    d.polygon([((hx - w) * S, hy * S), ((hx + w) * S, hy * S), (tip[0] * S, tip[1] * S)], fill=GOLD)
    for k in (0.33, 0.66):   # stripes
        lx0, ly = hx - w * (1 - k) + tilt * h * k, hy - h * k
        d.line([(lx0 * S, ly * S), ((lx0 + 2 * w * (1 - k)) * S, ly * S)], fill=PLUM, width=max(2, int(r * 0.05 * S)))
    d.ellipse([(tip[0] - r * 0.09) * S, (tip[1] - r * 0.09) * S, (tip[0] + r * 0.09) * S, (tip[1] + r * 0.09) * S], fill=(240, 120, 140))

def gift(d, cx, by, w, h, lid_dy=0.0, lid_ang=0.0, ribbon=1.0):
    """kraft gift box; (cx, by) = bottom middle. lid lifts by lid_dy and tilts."""
    S = SS
    d.rectangle([(cx - w) * S, (by - h) * S, (cx + w) * S, by * S], fill=KRAFT, outline=KRAFT_D, width=4 * S)
    if ribbon > 0:
        d.rectangle([(cx - w * 0.09) * S, (by - h) * S, (cx + w * 0.09) * S, by * S], fill=TWINE)
    lx, ly = cx, by - h - lid_dy; lw, lh = w * 1.08, h * 0.22
    c, s = math.cos(lid_ang), math.sin(lid_ang)
    def rot(px, py): return ((lx + (px * c - py * s)) * S, (ly + (px * s + py * c)) * S)
    d.polygon([rot(-lw, -lh), rot(lw, -lh), rot(lw, 0), rot(-lw, 0)], fill=KRAFT_D)
    if ribbon > 0:
        d.polygon([rot(-w * 0.09, -lh), rot(w * 0.09, -lh), rot(w * 0.09, 0), rot(-w * 0.09, 0)], fill=TWINE)
        for side in (-1, 1):   # bow loops
            p0 = rot(0, -lh); p1 = rot(side * w * 0.45, -lh - h * 0.28); p2 = rot(side * w * 0.42, -lh + h * 0.02)
            d.polygon([p0, p1, p2], fill=TWINE)

def step_card(d, y, n, title, sub, k):
    S = SS; a = int(255 * k); x = 80 + (1 - ease(k)) * 600
    d.rounded_rectangle([x * S, y * S, (x + 920) * S, (y + 250) * S], radius=30 * S, fill=(255, 255, 255, a))
    d.ellipse([(x + 40) * S, (y + 75) * S, (x + 140) * S, (y + 175) * S], fill=PLUM + (a,))
    f = font('sans', 58, 800); tw = d.textlength(n, font=f)
    d.text(((x + 90) * S - tw / 2, (y + 88) * S), n, font=f, fill=GOLD + (a,))
    d.text(((x + 180) * S, (y + 58) * S), title, font=font('sans', 48, 750), fill=INK + (a,))
    d.text(((x + 180) * S, (y + 135) * S), sub, font=font('serif-i', 44, 600), fill=PLUM + (a,))

DUR = 18.0
CUTS = [3.4, 7.6, 12.2, 15.0]
def frame(t):
    if t < 3.4:
        # 1. plum, falling confetti, a big gift slides in, mascot: "For me?"
        im = Image.new('RGB', (W * SS, H * SS), PLUM); d = ImageDraw.Draw(im, 'RGBA')
        confetti(d, t, 0.6)
        text(d, 'An extra box,', 330, 110, 'serif', LILAC, 600, alpha=clamp01(t / 0.4))
        text(d, 'on us!', 460, 130, 'serif-i', GOLD, 600, alpha=clamp01((t - 0.3) / 0.4))
        k = ease(clamp01((t - 0.4) / 0.7)); gx = 1400 - 760 * k
        gift(d, gx, 1560, 220, 330)
        kk = ease(clamp01((t - 1.0) / 0.6)); mx = -200 + 450 * kk
        draw_meringue(d, mx, 1580, 170, blink=blink_at(t, [2.9]), mood='o' if t < 2.4 else 'open', look=(1, -0.4))
        party_hat(d, mx, 1580, 170, tilt=0.15)
        if t > 1.8:
            bubble(d, 80, 900, 420, 170, 'For me?', size=66, alpha=clamp01((t - 1.8) / 0.3))
    elif t < 7.6:
        # 2. unwrap gag: twine pulled, lid flies off, a second mascot pops out with confetti
        u = t - 3.4
        im = Image.new('RGB', (W * SS, H * SS), PLUM_D); d = ImageDraw.Draw(im, 'RGBA')
        gx, gy = 640, 1560
        pull = clamp01((u - 0.3) / 0.5)
        lid = ease(clamp01((u - 1.0) / 0.5))
        pop = clamp01((u - 1.2) / 0.5)
        # mascot 2 rises from inside the box (drawn before the box front)
        if pop > 0:
            k = ease(pop); jump = abs(math.sin((u - 1.7) * 6)) * 40 if u > 1.7 else 0
            draw_meringue(d, gx, gy - 330 + 230 - 300 * k - jump, 150, blink=blink_at(u, [3.4]), mood='open', look=(-0.6, -0.4))
            party_hat(d, gx, gy - 330 + 230 - 300 * k - jump, 150, tilt=-0.15)
        gift(d, gx, gy, 220, 330, lid_dy=lid * 1700, lid_ang=lid * 0.9, ribbon=1 - pull if pull < 1 else 0)
        # twine flying away
        if 0 < pull < 1:
            d.line([(gx * SS, (gy - 330) * SS), ((gx - 400 * pull) * SS, (gy - 600 * pull) * SS)], fill=TWINE, width=10 * SS)
        draw_meringue(d, 200, 1580, 170, blink=blink_at(u, [2.8]), mood='open' if u > 1.2 else 'smile', look=(1, -0.6 if u > 1.2 else 0))
        party_hat(d, 200, 1580, 170, tilt=0.15)
        confetti(d, u, 1.0, burst=(gx, gy - 400, u - 1.2))
        if u > 1.8:
            bubble(d, 430, 520, 520, 180, 'Surprise!', size=70, alpha=clamp01((u - 1.8) / 0.3))
            text(d, 'A FREE box of 9 meringues', 280, 64, 'sans', GOLD, 800, alpha=clamp01((u - 2.2) / 0.4))
    elif t < 12.2:
        # 3. how to get it
        u = t - 7.6
        im = Image.new('RGB', (W * SS, H * SS), LILAC); d = ImageDraw.Draw(im, 'RGBA')
        text(d, 'How to get yours', 230, 100, 'serif', PLUM, 600)
        step_card(d, 480, '1', 'Join the waiting list', 'on meringuesuisse.com/shop', clamp01((u - 0.3) / 0.4))
        step_card(d, 790, '2', 'We email you a code', 'check your inbox', clamp01((u - 1.1) / 0.4))
        step_card(d, 1100, '3', 'Free box with your order', 'your choice of flavor', clamp01((u - 1.9) / 0.4))
        k = ease(clamp01((u - 2.6) / 0.5))
        for i, x in enumerate((360, 720)):
            y = 1680 + 300 * (1 - k) - abs(math.sin(u * 5 + i)) * 25
            draw_meringue(d, x, y, 120, blink=blink_at(u, [3.6 + 0.1 * i]), mood='smile', look=(0.6 if i == 0 else -0.6, -0.3))
            party_hat(d, x, y, 120, tilt=0.15 if i == 0 else -0.15)
    elif t < 15.0:
        # 4. the picnic photo (real box), "your first box + one on us"
        u = t - 12.2
        pw, ph = PICNIC.size; z = 1 + 0.06 * u / 2.8; ch = ph / z; cw = ch * W / H
        if cw > pw: cw = pw / z; ch = cw * H / W
        x = (pw - cw) / 2; y = (ph - ch) * 0.45
        im = PICNIC.transform((W * SS, H * SS), Image.EXTENT, (x, y, x + cw, y + ch), Image.BICUBIC)
        d = ImageDraw.Draw(im, 'RGBA'); S = SS
        d.rectangle([0, 1480 * S, W * S, 1760 * S], fill=PLUM + (225,))
        text(d, 'Your first box...', 1510, 66, 'serif', LILAC, 600)
        text(d, '...and one more, on us!', 1610, 70, 'serif-i', GOLD, 600, alpha=clamp01((u - 0.6) / 0.4))
    else:
        # 5. plum end card, two party mascots
        u = t - 15.0
        im = Image.new('RGB', (W * SS, H * SS), PLUM); d = ImageDraw.Draw(im, 'RGBA')
        confetti(d, t, 0.45)
        cross(d, W / 2, 360, 66)
        text(d, 'MERINGUE SUISSE', 460, 92, 'serif', LILAC, 500)
        text(d, 'meringuesuisse.com/shop', 590, 58, 'sans', (255, 255, 255), 700, alpha=clamp01((u - 0.2) / 0.4))
        text(d, '"Join the waiting list"', 680, 56, 'serif-i', GOLD, 600, alpha=clamp01((u - 0.5) / 0.4))
        for i, x in enumerate((380, 700)):
            y = 1420 - abs(math.sin(u * 5 + i * 1.3)) * 30
            draw_meringue(d, x, y, 170 if i == 0 else 140, blink=blink_at(u, [1.5 + 0.1 * i]), mood='smile', look=(0.5 if i == 0 else -0.5, -0.2))
            party_hat(d, x, y, 170 if i == 0 else 140, tilt=0.15 if i == 0 else -0.15)
        text(d, 'Double the joy!', 1540, 64, 'serif-i', LILAC, 600, alpha=clamp01((u - 0.8) / 0.4))
    out = im.resize((W, H), Image.LANCZOS)
    if t < 0.25: out = Image.blend(Image.new('RGB', (W, H), PLUM), out, t / 0.25)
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
        ts = [2.6, 4.2, 4.9, 6.8, 11.0, 14.2, 17.0]
        ims = [frame(t).resize((300, 533)) for t in ts]
        c = Image.new('RGB', (310 * len(ims), 533), 'white')
        for i, im in enumerate(ims): c.paste(im, (i * 310, 0))
        c.save(sys.argv[2])
    else:
        render(sys.argv[1])
