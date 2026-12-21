"""Redraw the blurry/speckled 'MERINGUE SUISSE / PETITES' title on the tag in product photos."""
import math, json, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
# Cinzel from https://raw.githubusercontent.com/google/fonts/main/ofl/cinzel/Cinzel%5Bwght%5D.ttf
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Cinzel.ttf')
SS = 4
def font(px, w):
    f = ImageFont.truetype(FONT, px)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f

def line_strip(text, cap_px, length_px, weight, track=None):
    """horizontal RGBA-L mask of text, cap height cap_px, total advance length_px. returns (mask, baseline_y)"""
    size = int(cap_px / 0.70)   # Cinzel cap height ~0.70 em
    f = font(size, weight)
    asc = f.getmetrics()[0]
    # measure natural width
    widths = [f.getlength(c) for c in text]
    nat = sum(widths)
    ink_last = f.getbbox(text[-1])[2]
    if track is None:  # stretch horizontally to fit
        gap = 0; sx = length_px / (nat - widths[-1] + ink_last)
    else:
        sx = 1.0; gap = (length_px - (nat - widths[-1] + ink_last)) / (len(text) - 1)
    W = int((nat + gap * len(text)) + size); H = int(size * 1.4)
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    x = 0; by = int(size * 1.1)
    for c, w in zip(text, widths):
        d.text((x, by), c, font=f, fill=255, anchor='ls'); x += w + gap
    if sx != 1.0: m = m.resize((max(1, int(W * sx)), H), Image.LANCZOS)
    return m, by

def retouch(src, dst, spec):
    im = Image.open(src).convert('RGB'); Wd, Hd = im.size
    # paper estimate: remove dark ink with a max filter, then smooth
    paper = im.filter(ImageFilter.RankFilter(spec.get('maxf', 11), int(spec.get('maxf', 11) ** 2 * spec.get('rank', 0.62)))).filter(ImageFilter.GaussianBlur(spec.get('pblur', 4)))
    ink = tuple(spec['ink'])
    band = Image.new('L', (Wd * SS, Hd * SS), 0); bd = ImageDraw.Draw(band)
    text = Image.new('L', (Wd * SS, Hd * SS), 0)
    for ln in spec['lines']:
        (x0, y0), (x1, y1) = ln['l'], ln['r']
        ang = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0)
        ux, uy = math.cos(ang), math.sin(ang); vx, vy = -uy, ux
        cap = ln['cap']
        # erase band: rectangle from above cap to below baseline
        mt, mb, ml = ln.get('pad', (0.45, 0.35, 0.25))
        pts = []
        for a, b in ((-ml * cap, -(1 + mt) * cap), (L + ml * cap, -(1 + mt) * cap), (L + ml * cap, mb * cap), (-ml * cap, mb * cap)):
            pts.append(((x0 + ux * a + vx * b) * SS, (y0 + uy * a + vy * b) * SS))
        bd.polygon(pts, fill=255)
        if ln['text']:
            m, by = line_strip(ln['text'], cap * SS, L * SS, ln.get('w', 700), ln.get('track'))
            # affine: output (X,Y) -> strip coords
            k = 1.0
            ox, oy = x0 * SS, y0 * SS
            # strip_x = (X-ox)*ux + (Y-oy)*uy ; strip_y = by + (X-ox)*vx + (Y-oy)*vy
            a, b_, c = ux, uy, -(ox * ux + oy * uy)
            d_, e, f_ = vx, vy, by - (ox * vx + oy * vy)
            t = m.transform(text.size, Image.AFFINE, (a, b_, c, d_, e, f_), Image.BICUBIC)
            text = Image.fromarray(__import__('numpy').maximum(__import__('numpy').array(text), __import__('numpy').array(t)))
        for dash in ln.get('dashes', []):
            (p, q) = dash
            bd.line([(p[0] * SS, p[1] * SS), (q[0] * SS, q[1] * SS)], fill=255, width=int(cap * 0.9 * SS))
    for dash in spec.get('dashes', []):
        p, q, wpx = dash
        ex = spec.get('dash_erase', 4)
        bd.line([((p[0] - 4) * SS, p[1] * SS), ((q[0] + 4) * SS, q[1] * SS)], fill=255, width=int(ex * 2 * SS))
        ImageDraw.Draw(text).line([(p[0] * SS, p[1] * SS), (q[0] * SS, q[1] * SS)], fill=255, width=max(1, int(wpx * SS)))
    band = band.resize((Wd, Hd), Image.LANCZOS).filter(ImageFilter.GaussianBlur(spec.get('feather', 2.0)))
    text = text.resize((Wd, Hd), Image.LANCZOS).filter(ImageFilter.GaussianBlur(spec.get('tblur', 0.35)))
    out = Image.composite(paper, im, band)
    out = Image.composite(Image.new('RGB', im.size, ink), out, text)
    out.save(dst, quality=92)
    return out

if __name__ == '__main__':
    specs = json.load(open(sys.argv[1]))
    for name, sp in specs.items():
        retouch('/home/user/meringuesuisse/images/' + sp.get('file', name) + '.jpg', sys.argv[2] + '/' + name + '.jpg', sp)
