"""Meringue Suisse premium Instagram renderer: real product photos only, no drawings.
Editorial look: ivory / sage / near-black grounds, the photo in a portrait 'window' with a very slow
push-in, thin serif typography, generous negative space, soft crossfades, quiet end card.

  python3 lux.py reel  <name> out.mp4      # 1080x1920, 30 fps, silent (add Instagram audio)
  python3 lux.py story <name> out.png      # 1080x1920 still; keeps the link-sticker zone free
  python3 lux.py post  <name> outdir       # 1080x1350 slide(s)
  python3 lux.py preview <name> strip.png  # contact strip of a reel
Content lives in CONTENT below (one entry per item of PLAN.md)."""
import sys, os, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
IMG = os.path.join(REPO, 'images') + '/'
FD = os.path.join(REPO, 'marketing', 'reels', 'fonts') + '/'   # run marketing/reels/get-fonts.sh first
W, H, FPS = 1080, 1920, 30

IVORY = (250, 247, 240); CREAM = (243, 238, 228); SAGE_P = (232, 236, 225); SAGE = (95, 109, 82)
SAGE_D = (70, 84, 60); INK = (28, 27, 24); STONE = (122, 118, 108); SWISS = (213, 43, 30)
GROUNDS = {'ivory': (IVORY, INK, SAGE_D, STONE), 'cream': (CREAM, INK, SAGE_D, STONE),
           'sage': (SAGE_P, INK, SAGE_D, STONE), 'ink': (INK, (244, 239, 228), (190, 200, 175), (160, 154, 140))}

def font(kind, size, weight=400):
    p = {'serif': 'CormorantGaramond[wght].ttf', 'serif-i': 'CormorantGaramond-Italic[wght].ttf', 'sans': 'Figtree[wght].ttf'}[kind]
    f = ImageFont.truetype(FD + p, size)
    try: f.set_variation_by_axes([weight])
    except Exception: pass
    return f

def ease(t): t = min(max(t, 0), 1); return 0.5 - 0.5 * math.cos(math.pi * t)
def c01(t): return min(max(t, 0), 1)

_cache = {}
def photo(name):
    if name not in _cache: _cache[name] = Image.open(IMG + name).convert('RGB')
    return _cache[name]

def window(base, name, box, t, dur, focus=(0.5, 0.5), zoom=(1.0, 1.08), drift=(0, 0), radius=0):
    """paste photo `name` into box=(x,y,w,h), slow push-in from zoom[0] to zoom[1] around focus."""
    x, y, w, h = box; im = photo(name); iw, ih = im.size
    k = ease(t / dur) if dur else 0
    z = zoom[0] + (zoom[1] - zoom[0]) * k
    s = max(w / iw, h / ih) * z                     # source pixels -> output pixels
    cw, ch = w / s, h / s                           # crop size in source
    fx, fy = focus[0] * iw + drift[0] * k * iw, focus[1] * ih + drift[1] * k * ih
    cx = min(max(fx - cw / 2, 0), iw - cw); cy = min(max(fy - ch / 2, 0), ih - ch)
    tile = im.transform((w, h), Image.EXTENT, (cx, cy, cx + cw, cy + ch), Image.BICUBIC)
    if radius:
        m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w, h], radius, fill=255)
        base.paste(tile, (x, y), m)
    elif radius == 0 and box[3] > box[2] and False:
        base.paste(tile, (x, y))
    else:
        base.paste(tile, (x, y))

def arch(base, name, box, t, dur, **kw):
    """photo in an arch-topped window (premium patisserie feel)."""
    x, y, w, h = box
    tmp = Image.new('RGB', (w, h)); window(tmp, name, (0, 0, w, h), t, dur, **kw)
    m = Image.new('L', (w * 3, h * 3), 0); d = ImageDraw.Draw(m)
    d.rectangle([0, w * 3 // 2, w * 3, h * 3], fill=255); d.ellipse([0, 0, w * 3, w * 3], fill=255)
    base.paste(tmp, (x, y), m.resize((w, h), Image.LANCZOS))

def ctext(d, s, y, f, col, a=1.0, track=0, cx=W / 2):
    if a <= 0: return
    fill = col + (int(255 * c01(a)),)
    if track:
        tw = sum(d.textlength(c, font=f) for c in s) + track * (len(s) - 1); x = cx - tw / 2
        for c in s: d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + track
    else:
        d.text((cx - d.textlength(s, font=f) / 2, y), s, font=f, fill=fill)

def cross(d, cx, cy, s, a=1.0):
    al = int(255 * c01(a)); r = s / 2
    d.rectangle([cx - r, cy - r, cx + r, cy + r], fill=SWISS + (al,)); a1, b = s * 0.19, s * 0.6
    d.rectangle([cx - a1 / 2, cy - b / 2, cx + a1 / 2, cy + b / 2], fill=(255, 255, 255, al))
    d.rectangle([cx - b / 2, cy - a1 / 2, cx + b / 2, cy + a1 / 2], fill=(255, 255, 255, al))

def type_block(d, u, y, lines, ground, start=0.35, step=0.35, align_cx=W / 2):
    """lines: list of (kind, text) with kind in kicker/title/title-i/body/small. Fades in one by one."""
    bg, fg, accent, muted = GROUNDS[ground]
    spec = {'kicker': (font('sans', 28, 600), accent, 10, 60), 'title': (font('serif', 84, 400), fg, 0, 100),
            'title-i': (font('serif-i', 84, 400), accent, 0, 100), 'big': (font('serif', 110, 400), fg, 0, 126),
            'body': (font('serif-i', 56, 400), muted, 0, 72), 'small': (font('sans', 28, 500), muted, 5, 48)}
    for i, (kind, s) in enumerate(lines):
        f, col, tr, lh = spec[kind]
        a = c01((u - start - i * step) / 0.6); rise = (1 - ease(a)) * 14
        for j, part in enumerate(s.split('\n')):
            ctext(d, part, y + rise, f, col, a, tr, align_cx); y += lh
        y += 14
    return y

def sig(d, y, ground, a=1.0):
    bg, fg, accent, muted = GROUNDS[ground]
    cross(d, W / 2, y, 30, a)
    ctext(d, 'MERINGUE SUISSE', y + 40, font('serif', 40, 500), fg, a, 10)

# ---------------------------------------------------------------- scene types
def scene_title(base, d, u, dur, sc):
    g = sc.get('ground', 'ink')
    yy = sc.get('y', 760)
    type_block(d, u, yy, sc['lines'], g, start=0.3, step=0.45)
    if sc.get('rule', True):
        a = c01((u - 0.2) / 0.8); bg, fg, accent, muted = GROUNDS[g]
        d.line([(W / 2 - 40 * a, yy - 60), (W / 2 + 40 * a, yy - 60)], fill=accent + (int(255 * a),), width=2)

def scene_window(base, d, u, dur, sc):
    g = sc.get('ground', 'ivory'); shape = sc.get('shape', 'rect')
    box = sc.get('box', (110, 230, 860, 1150))
    kw = dict(focus=sc.get('focus', (0.5, 0.5)), zoom=sc.get('zoom', (1.0, 1.08)), drift=sc.get('drift', (0, 0)))
    if shape == 'arch': arch(base, sc['photo'], box, u, dur, **kw)
    else: window(base, sc['photo'], box, u, dur, **kw)
    d2 = ImageDraw.Draw(base, 'RGBA')
    type_block(d2, u, box[1] + box[3] + 80, sc['lines'], g, start=sc.get('tstart', 0.5))

def scene_full(base, d, u, dur, sc):
    window(base, sc['photo'], (0, 0, W, H), u, dur, focus=sc.get('focus', (0.5, 0.5)), zoom=sc.get('zoom', (1.0, 1.07)), drift=sc.get('drift', (0, 0)))
    # soft bottom shade for type
    sh = Image.new('L', (1, H)); [sh.putpixel((0, y), int(sc.get('shade', 185) * c01((y / H - 0.55) / 0.45) ** 1.4)) for y in range(H)]
    base.paste(Image.new('RGB', (W, H), (20, 18, 15)), (0, 0), sh.resize((W, H)))
    d2 = ImageDraw.Draw(base, 'RGBA')
    type_block(d2, u, sc.get('y', 1420), sc['lines'], 'ink', start=sc.get('tstart', 0.6))

def scene_end(base, d, u, dur, sc):
    g = sc.get('ground', 'ivory'); bg, fg, accent, muted = GROUNDS[g]
    a = c01((u - 0.2) / 0.6)
    cross(d, W / 2, 720, 44, a)
    ctext(d, 'MERINGUE SUISSE', 790, font('serif', 64, 500), fg, a, 14)
    ctext(d, sc.get('tag', 'The Art of Swiss Meringue'), 890, font('serif-i', 46, 400), accent, c01((u - 0.6) / 0.6))
    d.line([(W / 2 - 30, 990), (W / 2 + 30, 990)], fill=accent + (int(255 * c01((u - 0.8) / 0.6)),), width=2)
    ctext(d, sc.get('url', 'meringuesuisse.com'), 1030, font('sans', 30, 500), muted, c01((u - 1.0) / 0.6), 6)
    ctext(d, sc.get('foot', 'A Swiss tradition, made by hand in California'), 1100, font('sans', 24, 500), muted, c01((u - 1.2) / 0.6), 3)

KINDS = {'title': scene_title, 'window': scene_window, 'full': scene_full, 'end': scene_end}

def render_scene(sc, u):
    g = sc.get('ground', 'ink' if sc['kind'] in ('title', 'full') else 'ivory')
    base = Image.new('RGB', (W, H), GROUNDS[g][0]); d = ImageDraw.Draw(base, 'RGBA')
    KINDS[sc['kind']](base, d, u, sc['dur'], sc)
    return base

def grade(im):
    """gentle vignette for depth."""
    if not hasattr(grade, 'v'):
        v = Image.new('L', (W // 8, H // 8), 0); dv = ImageDraw.Draw(v)
        for i in range(40):
            k = i / 40; dv.ellipse([-W // 8 * 0.35 + k * W // 16 * 0.6, -H // 8 * 0.25 + k * H // 16 * 0.5,
                                    W // 8 * 1.35 - k * W // 16 * 0.6, H // 8 * 1.25 - k * H // 16 * 0.5], fill=int(255 * k))
        grade.v = v.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(40))
    dark = Image.new('RGB', (W, H), (10, 9, 8))
    return Image.composite(im, Image.blend(im, dark, 0.22), grade.v)

def frame_at(scenes, t, X=0.7):
    acc = 0
    for i, sc in enumerate(scenes):
        if t < acc + sc['dur'] or i == len(scenes) - 1:
            u = t - acc; f = render_scene(sc, u)
            if i + 1 < len(scenes) and u > sc['dur'] - X:   # crossfade into next
                k = (u - (sc['dur'] - X)) / X
                f = Image.blend(f, render_scene(scenes[i + 1], 0.0), ease(k))
            if t < 0.4: f = Image.blend(Image.new('RGB', (W, H), GROUNDS[scenes[0].get('ground', 'ink')][0]), f, t / 0.4)
            return grade(f)
        acc += sc['dur']

def render_reel(scenes, path):
    dur = sum(s['dur'] for s in scenes)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        p.stdin.write(frame_at(scenes, i / FPS).tobytes())
    p.stdin.close(); p.wait()

def render_still(sc, path, size=(W, H)):
    global W, H
    ow, oh = W, H; W, H = size
    try:
        im = grade.__wrapped__(render_scene(sc, 99)) if hasattr(grade, '__wrapped__') else render_scene(sc, 99)
    finally:
        W, H = ow, oh
    im.save(path)

# ---------------------------------------------------------------- content
CONTENT = {
  # Mon Dec 21: launch of the premium direction
  'r01-art': [
    dict(kind='title', dur=3.6, ground='ink', lines=[('kicker', 'MERINGUE SUISSE'), ('title', 'The Art of'), ('title-i', 'Swiss Meringue')]),
    dict(kind='window', dur=3.8, ground='ivory', photo='closeup.jpg', focus=(0.47, 0.6), zoom=(1.05, 1.16),
         lines=[('title', 'Egg whites.'), ('title', 'Sugar.'), ('title-i', 'Patience.')]),
    dict(kind='window', dur=3.6, ground='ink', photo='coffee-closeup.jpg', focus=(0.46, 0.55), zoom=(1.0, 1.08),
         lines=[('kicker', 'COFFEE'), ('body', 'Gentle roasted notes')]),
    dict(kind='window', dur=3.6, ground='ink', photo='choc-closeup.jpg', focus=(0.47, 0.55), zoom=(1.0, 1.08),
         lines=[('kicker', 'CHOCOLATE'), ('body', 'Dusted with cocoa')]),
    dict(kind='window', dur=3.8, ground='cream', photo='box-open.jpg', shape='arch', focus=(0.45, 0.5), zoom=(1.0, 1.06),
         lines=[('title', 'Not just a meringue.'), ('body', 'A little Swiss indulgence.')]),
    dict(kind='end', dur=3.4, ground='ivory'),
  ],
  # Thu Dec 24: Christmas Eve
  'r02-christmas': [
    dict(kind='title', dur=3.4, ground='sage', lines=[('kicker', 'DECEMBER 24'), ('title', 'Christmas Eve,'), ('title-i', 'Swiss style')]),
    dict(kind='window', dur=4.0, ground='ink', photo='gift-set.jpg', focus=(0.5, 0.45), zoom=(1.1, 1.02),
         lines=[('kicker', 'TIED BY HAND'), ('body', 'A little box of something light')]),
    dict(kind='window', dur=3.8, ground='cream', photo='box-closed.jpg', shape='arch', focus=(0.4, 0.5), zoom=(1.0, 1.08),
         lines=[('title', 'Delicate.'), ('title-i', 'Made by hand.')]),
    dict(kind='window', dur=3.6, ground='ink', photo='choc-tied.jpg', focus=(0.3, 0.5), zoom=(1.08, 1.0),
         lines=[('kicker', 'FOR THE TABLE'), ('body', 'With coffee, after dinner')]),
    dict(kind='title', dur=3.4, ground='ivory', lines=[('title-i', 'Frohi Wiehnachte'), ('small', 'MERRY CHRISTMAS')]),
    dict(kind='end', dur=3.4, ground='sage', tag='From our kitchen in Temecula'),
  ],
  # Sun Dec 27: three flavors, full-bleed macros
  'r03-three-flavors': [
    dict(kind='title', dur=3.2, ground='ivory', lines=[('title', 'Three flavors.'), ('title-i', 'One tradition.')]),
    dict(kind='window', dur=3.8, ground='ink', photo='classic.jpg', box=(60, 140, 960, 1300), focus=(0.5, 0.5), zoom=(1.14, 1.04),
         lines=[('kicker', 'CLASSIC'), ('body', 'Pure, light, quietly perfect')]),
    dict(kind='window', dur=3.8, ground='cream', photo='coffee-closeup.jpg', box=(60, 140, 960, 1300), focus=(0.46, 0.5), zoom=(1.04, 1.14),
         lines=[('kicker', 'COFFEE'), ('body', 'Gentle roasted notes')]),
    dict(kind='window', dur=3.8, ground='ink', photo='choc-closeup.jpg', box=(60, 140, 960, 1300), focus=(0.47, 0.5), zoom=(1.14, 1.04),
         lines=[('kicker', 'CHOCOLATE'), ('body', 'Dusted with cocoa')]),
    dict(kind='title', dur=3.2, ground='ink', lines=[('title', 'Which one'), ('title-i', 'is yours?')]),
    dict(kind='end', dur=3.4, ground='cream'),
  ],
  # Tue Dec 29: texture, slow push-ins, one line per card
  'r04-swiss-snow': [
    dict(kind='title', dur=3.2, ground='cream', lines=[('title', 'Light as'), ('title-i', 'Swiss snow')]),
    dict(kind='window', dur=4.2, ground='ivory', photo='closeup.jpg', shape='arch', box=(140, 260, 800, 1000), focus=(0.47, 0.6), zoom=(1.0, 1.22),
         lines=[('title-i', 'Crisp outside.')]),
    dict(kind='window', dur=4.2, ground='sage', photo='classic.jpg', box=(110, 230, 860, 1100), focus=(0.5, 0.55), zoom=(1.0, 1.2),
         lines=[('title-i', 'Delicate within.')]),
    dict(kind='window', dur=4.2, ground='ivory', photo='closeup.jpg', shape='arch', box=(140, 260, 800, 1000), focus=(0.55, 0.45), zoom=(1.35, 1.6),
         lines=[('title-i', 'A little peak, by hand.')]),
    dict(kind='end', dur=3.4, ground='ink'),
  ],
  # Thu Dec 31: New Year's Eve, gentle, all ivory
  'r05-small-pleasures': [
    dict(kind='title', dur=3.4, ground='ivory', lines=[('kicker', 'DECEMBER 31'), ('title', 'To small pleasures'), ('title-i', 'in 2027')]),
    dict(kind='window', dur=4.0, ground='ivory', photo='switzerland.jpg', shape='arch', box=(170, 220, 740, 960), focus=(0.5, 0.4), zoom=(1.0, 1.1),
         lines=[('title-i', 'To where it began.')]),
    dict(kind='window', dur=3.8, ground='ivory', photo='hero.jpg', box=(110, 260, 860, 860), focus=(0.5, 0.5), zoom=(1.08, 1.0),
         lines=[('title-i', 'To slow mornings.')]),
    dict(kind='window', dur=3.8, ground='ivory', photo='coffee-tied.jpg', shape='arch', box=(170, 220, 740, 960), focus=(0.5, 0.5), zoom=(1.0, 1.08),
         lines=[('title-i', 'To good company.')]),
    dict(kind='title', dur=3.4, ground='ivory', lines=[('title', 'Thank you'), ('title-i', 'for a sweet first season.')]),
    dict(kind='end', dur=3.6, ground='ivory', tag='Happy New Year · E guets Nöis!'),
  ],
}
POSTS = {   # 1080x1350 feed images: list of scenes (one per slide)
  'p05-berchtoldstag': [dict(kind='window', dur=1, ground='sage', photo='switzerland.jpg', box=(240, 100, 600, 700), focus=(0.5, 0.45), zoom=(1.0, 1.0),
                             lines=[('kicker', 'JANUARY 2 · BERCHTOLDSTAG'), ('title', 'One more day'), ('title-i', 'to celebrate.')])],
  'p04-chocolate': [dict(kind='window', dur=1, ground='ink', photo='choc-open.jpg', shape='arch', box=(240, 100, 600, 700), focus=(0.33, 0.5), zoom=(1.2, 1.2),
                         lines=[('kicker', 'CHOCOLATE'), ('title', 'Deep and'), ('title-i', 'delicate.')])],
  'p03-swiss-pause': [dict(kind='window', dur=1, ground='sage', photo='box-open.jpg', box=(150, 100, 780, 690), focus=(0.3, 0.45), zoom=(1.2, 1.2),
                           lines=[('kicker', 'THE SWISS PAUSE'), ('title', 'Coffee, and a little'), ('title-i', 'something sweet.')])],
  'p02-keep-crisp': [
    dict(kind='window', dur=1, ground='ivory', photo='box-closed.jpg', shape='arch', box=(240, 110, 600, 760), focus=(0.4, 0.5), zoom=(1.06, 1.06),
         lines=[('kicker', 'KEEP THEM CRISP · 1'), ('title', 'In their original box.'), ('body', 'Closed, just as they arrived.')]),
    dict(kind='window', dur=1, ground='cream', photo='coffee-open.jpg', box=(240, 110, 600, 760), focus=(0.5, 0.5), zoom=(1.06, 1.06),
         lines=[('kicker', 'KEEP THEM CRISP · 2'), ('title', 'Cool and dry.'), ('body', 'Away from humidity and sunlight.')]),
    dict(kind='window', dur=1, ground='sage', photo='choc-open.jpg', shape='arch', box=(240, 110, 600, 760), focus=(0.5, 0.5), zoom=(1.06, 1.06),
         lines=[('kicker', 'KEEP THEM CRISP · 3'), ('title', 'No fridge.'), ('body', 'Room temperature is best.')]),
    dict(kind='window', dur=1, ground='ivory', photo='closeup.jpg', box=(240, 110, 600, 760), focus=(0.47, 0.6), zoom=(1.1, 1.1),
         lines=[('kicker', 'KEEP THEM CRISP · 4'), ('title', 'Within 10 days.'), ('body', 'If they last that long.')]),
  ],
  'p01-not-just': [dict(kind='window', dur=1, ground='ivory', photo='closeup.jpg', shape='arch', box=(215, 120, 650, 830),
                        focus=(0.47, 0.6), zoom=(1.1, 1.1), tstart=-9,
                        lines=[('title', 'Not just a meringue.'), ('body', 'A little Swiss indulgence.')])],
}
STORIES = {
  's08-simple-things': dict(kind='window', dur=1, ground='ivory', photo='hero.jpg', shape='arch', box=(190, 240, 700, 840),
                      focus=(0.45, 0.5), zoom=(1.04, 1.04),
                      lines=[('kicker', '2027'), ('title', 'Here’s to'), ('title-i', 'the simple things.')]),
  's07-new-year': dict(kind='window', dur=1, ground='cream', photo='switzerland.jpg', shape='arch', box=(190, 230, 700, 860),
                      focus=(0.5, 0.4), zoom=(1.04, 1.04),
                      lines=[('kicker', 'HAPPY NEW YEAR'), ('title-i', 'E guets Nöis!'), ('small', 'FROM OUR KITCHEN IN TEMECULA')]),
  's06-poll-coffee-tea': dict(kind='window', dur=1, ground='ivory', photo='coffee-open.jpg', shape='arch', box=(190, 250, 700, 820),
                      focus=(0.33, 0.5), zoom=(1.18, 1.18),
                      lines=[('kicker', 'THE SWISS PAUSE'), ('title', 'Coffee or tea'), ('title-i', 'with your meringue?')]),
  's05-tied-by-hand': dict(kind='window', dur=1, ground='cream', photo='gift-set.jpg', box=(170, 230, 740, 860),
                      focus=(0.5, 0.55), zoom=(1.1, 1.1),
                      lines=[('kicker', 'THE GIFT'), ('title', 'Tied by hand.'), ('body', 'With a little story card from Switzerland.')]),
  's04-four-languages': dict(kind='window', dur=1, ground='ivory', photo='picnic.jpg', shape='arch', box=(270, 170, 540, 620),
                      focus=(0.5, 0.5), zoom=(1.04, 1.04),
                      lines=[('kicker', 'FROM OUR KITCHEN TO YOURS'), ('title', 'Joyeux Noël'), ('title-i', 'Frohi Wiehnachte'),
                             ('title', 'Buon Natale'), ('title-i', 'Bellas festas')]),
  's03-christmas': dict(kind='window', dur=1, ground='sage', photo='gift-set.jpg', shape='arch', box=(190, 250, 700, 820),
                      focus=(0.5, 0.5), zoom=(1.06, 1.06),
                      lines=[('kicker', 'FROHI WIEHNACHTE'), ('title', 'Merry Christmas'), ('title-i', 'from Temecula')]),
  's01-newlook': dict(kind='window', dur=1, ground='ivory', photo='closeup.jpg', shape='arch', box=(190, 330, 700, 900),
                      focus=(0.47, 0.6), zoom=(1.12, 1.12),
                      lines=[('kicker', 'A NEW CHAPTER'), ('title', 'The Art of'), ('title-i', 'Swiss Meringue'), ('small', 'DISCOVER OUR NEW HOME')]),
  's02-poll-flavor': dict(kind='window', dur=1, ground='cream', photo='classic.jpg', shape='arch', box=(190, 250, 700, 820),
                      focus=(0.5, 0.55), zoom=(1.05, 1.05),
                      lines=[('kicker', 'THREE FLAVORS'), ('title', 'Your flavor?'), ('small', 'CLASSIC · COFFEE · CHOCOLATE')]),
}

if __name__ == '__main__':
    mode, name, out = sys.argv[1], sys.argv[2], sys.argv[3]
    if mode == 'reel': render_reel(CONTENT[name], out)
    elif mode == 'story': render_scene(STORIES[name], 99).save(out)
    elif mode == 'post':
        os.makedirs(out, exist_ok=True); H = 1350
        for i, sc in enumerate(POSTS[name], 1):
            im = render_scene(sc, 99); d = ImageDraw.Draw(im, 'RGBA')
            cross(d, W / 2, 1268, 22); im.save(os.path.join(out, f'{name}-{i}.png'))
    elif mode == 'preview':
        sc = CONTENT[name]; ts = []; acc = 0
        for s in sc: ts.append(acc + s['dur'] * 0.8); acc += s['dur']
        ims = [frame_at(sc, t).resize((270, 480)) for t in ts]
        c = Image.new('RGB', (280 * len(ims), 480), 'white')
        for i, im in enumerate(ims): c.paste(im, (i * 280, 0))
        c.save(out)
