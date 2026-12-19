"""Instagram feed posts (1080x1350 slides). One function per post; each returns a list of PIL images.
Run: python3 posts.py p1 outdir   -> outdir/p1-1.png, p1-2.png, ..."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tg import *
from PIL import Image, ImageDraw

PH = 1350
IMG = os.path.join(REPO, 'images') + '/'
SAGE_SOFT = (226, 231, 218); SAGE_DEEP = (78, 92, 66); KRAFT = (190, 150, 105)

def photo(name):
    return Image.open(IMG + name).convert('RGB')

def cover(im, w, h, fx=0.5, fy=0.5):
    """crop-to-fill im into w x h, focus point (fx, fy)."""
    iw, ih = im.size; s = max(w / iw, h / ih)
    im = im.resize((int(iw * s + 0.5), int(ih * s + 0.5)), Image.LANCZOS)
    x = int((im.size[0] - w) * fx); y = int((im.size[1] - h) * fy)
    return im.crop((x, y, x + w, y + h))

def canvas(col=IVORY):
    im = Image.new('RGB', (W * SS, PH * SS), col); return im, ImageDraw.Draw(im, 'RGBA')

def frame_border(d, col=SAGE):
    S = SS; d.rectangle([36 * S, 36 * S, (W - 36) * S, (PH - 36) * S], outline=col, width=3 * S)

def footer(d, col=INK, y=1240):
    cross(d, W / 2 - 250, y + 22, 30)
    S = SS; f = font('serif', 40, 500); s = 'MERINGUE SUISSE'
    d.text(((W / 2 - 220) * S, y * S), s, font=f, fill=col)

def finish(im): return im.resize((W, PH), Image.LANCZOS)

def chip(d, cx, y, s, bg, fg, size=40, weight=750, padx=40):
    S = SS; f = font('sans', size, weight); tw = d.textlength(s, font=f) / S
    d.rounded_rectangle([(cx - tw / 2 - padx) * S, y * S, (cx + tw / 2 + padx) * S, (y + size * 1.9) * S], radius=size * S, fill=bg)
    d.text(((cx - tw / 2) * S, (y + size * 0.42) * S), s, font=f, fill=fg)

def p1():
    """'A little Swiss gift' carousel, Sat Dec 19."""
    out = []
    # 1. cover: the tied gift box photo, title on an ivory band
    im, d = canvas()
    im.paste(cover(photo('gift-set.jpg'), W * SS, 900 * SS, 0.5, 0.55), (0, 0))
    d.rectangle([0, 900 * SS, W * SS, PH * SS], fill=IVORY)
    text(d, 'A little', 950, 64, 'serif-i', SAGE, 600)
    text(d, 'Swiss gift', 1020, 120, 'serif', INK, 500)
    footer(d, INK, 1215)
    out.append(finish(im))
    # 2. the three flavors with prices
    im, d = canvas()
    frame_border(d)
    text(d, 'Three flavors', 110, 96, 'serif', INK, 500)
    text(d, 'nine meringues in every box', 225, 46, 'serif-i', SAGE, 600)
    rows = [('classic.jpg', 'Classic', '$14.90', 0.5), ('coffee.jpg', 'Coffee', '$15.90', 0.45), ('chocolate.jpg', 'Chocolate', '$15.90', 0.3)]
    for i, (f, name, price, fx) in enumerate(rows):
        y = 330 + i * 300; S = SS
        im.paste(cover(photo(f), 420 * S, 250 * S, fx, 0.5), (110 * S, y * S))
        d.text((580 * S, (y + 50) * S), name, font=font('serif', 76, 500), fill=INK)
        d.text((582 * S, (y + 150) * S), price, font=font('sans', 46, 700), fill=SAGE_DEEP)
    footer(d, INK, 1250)
    out.append(finish(im))
    # 3. last call for Christmas: order by Sun Dec 20 for free local delivery
    im, d = canvas(SAGE_DEEP)
    S = SS
    text(d, 'Last call', 170, 140, 'serif', IVORY, 500)
    text(d, 'for Christmas', 330, 80, 'serif-i', (236, 214, 160), 600)
    d.rounded_rectangle([170 * S, 520 * S, (W - 170) * S, 880 * S], radius=34 * S, fill=IVORY)
    text(d, 'ORDER BY', 560, 40, 'sans', SAGE, 800)
    text(d, 'Sunday, Dec 20', 625, 96, 'serif', INK, 600)
    text(d, 'for free local delivery', 760, 50, 'serif-i', SAGE_DEEP, 600)
    text(d, 'Temecula · Murrieta · Wildomar · French Valley', 960, 38, 'sans', IVORY, 600)
    text(d, 'delivered to your door before Christmas', 1020, 38, 'sans', (214, 222, 204), 500)
    cross(d, W / 2, 1210, 54)
    out.append(finish(im))
    # 4. order slide, with the free-box code
    im, d = canvas()
    im.paste(cover(photo('choc-tied.jpg'), W * SS, 620 * SS, 0.35, 0.5), (0, 0))
    text(d, 'Order at', 680, 54, 'serif-i', SAGE, 600)
    text(d, 'meringuesuisse.com', 750, 82, 'serif', INK, 600)
    d.rounded_rectangle([110 * S, 905 * S, (W - 110) * S, 1150 * S], radius=30 * S, fill=SAGE_SOFT, outline=SAGE, width=3 * S)
    text(d, 'Psst… a FREE box of 9 with code', 935, 42, 'sans', SAGE_DEEP, 700)
    chip(d, W / 2, 1000, 'SWISSGIFT', SAGE_DEEP, IVORY, size=52, weight=850, padx=50)
    footer(d, INK, 1215)
    out.append(finish(im))
    return out

if __name__ == '__main__':
    name, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    for i, im in enumerate(globals()[name](), 1):
        im.save(os.path.join(outdir, f'{name}-{i}.png'))
