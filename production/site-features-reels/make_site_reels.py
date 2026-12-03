"""PopupPush site-feature reels (D-20261204-3) — 9 s loops, 1080x1920, new identity.
usage: python3 make_site_reels.py OUTDIR [name,name]   (run from repo root)
Reels: scenes, offers, birthday, soldout, ready, menuwall
"""
import os, sys, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FD = os.path.join(REPO, "production/kafu-s1/fonts/")
W, H, FPS, DUR = 1080, 1920, 30, 9.0
BG = (13, 16, 22); L1 = (21, 26, 35); L2 = (30, 37, 49); LN = (42, 50, 64); TX = (238, 241, 246); MU = (154, 164, 181)
HO = (242, 169, 59); HOL = (247, 200, 119); MINT = (79, 209, 165); VIO = (156, 140, 255); ROSE = (255, 122, 138)
BRN = (58, 50, 41); CY = (34, 211, 238); PITCH = (28, 92, 58); PITCH2 = (33, 104, 66)
_fc = {}
def rx(s):
    k = ("rx", s)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + "ReadexPro-Arabic-Bold.ttf", s, layout_engine=ImageFont.Layout.RAQM); _fc[k]._rx = True
    return _fc[k]
def px(s, w="SemiBold"):
    w = "SemiBold" if w == "Medium" else w
    k = ("px", s, w)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + f"IBMPlexSansArabic-{w}.ttf", s, layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]
from fontTools.ttLib import TTFont
RXCMAP = set(TTFont(FD + "ReadexPro-Arabic-Bold.ttf").getBestCmap())
def fix(s, f):
    if getattr(f, "_rx", False) and any(ord(c) not in RXCMAP for c in s if c != " "): return px(f.size, "Bold")
    return f
def T(d, xy, s, f, fill, anchor="ra"): d.text(xy, s, font=fix(s, f), fill=fill, anchor=anchor, direction="rtl", language="ar")
def tw(d, s, f): b = d.textbbox((0, 0), s, font=fix(s, f), direction="rtl", language="ar"); return b[2] - b[0]
def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def smooth(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def mixc(a, b, p): return tuple(int(x + (y - x) * p) for x, y in zip(a, b))
def ar(n): return str(n).translate(str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩"))

def mark(d, x, y, s):
    d.rounded_rectangle([x, y + s*0.08, x + s, y + s*0.86], int(s*0.2), fill=BRN)
    d.rounded_rectangle([x + s*0.38, y + s*0.86, x + s*0.62, y + s*0.92], int(s*0.02), fill=BRN)
    sw = s*0.09; x0 = x + s*0.33; t = y + s*0.24
    d.rounded_rectangle([x0, t, x0 + sw, y + s*0.72], int(sw/2), fill=CY)
    d.rounded_rectangle([x0, t, x0 + s*0.34, t + s*0.28], int(s*0.14), outline=CY, width=int(sw))
    r = s*0.085; d.ellipse([x + s*0.80 - r, y + s*0.22 - r, x + s*0.80 + r, y + s*0.22 + r], fill=HO)
def lockup(d, x, y, s):
    mark(d, x, y, s); f = px(int(s*0.6), "Bold"); xx = x + s*1.2
    d.text((xx, y + s*0.47), "Popup", font=f, fill=TX, anchor="lm"); d.text((xx + d.textlength("Popup", font=f), y + s*0.47), "Push", font=f, fill=HO, anchor="lm")

def pill(d, cx, cy, text, f, fg, bg, outline=None, pad=34, h=None):
    w = tw(d, text, f) + pad*2; h = h or f.size + 34
    d.rounded_rectangle([cx - w/2, cy - h/2, cx + w/2, cy + h/2], h/2, fill=bg, outline=outline, width=3 if outline else 0)
    T(d, (cx, cy), text, f, fg, "mm"); return w

# ---------------- frame chrome ----------------
def chrome(spec):
    img = Image.new("RGB", (W, H), BG)
    g = Image.new("RGB", (W, H), BG); gd = ImageDraw.Draw(g)
    gd.ellipse([-250, 520, W + 250, 1500], fill=mixc(BG, spec["acc"], 0.16))
    img = g.filter(ImageFilter.GaussianBlur(150)); d = ImageDraw.Draw(img)
    lockup(d, 70, 118, 62)
    f = px(32); cw = tw(d, spec["chip"], f) + 56; R = W - 70
    d.rounded_rectangle([R - cw, 122, R, 178], 28, fill=L2, outline=spec["acc"], width=3)
    T(d, (R - cw/2, 150), spec["chip"], f, spec["acc"], "mm")
    # search keyword
    fk = px(36); kw = spec["kw"]; kwid = tw(d, kw, fk) + 110
    d.rounded_rectangle([R - kwid, 222, R, 290], 34, fill=L1, outline=LN, width=2)
    T(d, (R - 34, 256), kw, fk, TX, "rm")
    cx, cy = R - kwid + 40, 254
    d.ellipse([cx - 13, cy - 13, cx + 9, cy + 9], outline=HO, width=4); d.line([cx + 5, cy + 5, cx + 18, cy + 18], fill=HO, width=5)
    # hook
    lines = spec["hook"]; ts = 92
    while ts > 60 and max(tw(d, l, rx(ts)) for l in lines) > W - 140: ts -= 4
    y = 330
    for k, ln in enumerate(lines):
        T(d, (R, y), ln, rx(ts), HO if k == len(lines) - 1 else TX); y += int(ts * 1.3)
    # bottom row: share + CTA
    fb = rx(40)
    w1 = tw(d, "أرسله لشريكك", fb) + 70
    d.rounded_rectangle([950 - w1, 1388, 950, 1468], 40, fill=L2, outline=HO, width=3)
    T(d, (950 - w1/2, 1428), "أرسله لشريكك", fb, HO, "mm")
    w2 = tw(d, "احجز ديمو مجاني", fb) + 70
    d.rounded_rectangle([70, 1388, 70 + w2, 1468], 40, fill=HO)
    T(d, (70 + w2/2, 1428), "احجز ديمو مجاني", fb, BG, "mm")
    # footer
    d.line([70, 1530, W - 70, 1530], fill=LN, width=2)
    T(d, (R, 1580), "مكانك كله، من تطبيق واحد.", rx(36), TX, "rm")
    d.text((70, 1580), "popuppush.com", font=px(32), fill=MU, anchor="lm")
    if spec.get("note"): T(d, (W/2, 1650), spec["note"], px(30, "Bold"), MU, "mm")
    return img

# ---------------- building blocks ----------------
def screen_frame(d, box):
    x0, y0, x1, y1 = box
    d.rounded_rectangle([x0 - 8, y0 - 8, x1 + 8, y1 + 8], 18, fill=(8, 10, 14), outline=LN, width=3)

def draw_pitch(im, box, t, label, acc):
    x0, y0, x1, y1 = [int(v) for v in box]; w, h = x1 - x0, y1 - y0
    p = Image.new("RGB", (w, h), PITCH); d = ImageDraw.Draw(p)
    n = 8
    for i in range(0, n, 2): d.rectangle([i*w/n, 0, (i+1)*w/n, h], fill=PITCH2)
    lw = max(2, w // 150); wc = (220, 235, 225)
    d.rectangle([w*0.04, h*0.07, w*0.96, h*0.93], outline=wc, width=lw)
    d.line([w/2, h*0.07, w/2, h*0.93], fill=wc, width=lw)
    r = h*0.17; d.ellipse([w/2 - r, h/2 - r, w/2 + r, h/2 + r], outline=wc, width=lw)
    for s in (0, 1):
        xa = w*0.04 if s == 0 else w*0.96 - w*0.14
        d.rectangle([xa, h*0.28, xa + w*0.14, h*0.72], outline=wc, width=lw)
    ph = 2*math.pi*t/DUR
    for k in range(10):
        a = ph + k*0.7; xx = w*(0.15 + 0.07*k) + w*0.03*math.sin(a*2 + k); yy = h*(0.25 + 0.5*((k*37) % 10)/10) + h*0.06*math.cos(a*2 + k*1.3)
        rr = max(3, w // 70); col = (240, 240, 240) if k % 2 else (255, 122, 138)
        d.ellipse([xx - rr, yy - rr, xx + rr, yy + rr], fill=col)
    bx = w*(0.5 + 0.3*math.sin(ph*2)); by = h*(0.5 + 0.25*math.sin(ph*3))
    rb = max(3, w // 90); d.ellipse([bx - rb, by - rb, bx + rb, by + rb], fill=(255, 255, 255))
    if label:
        f = px(max(18, h // 9), "Bold"); lw2 = tw(d, label, f) + 24
        d.rounded_rectangle([w - lw2 - 10, h - f.size - 26, w - 10, h - 10], 10, fill=(13, 16, 22))
        T(d, (w - 10 - lw2/2, h - 18 - f.size/2), label, f, acc, "mm")
    im.paste(p, (x0, y0))

def draw_menu_tile(im, box, title, items, acc=HO, sold=None, sold_p=0.0, cal=False):
    x0, y0, x1, y1 = [int(v) for v in box]; w, h = x1 - x0, y1 - y0
    p = Image.new("RGB", (w, h), L1); d = ImageDraw.Draw(p)
    fs = max(18, int(min(w / 9.5, h / 9)))
    d.rectangle([0, 0, w, fs*2], fill=L2); T(d, (w - 16, fs*1.0), title, rx(int(fs*1.05)), acc, "rm")
    rowh = (h - fs*2.4) / max(1, len(items)); y = fs*2.4
    for name, price in items:
        dim = (name == sold) * sold_p
        col = mixc(TX, (90, 98, 112), dim); pc = mixc(acc, (90, 98, 112), dim)
        T(d, (w - 16, y + rowh*0.38), name, px(fs, "SemiBold"), col, "rm")
        d.text((16, y + rowh*0.38), ar(price), font=px(fs, "Bold"), fill=pc, anchor="lm")
        if cal:
            T(d, (w - 16, y + rowh*0.38 + fs*0.95), f"{ar(price*17 + 60)} سعرة", px(int(fs*0.62), "Medium"), mixc(MU, (70, 78, 92), dim), "rm")
        if dim > 0:
            fz = rx(int(fs*0.95)); sw = tw(d, "نفد", fz) + 28; cx = w*0.45; cy = y + rowh*0.42
            lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            sc = 0.6 + 0.4*ease(sold_p*1.4)
            ld.rounded_rectangle([cx - sw/2*sc, cy - fs*0.75*sc, cx + sw/2*sc, cy + fs*0.75*sc], 10, fill=ROSE + (int(255*dim),))
            if sc > 0.8: T(ld, (cx, cy), "نفد", rx(int(fs*0.95*sc)), BG + (int(255*dim),), "mm")
            p.paste(lay, (0, 0), lay)
        y += rowh
    im.paste(p, (x0, y0))

def app_card(d, box, title, buttons, active, taps, t, acc, extra=None):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, 30, fill=L1, outline=LN, width=2)
    T(d, (x1 - 32, y0 + 44), title, px(32, "Bold"), MU, "rm")
    d.ellipse([x0 + 30, y0 + 32, x0 + 46, y0 + 48], fill=MINT); d.text((x0 + 58, y0 + 40), "PopupPush", font=px(26), fill=MU, anchor="lm")
    n = len(buttons); gap = 18; bw = (x1 - x0 - 64 - gap*(n-1)) / n; by0 = y0 + 76; by1 = y1 - 22
    centers = []
    for i, b in enumerate(buttons):  # RTL: first button on the right
        bx1 = x1 - 32 - i*(bw + gap); bx0 = bx1 - bw
        on = (i == active)
        d.rounded_rectangle([bx0, by0, bx1, by1], 22, fill=acc if on else L2, outline=None if on else LN, width=2)
        f = px(32 if n <= 3 else 27, "Bold"); lines = b.split("\n")
        for k, ln in enumerate(lines):
            T(d, ((bx0 + bx1)/2, (by0 + by1)/2 + (k - (len(lines)-1)/2)*(f.size + 6)), ln, f, BG if on else TX, "mm")
        centers.append(((bx0 + bx1)/2, (by0 + by1)/2))
    return centers

def tap_ring(img, c, t, t0):
    dt = t - t0
    if 0 <= dt <= 0.6:
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
        r = 26 + 70*ease(dt/0.6); a = int(200*(1 - dt/0.6))
        ld.ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], outline=(255, 255, 255, a), width=6)
        if dt < 0.25: ld.ellipse([c[0] - 24, c[1] - 24, c[0] + 24, c[1] + 24], fill=(255, 255, 255, 120))
        img.paste(lay, (0, 0), lay)

def active_at(t, taps, start):
    a = start
    for tt, idx in taps:
        if t >= tt: a = idx
    return a

# ---------------- reels ----------------
MENU_A = [("كلاسيك", 29), ("دبل تشيز", 36), ("سموكي", 34), ("مشروم", 32)]
MENU_B = [("مقرمش", 27), ("سبايسي", 28), ("تندر ٦ قطع", 24), ("رابّ", 21)]
MENU_C = [("ميلك شيك", 15), ("عصير طازج", 12), ("آيس كريم", 9), ("كوكيز", 7)]
MENU_D = [("لاتيه", 18), ("سبانش", 19), ("كولد برو", 17), ("موكا", 20)]

def scenes_state(i, state):
    # 8 screens; state 0 dinner(menu), 1 two matches, 2 one match
    if state == 0: return ("menu", None)
    if state == 1: return ("m1", "رياضة ٥") if i < 5 else ("m2", "رياضة ٢")
    return ("m1", "رياضة ٥")

def r_scenes(base, t, spec):
    img = base.copy(); d = ImageDraw.Draw(img)
    taps = [(2.0, 1), (4.6, 2), (7.0, 0)]
    act = active_at(t, taps, 0)
    # 8 screens grid 4 cols x 2 rows
    gx0, gy0, sw, sh, g = 86, 600, 208, 120, 22
    prev = 0
    boxes = []
    for i in range(8):
        r, c = divmod(i, 4); x1 = W - gx0 - c*(sw + g); x0 = x1 - sw; y0 = gy0 + r*(sh + 46); boxes.append((x0, y0, x0 + sw, y0 + sh))
    # figure transition progress per screen
    seq = [(0.0, 0)] + taps
    for i, bx in enumerate(boxes):
        screen_frame(d, bx)
        cur = 0; pst = 0; tch = -9
        for tt, st in seq:
            if t >= tt + 0.12 + i*0.04: pst, cur, tch = cur, st, tt + 0.12 + i*0.04
        p = smooth((t - tch) / 0.35) if tch > 0 else 1
        tiles = []
        for st in (pst, cur):
            kind, lab = scenes_state(i, st); tile = Image.new("RGB", (sw, sh), L1)
            if kind == "menu": draw_menu_tile(tile, (0, 0, sw, sh), "قائمة العشاء", [("برغر", 29), ("ستيك", 64)])
            else: draw_pitch(tile, (0, 0, sw, sh), t, lab, MINT if kind == "m1" else VIO)
            tiles.append(tile)
        img.paste(Image.blend(tiles[0], tiles[1], p) if p < 1 else tiles[1], (int(bx[0]), int(bx[1])))
    d = ImageDraw.Draw(img)
    # status line
    st_txt = ["وقت العشاء: المنيو على كل الشاشات", "المباراة الأولى على ٥ شاشات · الثانية على ٣", "مباراة واحدة على كل الشاشات"][act]
    T(d, (W/2, 945), st_txt, px(34, "Bold"), [HO, MINT, MINT][act], "mm")
    centers = app_card(d, (70, 1010, W - 70, 1330), "مشاهد جاهزة", ["مباراة واحدة", "مباراتان", "وقت العشاء"],
                       {0: 2, 1: 1, 2: 0}[act], taps, t, spec["acc"])
    for tt, idx in taps: tap_ring(img, centers[{0: 2, 1: 1, 2: 0}[idx]], t, tt)
    return img

def r_offers(base, t, spec):
    img = base.copy(); d = ImageDraw.Draw(img)
    taps = [(1.4, 1), (3.5, 2), (5.5, 3), (7.4, 0)]
    act = active_at(t, taps, 0)
    sx0, sy0, sx1, sy1 = 90, 590, W - 90, 590 + 506
    screen_frame(d, (sx0, sy0, sx1, sy1)); sw, sh = sx1 - sx0, sy1 - sy0
    def layout(m):  # returns match rect inside screen (relative) and overlay kind
        if m == 1: return (0, 0, sw*0.74, sh*0.74)          # L frame: match top-left
        return (0, 0, sw, sh)
    prev = 0; tch = -9
    for tt, idx in taps:
        if t >= tt + 0.15: prev, tch = (act if False else prev), tt + 0.15
    # compute previous & current modes
    seq = [(0.0, 0)] + taps; pm, cm, tc = 0, 0, -9
    for tt, idx in seq:
        if t >= tt + 0.15 and tt > 0: pm, cm, tc = cm, idx, tt + 0.15
    p = smooth((t - tc) / 0.45) if tc > 0 else 1
    ra, rb = layout(pm), layout(cm); mr = [a + (b - a)*p for a, b in zip(ra, rb)]
    scr = Image.new("RGB", (sw, sh), BG)
    # L-frame panel background (behind match)
    lp = (p if cm == 1 else (1 - p) if pm == 1 else 0)
    if lp > 0:
        sd = ImageDraw.Draw(scr)
        sd.rectangle([0, 0, sw, sh], fill=mixc(BG, (52, 36, 14), lp))
        lay = Image.new("RGBA", (sw, sh), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); a = int(255*lp)
        T(ld, (sw - 18, sh*0.10), "بين الشوطين", px(26, "Bold"), MU + (a,), "ra")
        T(ld, (sw - 18, sh*0.18), "المشروب", rx(40), TX + (a,), "ra")
        T(ld, (sw - 18, sh*0.30), "الثالث", rx(40), TX + (a,), "ra")
        T(ld, (sw - 18, sh*0.43), "مجاناً", rx(48), HO + (a,), "ra")
        T(ld, (sw - 24, sh*0.865), "عرض الشوطين: اطلب مشروبين واستمتع بالمباراة", px(30, "Bold"), TX + (a,), "rm")
        scr.paste(lay, (0, 0), lay)
    mw, mh = int(mr[2] - mr[0]), int(mr[3] - mr[1])
    pt = Image.new("RGB", (mw, mh)); draw_pitch(pt, (0, 0, mw, mh), t, "المباراة الأولى", MINT)
    scr.paste(pt, (int(mr[0]), int(mr[1])))
    sd = ImageDraw.Draw(scr)
    # bottom strip
    bp = (p if cm == 2 else (1 - p) if pm == 2 else 0)
    if bp > 0:
        hh = 74; yy = sh - hh*bp
        sd.rectangle([0, yy, sw, sh], fill=HO)
        T(sd, (sw - 24, yy + hh/2), "المشروب الثالث مجاناً - بين الشوطين", rx(34), BG, "rm")
        sd.text((24, yy + hh/2), "PopupPush", font=px(24, "Bold"), fill=BG, anchor="lm")
    cp = (p if cm == 3 else (1 - p) if pm == 3 else 0)
    if cp > 0:
        cw, chh = 250, 140; xx = sw - 24 - cw; yy = 24
        lay = Image.new("RGBA", (sw, sh), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); a = int(255*cp)
        ld.rounded_rectangle([xx, yy, xx + cw, yy + chh], 22, fill=BG + (int(235*cp),), outline=HO + (a,), width=4)
        T(ld, (xx + cw/2, yy + 46), "المشروب الثالث", px(28, "Bold"), TX + (a,), "mm")
        T(ld, (xx + cw/2, yy + 96), "مجاناً", rx(42), HO + (a,), "mm")
        scr.paste(lay, (0, 0), lay)
    img.paste(scr, (sx0, sy0)); d = ImageDraw.Draw(img)
    # timing chips
    f = px(30, "Bold"); xs = W - 90
    for k, c in enumerate(["قبل المباراة", "بين الشوطين", "كل ١٠ دقائق"]):
        wdt = tw(d, c, f) + 44; d.rounded_rectangle([xs - wdt, 1118, xs, 1166], 24, fill=L2, outline=LN, width=2)
        T(d, (xs - wdt/2, 1142), c, f, TX, "mm"); xs -= wdt + 16
    centers = app_card(d, (70, 1185, W - 70, 1365), "شكل العرض", ["المباراة\nفقط", "إطار L", "شريط\nسفلي", "زاوية"], act, taps, t, spec["acc"])
    for tt, idx in taps: tap_ring(img, centers[idx], t, tt)
    return img

def r_birthday(base, t, spec):
    img = base.copy(); d = ImageDraw.Draw(img)
    name = "سارة"; tap = 2.5
    boxes = []; sw, sh, g = 420, 236, 40
    for i in range(4):
        r, c = divmod(i, 2); x1 = W - 100 - c*(sw + g); boxes.append((x1 - sw, 600 + r*(sh + 40), x1, 600 + r*(sh + 40) + sh))
    on = smooth((t - 2.8) / 0.4) * (1 - smooth((t - 6.6) / 0.5))
    content = [("المنيو", MENU_D), ("الحلويات", MENU_C), ("عرض اليوم", [("لاتيه + كوكيز", 22), ("موكا", 20)]), ("المشروبات", MENU_D[:3])]
    for i, bx in enumerate(boxes):
        screen_frame(d, bx)
        a = Image.new("RGB", (sw, sh)); draw_menu_tile(a, (0, 0, sw, sh), content[i][0], content[i][1])
        b = Image.new("RGB", (sw, sh), (40, 22, 52)); bd = ImageDraw.Draw(b)
        for k in range(26):  # confetti
            ph = (t*0.9 + k*0.137) % 1.0; cx = (k*97 % sw); cy = ph*sh*1.1 - 10
            if 0.18*sh < cy < 0.95*sh and 0.12*sw < cx < 0.88*sw: continue
            col = [HO, MINT, VIO, ROSE, CY][k % 5]; rr = 6 + k % 4
            bd.rectangle([cx + 10*math.sin(t*3 + k), cy, cx + 10*math.sin(t*3 + k) + rr, cy + rr*1.6], fill=col)
        T(bd, (sw/2, sh*0.36), "عيد ميلاد سعيد", rx(46), TX, "mm")
        T(bd, (sw/2, sh*0.60), f"يا {name}", rx(58), HO, "mm")
        T(bd, (sw/2, sh*0.84), "كل عام وأنت بخير", px(24, "Bold"), MU, "mm")
        img.paste(Image.blend(a, b, on) if 0 < on < 1 else (b if on >= 1 else a), (int(bx[0]), int(bx[1])))
    d = ImageDraw.Draw(img)
    st = "ثم تعود الشاشات إلى محتواها" if t > 6.6 else ("كل الشاشات تحتفل باسمه" if t > 2.8 else "اكتب الاسم واضغط")
    T(d, (W/2, 1150), st, px(34, "Bold"), HO, "mm")
    # app card: input + button
    x0, y0, x1, y1 = 70, 1200, W - 70, 1360
    d.rounded_rectangle([x0, y0, x1, y1], 30, fill=L1, outline=LN, width=2)
    T(d, (x1 - 32, y0 + 40), "اسم صاحب عيد الميلاد", px(28, "Bold"), MU, "rm")
    fx1 = x1 - 30; fx0 = x0 + 330
    d.rounded_rectangle([fx0, y0 + 70, fx1, y1 - 24], 20, fill=L2, outline=LN, width=2)
    n = 0 if t < 0.9 else min(len(name), int((t - 0.9) / 0.3) + 1)
    if t > 7.3: n = 0
    typed = name[:n]
    if typed: T(d, (fx1 - 24, (y0 + 70 + y1 - 24)/2), typed, rx(40), TX, "rm")
    if (int(t*2) % 2 == 0) and t < 2.5: cxp = fx1 - 26 - (tw(d, typed, rx(40)) if typed else 0); d.line([cxp, y0 + 88, cxp, y1 - 42], fill=HO, width=3)
    bx0, bx1 = x0 + 30, fx0 - 20; by0, by1 = y0 + 70, y1 - 24
    d.rounded_rectangle([bx0, by0, bx1, by1], 20, fill=HO)
    T(d, ((bx0 + bx1)/2, (by0 + by1)/2), "احتفل الآن", rx(34), BG, "mm")
    tap_ring(img, ((bx0 + bx1)/2, (by0 + by1)/2), t, tap)
    return img

def r_soldout(base, t, spec):
    img = base.copy(); d = ImageDraw.Draw(img)
    taps = [(2.0, 1), (6.8, 0)]
    so = smooth((t - 2.2) / 0.4) * (1 - smooth((t - 7.0) / 0.4))
    sw, sh, g = 290, 470, 30; boxes = []
    for i in range(3):
        x1 = W - 95 - i*(sw + g); boxes.append((x1 - sw, 590, x1, 590 + sh))
    menus = [("البرغر", MENU_A), ("الدجاج", MENU_B), ("وجبات", [("وجبة كلاسيك", 39), ("دبل تشيز", 36), ("كلاسيك", 29)])]
    for i, bx in enumerate(boxes):
        screen_frame(d, bx); tile = Image.new("RGB", (sw, sh))
        draw_menu_tile(tile, (0, 0, sw, sh), menus[i][0], menus[i][1], sold="دبل تشيز", sold_p=so, cal=True)
        img.paste(tile, (int(bx[0]), int(bx[1])))
    d = ImageDraw.Draw(img)
    st = "«نفد» على كل الشاشات فوراً" if so > 0.5 else "السعرات معروضة لكل صنف"
    T(d, (W/2, 1110), st, px(34, "Bold"), ROSE if so > 0.5 else HO, "mm")
    act = 1 if so > 0.5 else 0
    x0, y0, x1, y1 = 70, 1160, W - 70, 1360
    d.rounded_rectangle([x0, y0, x1, y1], 30, fill=L1, outline=LN, width=2)
    T(d, (x1 - 32, y0 + 40), "المس صنفاً لتجعله «نفد»", px(28, "Bold"), MU, "rm")
    items = ["كلاسيك", "دبل تشيز", "مقرمش"]; bw = (x1 - x0 - 64 - 36)/3; cen = None
    for i, it in enumerate(items):
        bx1 = x1 - 32 - i*(bw + 18); bx0 = bx1 - bw; on = (i == 1 and act)
        d.rounded_rectangle([bx0, y0 + 76, bx1, y1 - 26], 22, fill=ROSE if on else L2, outline=None if on else LN, width=2)
        T(d, ((bx0 + bx1)/2, (y0 + 76 + y1 - 26)/2), it + (" · نفد" if on else ""), px(32, "Bold"), BG if on else TX, "mm")
        if i == 1: cen = ((bx0 + bx1)/2, (y0 + 76 + y1 - 26)/2)
    for tt, _ in taps: tap_ring(img, cen, t, tt)
    return img

def r_ready(base, t, spec):
    img = base.copy(); d = ImageDraw.Draw(img)
    tap = 2.0
    sx0, sy0, sx1, sy1 = 90, 590, W - 90, 590 + 506; sw, sh = sx1 - sx0, sy1 - sy0
    screen_frame(d, (sx0, sy0, sx1, sy1))
    scr = Image.new("RGB", (sw, sh), L1); sd = ImageDraw.Draw(scr)
    sd.rectangle([0, 0, sw, 80], fill=L2); T(sd, (sw - 30, 40), "الطلبات الجاهزة", rx(40), HO, "rm")
    sd.text((30, 40), "PopupPush", font=px(26, "Bold"), fill=MU, anchor="lm")
    olds = [117, 115, 114, 112]
    shown = smooth((t - 2.3) / 0.4); back = smooth((t - 7.4) / 0.6)
    # big new number panel on the right half
    bigp = shown * (1 - back)
    lx = sw*0.52
    # list on the left
    for k, nmb in enumerate(olds):
        yy = 130 + k*92
        sd.rounded_rectangle([30, yy, lx - 30, yy + 72], 16, fill=L2)
        T(sd, ((30 + lx - 30)/2, yy + 36), ar(nmb), rx(44), TX, "mm")
    # right panel
    sd.rounded_rectangle([lx, 110, sw - 30, sh - 30], 26, fill=mixc(L2, (60, 44, 18), bigp), outline=mixc(LN, HO, bigp), width=4)
    if bigp > 0.02:
        lay = Image.new("RGBA", (sw, sh), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); a = int(255*bigp)
        pulse = 1 + 0.05*math.sin((t - 2.3)*6)
        T(ld, ((lx + sw - 30)/2, 190), "طلبك جاهز", rx(46), TX + (a,), "mm")
        T(ld, ((lx + sw - 30)/2, 315), ar(118), rx(int(130*pulse)), HO + (a,), "mm")
        T(ld, ((lx + sw - 30)/2, 430), "تفضّل إلى الكاونتر", px(30, "Bold"), MU + (a,), "mm")
        scr.paste(lay, (0, 0), lay)
    else:
        T(sd, ((lx + sw - 30)/2, sh/2 + 30), "الطلب التالي…", px(34, "Bold"), MU, "mm")
    img.paste(scr, (sx0, sy0)); d = ImageDraw.Draw(img)
    # sound waves
    if bigp > 0.05:
        cx, cy = W/2, 1150
        for k in range(3):
            ph = ((t*1.6 + k/3) % 1.0); r = 30 + 90*ph; a = int(200*(1 - ph)*bigp)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            ld.arc([cx - r, cy - r*0.6, cx + r, cy + r*0.6], 200, 340, fill=HO + (a,), width=5); img.paste(lay, (0, 0), lay)
        d = ImageDraw.Draw(img); T(d, (W/2, 1170), "«طلبك جاهز ١١٨» بصوت واضح", px(34, "Bold"), HO, "mm")
    else:
        T(d, (W/2, 1170), "الرقم يظهر… ويُنادى بالصوت", px(34, "Bold"), MU, "mm")
    x0, y0, x1, y1 = 70, 1225, W - 70, 1360
    d.rounded_rectangle([x0, y0, x1, y1], 30, fill=L1, outline=LN, width=2)
    T(d, (x1 - 32, (y0 + y1)/2), "المطبخ", px(32, "Bold"), MU, "rm")
    bx0, bx1, by0, by1 = x0 + 30, x1 - 190, y0 + 26, y1 - 26
    on = bigp > 0.5
    d.rounded_rectangle([bx0, by0, bx1, by1], 22, fill=HO if on else L2, outline=None if on else LN, width=2)
    T(d, ((bx0 + bx1)/2, (by0 + by1)/2), "الطلب ١١٨ جاهز" if on else "الطلب التالي جاهز", rx(34), BG if on else TX, "mm")
    tap_ring(img, ((bx0 + bx1)/2, (by0 + by1)/2), t, tap)
    return img

def r_menuwall(base, t, spec):
    img = base.copy(); d = ImageDraw.Draw(img)
    sw, sh, g = 212, 400, 20; boxes = []
    for i in range(4):
        x1 = W - 103 - i*(sw + g); boxes.append((x1 - sw, 610, x1, 610 + sh))
    ad = smooth((t - 2.6) / 0.5) * (1 - smooth((t - 6.6) / 0.5))
    menus = [("البرغر", MENU_A), ("الدجاج", MENU_B), ("المشروبات", MENU_C[:2] + MENU_D[:2]), ("الحلويات", MENU_C)]
    # giant ad canvas across all four
    X0 = boxes[-1][0]; X1 = boxes[0][2]; big = Image.new("RGB", (int(X1 - X0), sh), (40, 26, 10)); bd = ImageDraw.Draw(big)
    for k in range(int(X1 - X0)):
        bd.line([k, 0, k, sh], fill=mixc((52, 34, 12), (24, 18, 30), k/(X1 - X0)))
    cx = (X1 - X0)/2; cy = sh*0.5; rr = 170 + 6*math.sin(t*3)
    bd.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(78, 52, 20))
    # burger graphic (no text) in the middle, crossing gaps
    bd.pieslice([cx - 150, cy - 120, cx + 150, cy + 60], 180, 360, fill=HO)
    bd.rounded_rectangle([cx - 160, cy - 34, cx + 160, cy - 8], 12, fill=MINT)
    bd.rounded_rectangle([cx - 150, cy - 10, cx + 150, cy + 30], 16, fill=(120, 62, 30))
    bd.rounded_rectangle([cx - 155, cy + 28, cx + 155, cy + 48], 10, fill=(250, 210, 80))
    bd.rounded_rectangle([cx - 150, cy + 46, cx + 150, cy + 92], 22, fill=HOL)
    for k in range(9): bd.ellipse([cx - 90 + k*22, cy - 90 + (k % 3)*10, cx - 84 + k*22, cy - 84 + (k % 3)*10], fill=(255, 240, 200))
    for i, bx in enumerate(boxes):
        screen_frame(d, bx)
        a = Image.new("RGB", (sw, sh)); draw_menu_tile(a, (0, 0, sw, sh), menus[i][0], menus[i][1])
        b = big.crop((int(bx[0] - X0), 0, int(bx[0] - X0) + sw, sh)); bd2 = ImageDraw.Draw(b)
        if i == 0:  # rightmost screen: title (text stays inside one screen)
            T(bd2, (sw - 14, 40), "جديدنا", px(26, "Bold"), MU, "ra")
            T(bd2, (sw - 14, 80), "وجبة", rx(46), TX, "ra"); T(bd2, (sw - 14, 140), "العائلة", rx(46), HO, "ra")
            T(bd2, (sw - 14, sh - 70), "٤ برغر · بطاطس", px(22, "Bold"), MU, "ra"); T(bd2, (sw - 14, sh - 40), "٤ مشروبات", px(22, "Bold"), MU, "ra")
        if i == 3:  # leftmost screen: price
            T(bd2, (sw/2, sh*0.40), "٤٩", rx(110), HO, "mm"); T(bd2, (sw/2, sh*0.58), "ريال", rx(38), TX, "mm")
            T(bd2, (sw/2, sh - 50), "عرض اليوم", px(26, "Bold"), MU, "mm")
        img.paste(Image.blend(a, b, ad) if 0 < ad < 1 else (b if ad >= 1 else a), (int(bx[0]), int(bx[1])))
    d = ImageDraw.Draw(img)
    # counter
    T(d, (W/2, 1110), "إعلان واحد عملاق… ثم تعود كل شاشة لقسمها" if ad > 0.3 else "كل شاشة تعرض قسمها", px(34, "Bold"), HO, "mm")
    centers = app_card(d, (70, 1185, W - 70, 1365), "جدار المنيو", ["منيو على\nكل شاشة", "إعلان ممتد\nعلى الكل"], 1 if ad > 0.5 else 0, [], t, spec["acc"])
    tap_ring(img, centers[1], t, 2.4); tap_ring(img, centers[0], t, 6.4)
    return img

SPECS = {
    "scenes": dict(fn=r_scenes, acc=MINT, chip="للمقاهي واللاونجات", kw="شاشات المباريات للكافيه",
                   hook=["مباراتان الليلة", "وعندك ٨ شاشات؟"], note="PopupPush لا يوفّر قنوات ولا بثاً. المباريات تُعرض من اشتراك مكانك.",
                   events=[(2.0, "tap"), (4.6, "tap"), (7.0, "tap")]),
    "offers": dict(fn=r_offers, acc=HO, chip="للمقاهي واللاونجات", kw="شاشة مباريات للكافيه",
                   hook=["عرضك يظهر", "والمباراة مستمرة"], note="PopupPush لا يوفّر قنوات ولا بثاً. المباريات تُعرض من اشتراك مكانك.",
                   events=[(1.4, "tap"), (3.5, "tap"), (5.5, "tap"), (7.4, "tap")]),
    "birthday": dict(fn=r_birthday, acc=VIO, chip="أعياد الميلاد", kw="شاشات عرض كوفي شوب",
                     hook=["عيد ميلاد زبونك الليلة؟", "احتفل به على كل الشاشات"], events=[(2.5, "tap"), (2.8, "party")]),
    "soldout": dict(fn=r_soldout, acc=ROSE, chip="للمطاعم", kw="شاشات منيو الرياض",
                    hook=["الصنف نفد", "والشاشة ما زالت تعرضه؟"], events=[(2.0, "tap"), (6.8, "tap")]),
    "ready": dict(fn=r_ready, acc=HO, chip="للمطاعم", kw="شاشات منيو للمطاعم",
                  hook=["كل زبون يسأل:", "طلبي جاهز؟"], events=[(2.0, "tap"), (2.3, "ding")]),
    "menuwall": dict(fn=r_menuwall, acc=HO, chip="للمطاعم", kw="جدار منيو للمطاعم",
                     hook=["جدار منيو فوق الكاونتر", "مثل كبرى السلاسل"], events=[(2.4, "tap"), (2.6, "whoosh"), (6.4, "tap")]),
}

# ---------------- audio ----------------
SR = 44100
def audio(name, events, path):
    n = int(SR*DUR); mix = np.zeros(n); rng = np.random.default_rng(7)
    def add(sig, at, g):
        i = int(at*SR); j = min(n, i + len(sig))
        if i < n: mix[i:j] += sig[:j - i]*g
    tt = lambda d: np.arange(int(d*SR))/SR
    def env(L, a=0.01, r=0.3):
        e = np.ones(L); ai = max(1, int(a*SR)); ri = min(int(r*SR), L); e[:ai] = np.linspace(0, 1, ai); e[-ri:] *= np.exp(-np.linspace(0, 5, ri)); return e
    bpm = 120; beat = 0.5  # 18 beats in 9 s -> clean loop
    chords = [(220.0, 277.18, 329.63), (196.0, 246.94, 293.66), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66)]
    for b in range(18):
        at = b*beat; c = chords[(b // 4) % 4] if b < 16 else chords[0]
        for h, f in enumerate(c):
            s = np.sin(2*np.pi*f*tt(beat*0.9))*0.5 + np.sin(2*np.pi*2*f*tt(beat*0.9))*0.12
            add(s*env(len(s), 0.02, 0.35), at, 0.05)
        bs = np.sin(2*np.pi*c[0]/2*tt(beat*0.8)); add(bs*env(len(bs), 0.01, 0.3), at, 0.16)
        if b % 2 == 0:
            k = tt(0.16); add(np.sin(2*np.pi*(48 + 80*np.exp(-k*30))*k)*np.exp(-k*20), at, 0.4)
        L = int(0.03*SR); hh = np.diff(rng.standard_normal(L), prepend=0)*np.exp(-np.arange(L)/SR*160)
        add(hh, at + beat/2, 0.05)
    for at, kind in events:
        if kind == "tap":
            k = tt(0.08); add(np.sin(2*np.pi*1400*k)*np.exp(-k*60), at, 0.25)
        elif kind == "ding":
            for f, dl in ((1318.5, 0), (1046.5, 0.22)):
                k = tt(0.9); add((np.sin(2*np.pi*f*k) + 0.3*np.sin(2*np.pi*2*f*k))*np.exp(-k*4), at + dl, 0.22)
        elif kind == "party":
            for m, f in enumerate((523.25, 659.25, 783.99, 1046.5)):
                k = tt(0.4); add(np.sin(2*np.pi*f*k)*np.exp(-k*7), at + m*0.09, 0.16)
        elif kind == "whoosh":
            L = int(0.6*SR); s = rng.standard_normal(L); s = np.convolve(s, np.ones(40)/40, "same")
            add(s*np.sin(np.linspace(0, np.pi, L)), at, 0.5)
    fade = int(0.05*SR); mix[:fade] *= np.linspace(0, 1, fade); mix[-fade:] *= np.linspace(1, 0, fade)
    mix = mix/max(1e-6, np.abs(mix).max())*0.8
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())

def render(name, outdir, stills=None):
    spec = SPECS[name]; base = chrome(spec)
    if stills:
        for s in stills: spec["fn"](base, s, spec).save(f"{outdir}/{name}_{s:.1f}.jpg", quality=88)
        return
    tmp = f"{outdir}/{name}.tmp.mp4"; wav = f"/tmp/{name}.wav"; audio(name, spec["events"], wav)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)):
        p.stdin.write(spec["fn"](base, i/FPS, spec).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, f"{outdir}/{name}.mp4"); print("ok", name)
    else: print("FAIL", name)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    names = sys.argv[2].split(",") if len(sys.argv) > 2 and sys.argv[2] else list(SPECS)
    stills = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
    for nm in names: render(nm, out, stills)
