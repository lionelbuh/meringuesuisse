"""Reel 08 'Swiss, French or Italian?' (Meringue 101). Slate chalkboard look with chalk doodles,
three mascots holding tiny flags, one board per method (French whisks, Italian pours hot syrup,
Swiss warms over a water bath and winks), real close-up strips, Swiss-red end card.
Run: python3 reel08.py out.mp4 | python3 reel08.py preview p.png"""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tg import *
from PIL import Image, ImageDraw

SLATE = (44, 50, 54); FRAME = (150, 108, 70); CHALK = (238, 236, 226); CHALK_Y = (246, 214, 120); CHALK_B = (150, 200, 230)
CH_RED = (240, 140, 130); SYRUP = (232, 170, 60); SWISSRED = (213, 43, 30)
FR = [(0, 85, 164), (255, 255, 255), (239, 65, 53)]; IT = [(0, 146, 70), (255, 255, 255), (206, 43, 55)]
IMG = os.path.join(REPO, 'images') + '/'
STRIP1 = Image.open(IMG + 'coffee-closeup.jpg').convert('RGB')
STRIP2 = Image.open(IMG + 'choc-closeup.jpg').convert('RGB')

random.seed(8)
SMUDGES = [(random.uniform(0, W), random.uniform(0, H), random.uniform(80, 260)) for _ in range(14)]
def board(frame=True):
    im = Image.new('RGB', (W * SS, H * SS), SLATE); d = ImageDraw.Draw(im, 'RGBA'); S = SS
    for x, y, r in SMUDGES:
        d.ellipse([(x - r) * S, (y - r * 0.4) * S, (x + r) * S, (y + r * 0.4) * S], fill=(255, 255, 255, 4))
    if frame:
        d.rectangle([0, 0, W * S, 26 * S], fill=FRAME); d.rectangle([0, (H - 26) * S, W * S, H * S], fill=FRAME)
        d.rectangle([0, 0, 26 * S, H * S], fill=FRAME); d.rectangle([(W - 26) * S, 0, W * S, H * S], fill=FRAME)
    return im, d

def chalk_line(d, pts, col=CHALK, w=6, k=1.0):
    """slightly wobbly chalk stroke; k = how much of it is drawn."""
    S = SS; n = max(2, int(len(pts) * k))
    for i in range(n - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=col + (230,), width=int(w * S))

def underline(d, x0, x1, y, k=1.0, col=CHALK_Y):
    pts = [(x0 + (x1 - x0) * i / 30, y + math.sin(i * 1.7) * 3) for i in range(31)]
    chalk_line(d, pts, col, 7, k)

def flag(d, x, y, s, kind, t):
    """tiny flag on a stick; (x, y) = bottom of the stick."""
    S = SS; top = y - s * 2.0; wav = math.sin(t * 6) * s * 0.06
    d.line([(x * S, y * S), (x * S, top * S)], fill=(120, 90, 60), width=max(2, int(s * 0.08 * S)))
    fw, fh = s * 1.2, s * 0.8; x0, y0 = x, top
    if kind == 'ch':
        d.rectangle([x0 * S, (y0 + wav) * S, (x0 + fh) * S, (y0 + fh + wav) * S], fill=SWISSRED)
        c = (x0 + fh / 2, y0 + fh / 2 + wav); a, b = fh * 0.19, fh * 0.6
        d.rectangle([(c[0] - a / 2) * S, (c[1] - b / 2) * S, (c[0] + a / 2) * S, (c[1] + b / 2) * S], fill='white')
        d.rectangle([(c[0] - b / 2) * S, (c[1] - a / 2) * S, (c[0] + b / 2) * S, (c[1] + a / 2) * S], fill='white')
    else:
        cols = FR if kind == 'fr' else IT
        for i, col in enumerate(cols):
            d.rectangle([(x0 + i * fw / 3) * S, (y0 + wav * (i + 1) / 3) * S, (x0 + (i + 1) * fw / 3) * S, (y0 + fh + wav * (i + 1) / 3) * S], fill=col)

def mascot(d, kind, cx, cy, r, t, blink=0.0, mood='smile', look=(0, 0), wink=False):
    draw_meringue(d, cx, cy, r, blink=blink, mood=mood, look=look)
    if wink:   # close the right eye into a happy arc
        S = SS; ey = cy - r * 0.55; ex = cx + r * 0.30; er = r * 0.105
        d.ellipse([(ex - er * 1.25) * S, (ey - er * 1.25) * S, (ex + er * 1.25) * S, (ey + er * 1.25) * S], fill=MER)
        d.arc([(ex - er) * S, (ey - er * 0.7) * S, (ex + er) * S, (ey + er * 0.7) * S], 200, 340, fill=INK, width=int(5 * S))
    flag(d, cx + r * 0.95, cy - r * 0.25, r * 0.55, kind, t)

def bowl(d, cx, cy, w, k=1.0):
    pts = [(cx - w * math.cos(a), cy + w * 0.75 * math.sin(a)) for a in [math.pi * i / 24 for i in range(25)]]
    chalk_line(d, pts, CHALK, 7, k)
    chalk_line(d, [(cx - w, cy), (cx + w, cy)], CHALK, 7, k)

def pot(d, cx, cy, w, h):
    chalk_line(d, [(cx - w, cy - h), (cx - w, cy), (cx + w, cy), (cx + w, cy - h)], CHALK, 7)
    chalk_line(d, [(cx - w - 30, cy - h), (cx + w + 30, cy - h)], CHALK, 7)

def steam(d, x, y, t, n=3, col=CHALK):
    for i in range(n):
        pts = [(x + i * 40 - 40 + math.sin(j * 0.6 + t * 4 + i) * 12, y - j * 9) for j in range(14)]
        chalk_line(d, pts, col, 4)

def whisk(d, x, y, s, ang):
    S = SS; c, si = math.cos(ang), math.sin(ang)
    def p(px, py): return (x + px * c - py * si, y + px * si + py * c)
    chalk_line(d, [p(0, -s * 1.8), p(0, -s * 0.9)], CHALK_Y, 9)
    for k in (-0.4, -0.15, 0.15, 0.4):
        pts = [p(k * s * math.sin(math.pi * j / 12) * 1.6, -s * 0.9 + s * j / 12 * 1.0) for j in range(13)]
        chalk_line(d, pts, CHALK, 4)

def method_board(t, u, kind, num, name, line1, line2, gag):
    im, d = board()
    text(d, f'{num}  {name}', 130, 92, 'serif', CHALK, 600)
    underline(d, 220, 860, 250, clamp01(u / 0.5))
    gag(d, u)
    text(d, line1, 1150, 52, 'sans', CHALK, 600, alpha=clamp01((u - 0.5) / 0.4))
    text(d, line2, 1225, 52, 'sans', CHALK_Y, 650, alpha=clamp01((u - 0.9) / 0.4))
    return im, d

def gag_fr(d, u):
    bowl(d, W / 2, 700, 230, clamp01(u / 0.4))
    whisk(d, W / 2, 720, 160, math.sin(u * 18) * 0.45)
    for i in range(5):   # motion marks
        a = u * 9 + i * 1.25
        x, y = W / 2 + math.cos(a) * 200, 560 + math.sin(a) * 40
        chalk_line(d, [(x, y), (x + 30, y - 10)], CHALK_B, 4)
    text(d, 'no heat!', 860, 64, 'serif-i', CH_RED, 600, alpha=clamp01((u - 1.2) / 0.3))
    mascot(d, 'fr', 230, 1650, 170, u, blink=blink_at(u, [1.8]), mood='open' if int(u * 6) % 2 else 'smile', look=(0.8, -0.6))

def gag_it(d, u):
    S = SS
    bowl(d, 640, 820, 200)
    # pot tilted, pouring a hot syrup stream into the bowl
    px, py = 330, 420
    chalk_line(d, [(px - 120, py - 40), (px - 110, py + 120), (px + 110, py + 150), (px + 140, py)], CHALK, 7)
    chalk_line(d, [(px - 140, py - 40), (px + 160, py - 10)], CHALK, 7)
    k = clamp01((u - 0.4) / 0.5)
    if k > 0:
        pts = [(px + 160 + (640 - px - 160) * j / 20, py - 10 + (800 - py) * (j / 20) ** 1.6) for j in range(21)]
        chalk_line(d, pts, SYRUP, 12, k)
    steam(d, px, py - 70, u, 3, CH_RED)
    if u > 1.0:
        f = font('serif-i', 64, 600); d.text((720 * S, 520 * S), 'hot, hot!', font=f, fill=CH_RED + (int(255 * clamp01((u - 1.0) / 0.3)),))
    mascot(d, 'it', 230, 1650, 170, u, blink=blink_at(u, [2.2]), mood='o' if u > 1.0 else 'smile', look=(0.9, -0.8))

def gag_ch(d, u):
    # bowl sitting on a pot of simmering water, thermometer, then whipping
    pot(d, W / 2, 900, 230, 200)
    for i in range(4):
        y = 860 - (u * 60 + i * 50) % 160
        d.ellipse([(W / 2 - 150 + i * 90) * SS, y * SS, (W / 2 - 130 + i * 90) * SS, (y + 20) * SS], outline=CHALK_B + (220,), width=3 * SS)
    bowl(d, W / 2, 640, 260)
    steam(d, W / 2 - 300, 760, u, 2, CHALK_B); steam(d, W / 2 + 340, 760, u, 2, CHALK_B)
    # thermometer
    k = clamp01((u - 0.3) / 1.0)
    chalk_line(d, [(800, 430), (800, 640)], CHALK, 10)
    d.ellipse([782 * SS, 630 * SS, 818 * SS, 666 * SS], fill=CH_RED)
    d.line([(800 * SS, 640 * SS), (800 * SS, (640 - 150 * k) * SS)], fill=CH_RED, width=6 * SS)
    text(d, 'warm, then whip', 330, 54, 'serif-i', CHALK_B, 600, alpha=clamp01((u - 0.4) / 0.3))
    wink = u > 2.0
    mascot(d, 'ch', 230, 1650, 190, u, blink=blink_at(u, [1.2]), mood='smile', look=(0.3, -0.2), wink=wink)
    if wink:
        bubble(d, 500, 1300, 500, 170, "That's us! 😉".replace(' 😉', ''), size=62, alpha=clamp01((u - 2.0) / 0.2))

DUR = 19.0
CUTS = [3.4, 6.8, 10.2, 13.8, 16.2]
def frame(t):
    if t < 3.4:
        # 1. Meringue 101: three mascots with flags pop up
        im, d = board()
        text(d, 'MERINGUE 101', 220, 60, 'sans', CHALK_Y, 800, alpha=clamp01(t / 0.3))
        text(d, 'Swiss, French', 330, 104, 'serif', CHALK, 600, alpha=clamp01((t - 0.2) / 0.4))
        text(d, 'or Italian?', 450, 104, 'serif-i', CHALK, 600, alpha=clamp01((t - 0.4) / 0.4))
        underline(d, 300, 780, 590, clamp01((t - 0.6) / 0.5))
        for i, kind in enumerate(['fr', 'it', 'ch']):
            k = clamp01((t - 1.0 - 0.3 * i) / 0.35)
            if k <= 0: continue
            pop = 1 + 0.25 * math.sin(math.pi * k) if k < 1 else 1
            mascot(d, kind, 200 + i * 330, 1320, 135 * pop, t, blink=blink_at(t, [2.7 + 0.1 * i]), mood='smile', look=(0, -0.3))
        text(d, 'Did you know there were three?', 1560, 50, 'sans', CHALK, 600, alpha=clamp01((t - 2.1) / 0.4))
    elif t < 6.8:
        im, d = method_board(t, t - 3.4, 'fr', '1.', 'French', 'Egg whites whipped with sugar.', 'No heat at all.', gag_fr)
    elif t < 10.2:
        im, d = method_board(t, t - 6.8, 'it', '2.', 'Italian', 'Hot sugar syrup poured', 'into whipped egg whites.', gag_it)
    elif t < 13.8:
        im, d = method_board(t, t - 10.2, 'ch', '3.', 'Swiss', 'Whites + sugar warmed over a', 'water bath, then whipped.', gag_ch)
    elif t < 16.2:
        # 5. real close-ups, stacked like photos pinned on the board
        u = t - 13.8
        im, d = board(); S = SS
        text(d, 'Our way: Swiss.', 200, 96, 'serif', CHALK, 600)
        for i, (img, y, rot) in enumerate([(STRIP1, 420, 0), (STRIP2, 900, 0)]):
            k = ease(clamp01((u - 0.4 * i) / 0.4))
            if k <= 0: continue
            pw, ph = img.size; w, h = 960, 400; z = 1 + 0.05 * u / 2.4
            cw = min(pw, ph * w / h) / z; ch = cw * h / w; x = (pw - cw) / 2; yy = (ph - ch) / 2
            pic = img.transform((w * S, h * S), Image.EXTENT, (x, yy, x + cw, yy + ch), Image.BICUBIC)
            ox = 60 + (1 - k) * (1000 if i == 0 else -1000)
            d.rectangle([(ox - 12) * S, (y - 12) * S, (ox + w + 12) * S, (y + h + 12) * S], fill=(250, 248, 240))
            im.paste(pic, (int(ox * S), y * S)); d = ImageDraw.Draw(im, 'RGBA')
            d.ellipse([(ox + w / 2 - 14) * S, (y - 26) * S, (ox + w / 2 + 14) * S, (y + 2) * S], fill=CH_RED)   # pin
        text(d, 'Light, crisp, melt-in-your-mouth.', 1420, 52, 'sans', CHALK, 600, alpha=clamp01((u - 0.9) / 0.4))
        text(d, 'Classic · Coffee · Chocolate', 1500, 54, 'serif-i', CHALK_Y, 600, alpha=clamp01((u - 1.2) / 0.4))
    else:
        # 6. Swiss-red end card, Swiss mascot winks again
        u = t - 16.2
        im = Image.new('RGB', (W * SS, H * SS), SWISSRED); d = ImageDraw.Draw(im, 'RGBA'); S = SS
        d.rectangle([(W / 2 - 50) * S, 290 * S, (W / 2 + 50) * S, 390 * S], fill='white')
        cross(d, W / 2, 340, 80)
        text(d, 'MERINGUE SUISSE', 450, 92, 'serif', (255, 255, 255), 500)
        text(d, 'The Swiss way, handcrafted in Temecula', 580, 44, 'sans', (255, 220, 214), 600)
        text(d, 'meringuesuisse.com', 670, 60, 'sans', (255, 255, 255), 700, alpha=clamp01((u - 0.3) / 0.4))
        y = 1420 - abs(math.sin(u * 5)) * 28
        mascot(d, 'ch', W / 2, y, 210, u, mood='smile', look=(0, -0.2), wink=(0.8 < u < 1.6))
        text(d, 'Save this for your next baking day!', 1560, 52, 'serif-i', (255, 255, 255), 600, alpha=clamp01((u - 0.9) / 0.4))
    out = im.resize((W, H), Image.LANCZOS)
    if t < 0.25: out = Image.blend(Image.new('RGB', (W, H), SLATE), out, t / 0.25)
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
        ts = [3.0, 5.5, 9.0, 13.0, 15.6, 17.2]
        ims = [frame(t).resize((300, 533)) for t in ts]
        c = Image.new('RGB', (310 * len(ims), 533), 'white')
        for i, im in enumerate(ims): c.paste(im, (i * 310, 0))
        c.save(sys.argv[2])
    else:
        render(sys.argv[1])
