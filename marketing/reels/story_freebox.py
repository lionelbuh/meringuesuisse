"""Instagram STORY: 'Your first order comes with an extra box, free'. 1080x1920, 14 s.
Stories keep the top ~250 px and bottom ~250 px clear (profile bar / reply field), and the last
part leaves an empty band (y 1180-1400) for the owner to place a LINK sticker
(meringuesuisse.com/shop#waitlist). Sage + kraft look like the site's new free-box band.
Run: python3 story_freebox.py out.mp4 | python3 story_freebox.py still out.png | python3 story_freebox.py preview p.png"""
import sys, os, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tg import *
from PIL import Image, ImageDraw

SAGE_D = (95, 109, 82); SAGE_S = (221, 227, 210); KRAFT = (204, 166, 120); KRAFT_D = (160, 122, 80); TWINE = (52, 128, 78)
WHITE = (255, 255, 255)
IMG = os.path.join(REPO, 'images') + '/'
GIFT = Image.open(IMG + 'gift-set.jpg').convert('RGB')

def gift(d, cx, by, w, h, lid=0.0):
    S = SS
    d.rectangle([(cx - w) * S, (by - h) * S, (cx + w) * S, by * S], fill=KRAFT, outline=KRAFT_D, width=4 * S)
    d.rectangle([(cx - w * 0.09) * S, (by - h) * S, (cx + w * 0.09) * S, by * S], fill=TWINE)
    ly = by - h - lid
    d.rectangle([(cx - w * 1.08) * S, (ly - h * 0.22) * S, (cx + w * 1.08) * S, ly * S], fill=KRAFT_D)
    d.rectangle([(cx - w * 0.09) * S, (ly - h * 0.22) * S, (cx + w * 0.09) * S, ly * S], fill=TWINE)
    for side in (-1, 1):
        d.polygon([(cx * S, (ly - h * 0.22) * S), ((cx + side * w * 0.5) * S, (ly - h * 0.5) * S), ((cx + side * w * 0.45) * S, (ly - h * 0.2) * S)], fill=TWINE)

def plus_one(d, x, y, s, k):
    if k <= 0: return
    S = SS; s = s * (1 + 0.3 * math.sin(math.pi * k) if k < 1 else 1)
    d.ellipse([(x - s) * S, (y - s) * S, (x + s) * S, (y + s) * S], fill=SWISS_RED)
    f = font('sans', int(s * 0.9), 800); t = '+1'; tw = d.textlength(t, font=f)
    d.text((x * S - tw / 2, (y - s * 0.62) * S), t, font=f, fill=WHITE)

SWISS_RED = (213, 43, 30)

def arrow_down(d, x, y, t, col=WHITE):
    S = SS; b = math.sin(t * 6) * 12
    d.line([(x * S, (y - 60 + b) * S), (x * S, (y + b) * S)], fill=col, width=8 * S)
    d.polygon([((x - 28) * S, (y - 10 + b) * S), ((x + 28) * S, (y - 10 + b) * S), (x * S, (y + 26 + b) * S)], fill=col)

DUR = 14.0
CUTS = [4.2, 8.6]
def frame(t):
    if t < 4.2:
        # 1. sage, mascot peeks next to a gift: "Psst... first order?"
        im = Image.new('RGB', (W * SS, H * SS), SAGE_D); d = ImageDraw.Draw(im, 'RGBA')
        text(d, 'Psst...', 330, 100, 'serif-i', SAGE_S, 600, alpha=clamp01(t / 0.3))
        text(d, 'your first order', 450, 104, 'serif', WHITE, 600, alpha=clamp01((t - 0.3) / 0.4))
        text(d, 'comes with', 565, 104, 'serif', WHITE, 600, alpha=clamp01((t - 0.5) / 0.4))
        text(d, 'an EXTRA box.', 700, 120, 'sans', (250, 214, 120), 800, alpha=clamp01((t - 1.0) / 0.3))
        text(d, 'Free.', 850, 110, 'serif-i', WHITE, 600, alpha=clamp01((t - 1.6) / 0.3))
        gift(d, 690, 1580, 190, 280)
        plus_one(d, 860, 1220, 70, clamp01((t - 1.0) / 0.35))
        k = ease(clamp01((t - 0.4) / 0.6)); x = -150 + 450 * k
        draw_meringue(d, x, 1600, 170, blink=blink_at(t, [2.8]), mood='open' if 1.6 < t < 2.4 else 'smile', look=(0.9, -0.5))
    elif t < 8.6:
        # 2. real photo: what you get
        u = t - 4.2
        im = Image.new('RGB', (W * SS, H * SS), SAGE_S); d = ImageDraw.Draw(im, 'RGBA'); S = SS
        text(d, 'A FREE box of 9', 290, 96, 'serif', SAGE_D, 600)
        text(d, 'Swiss meringues', 400, 70, 'serif-i', INK, 600)
        pw, ph = GIFT.size; w, h = 920, 760; z = 1 + 0.06 * u / 4.4
        cw = min(pw, ph * w / h) / z; ch = cw * h / w; x0 = (pw - cw) / 2; y0 = (ph - ch) / 2
        pic = GIFT.transform((w * S, h * S), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BICUBIC)
        d.rectangle([66 * S, 536 * S, 1014 * S, 1324 * S], fill=WHITE)
        im.paste(pic, (80 * S, 550 * S)); d = ImageDraw.Draw(im, 'RGBA')
        plus_one(d, 960, 560, 75, clamp01((u - 0.3) / 0.35))
        text(d, 'Your choice of flavor:', 1420, 52, 'sans', INK, 650, alpha=clamp01((u - 0.6) / 0.4))
        text(d, 'Classic · Coffee · Chocolate', 1500, 62, 'serif-i', SAGE_D, 600, alpha=clamp01((u - 0.9) / 0.4))
    else:
        # 3. how to get it + empty band for the LINK sticker (y 1180-1400)
        u = t - 8.6
        im = Image.new('RGB', (W * SS, H * SS), SAGE_D); d = ImageDraw.Draw(im, 'RGBA')
        text(d, 'Get your code', 300, 104, 'serif', WHITE, 600)
        for i, (n, s) in enumerate([('1', 'Tap the link below'), ('2', 'Enter your email'), ('3', 'Use your code in the cart')]):
            k = clamp01((u - 0.2 - 0.35 * i) / 0.3)
            if k <= 0: continue
            S = SS; y = 520 + i * 160; x = 150
            d.ellipse([x * S, y * S, (x + 96) * S, (y + 96) * S], fill=(250, 214, 120, int(255 * k)))
            f = font('sans', 54, 800); tw = d.textlength(n, font=f)
            d.text(((x + 48) * S - tw / 2, (y + 16) * S), n, font=f, fill=SAGE_D + (int(255 * k),))
            d.text(((x + 130) * S, (y + 16) * S), s, font=font('sans', 52, 650), fill=WHITE + (int(255 * k),))
        text(d, 'meringuesuisse.com/shop', 1000, 46, 'sans', SAGE_S, 650, alpha=clamp01((u - 1.1) / 0.3))
        if u > 1.2: arrow_down(d, W / 2, 1140, u)
        # bottom: mascot pair, clear of the sticker band and the reply field
        for i, x in enumerate((420, 660)):
            y = 1660 - abs(math.sin(u * 5 + i)) * 16
            draw_meringue(d, x, y, 95 if i == 0 else 80, blink=blink_at(u, [2.2 + 0.1 * i]), mood='smile', look=(0.5 if i == 0 else -0.5, -0.4))
    out = im.resize((W, H), Image.LANCZOS)
    if t < 0.2: out = Image.blend(Image.new('RGB', (W, H), SAGE_D), out, t / 0.2)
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
        ts = [3.0, 7.0, 12.0]
        ims = [frame(t).resize((360, 640)) for t in ts]
        c = Image.new('RGB', (370 * len(ims), 640), 'white')
        for i, im in enumerate(ims): c.paste(im, (i * 370, 0))
        c.save(sys.argv[2])
    elif sys.argv[1] == 'still':
        frame(12.0).save(sys.argv[2])
    else:
        render(sys.argv[1])
