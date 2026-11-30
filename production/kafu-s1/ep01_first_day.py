"""كفو — الموسم الأول، الحلقة ١ «أول يوم دوام» (الهوية الجديدة D-20261116-4).
9:16 1080x1920, 30fps, 16.5s body + official end card 3.5s = 20s.
usage: python3 ep01_first_day.py OUTDIR   (run from repo root; needs cairosvg, ffmpeg)
"""
import os, sys, math, subprocess
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "production/kafu-diaries"))
from sprite import sprite  # original Kafu character

FD = os.path.join(HERE, "fonts") + "/"
W, H, FPS = 1080, 1920, 30
BG = (13, 16, 22); L1 = (21, 26, 35); L2 = (30, 37, 49); LN = (42, 50, 64); TX = (238, 241, 246); MU = (154, 164, 181)
HO = (242, 169, 59); HO2 = (247, 200, 119); MINT = (79, 209, 165); VIO = (156, 140, 255); ROSE = (255, 122, 138)
BRN = (58, 50, 41); CY = (34, 211, 238); OFF = (7, 9, 13)

_fc = {}
def px(s, w="Bold"):
    k = ("p", s, w)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + f"IBMPlexSansArabic-{w}.ttf", s, layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]
def rx(s):
    k = ("r", s)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + "ReadexPro-Arabic-Bold.ttf", s, layout_engine=ImageFont.Layout.RAQM)
    return _fc[k]
def head(s, size):
    """Readex Pro for headlines, IBM Plex when Readex lacks a glyph (… ، digits)."""
    return px(size) if any(ch in ".…:٠١٢٣٤٥٦٧٨٩0123456789" for ch in s) else rx(size)
def T(d, xy, s, f, fill, anchor="ra"): d.text(xy, s, font=f, fill=fill, anchor=anchor, direction="rtl", language="ar")
def tw(d, s, f): b = d.textbbox((0, 0), s, font=f, direction="rtl", language="ar"); return b[2] - b[0]

def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def back(t):  # ease-out-back (pop)
    t = max(0.0, min(1.0, t)); c = 1.70158; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def seg(t, a, b): return max(0.0, min(1.0, (t - a) / (b - a)))

# ---------- logo lockup (site logo) ----------
def mark(d, x, y, s):
    d.rounded_rectangle([x, y + s*0.08, x + s, y + s*0.86], int(s*0.2), fill=BRN)
    d.rounded_rectangle([x + s*0.38, y + s*0.86, x + s*0.62, y + s*0.92], int(s*0.02), fill=BRN)
    sw = s*0.09; x0 = x + s*0.33; t = y + s*0.24
    d.rounded_rectangle([x0, t, x0 + sw, y + s*0.72], int(sw/2), fill=CY)
    d.rounded_rectangle([x0, t, x0 + s*0.34, t + s*0.28], int(s*0.14), outline=CY, width=int(sw))
    r = s*0.085; d.ellipse([x + s*0.80 - r, y + s*0.22 - r, x + s*0.80 + r, y + s*0.22 + r], fill=HO)
def lockup(d, x, y, s):
    mark(d, x, y, s); f = px(int(s*0.6)); xx = x + s*1.22
    d.text((xx, y + s*0.47), "Popup", font=f, fill=TX, anchor="lm"); d.text((xx + d.textlength("Popup", font=f), y + s*0.47), "Push", font=f, fill=HO, anchor="lm")

# ---------- layout ----------
SX = [60, 390, 720]; SW, SY0, SY1 = 300, 520, 880           # three menu screens on the wall
KX, KY, KW = 540, 1120, 380                                   # Kafu centre & width
COUNTER = 1252

MENUS = {
    "am": dict(chip="صباح", time="٧:٠٠ ص", band=HO, bg=(255, 244, 221), ink=(40, 30, 18), sub=(120, 96, 60), icon="sun",
               screens=[("القهوة", ["قهوة سعودية", "قهوة مختصة", "شاي كرك"]),
                        ("الفطور", ["فطور الحي", "شكشوكة", "فول وتميس"]),
                        ("عرض الصباح", ["قهوتك", "مع كرواسون"])]),
    "noon": dict(chip="ظهر", time="١٢:٣٠ م", band=HO, bg=L2, ink=TX, sub=MU, icon="sun2",
                 screens=[("الغداء", ["كبسة دجاج", "برجر الحي", "سلطة الموسم"]),
                          ("المشروبات", ["ليمون ونعناع", "عصير برتقال", "لبن"]),
                          ("عرض الغداء", ["وجبة", "مع مشروب"])]),
    "pm": dict(chip="مساء", time="٨:٠٠ م", band=VIO, bg=(18, 20, 40), ink=TX, sub=(176, 168, 230), icon="moon",
               screens=[("السهرة", ["شاي مغربي", "قهوة مختصة", "موهيتو"]),
                        ("الحلى", ["كنافة", "تشيز كيك", "لقيمات"]),
                        ("عرض المساء", ["حلى", "مع مشروبين"])]),
}
ORDER = ["am", "noon", "pm"]

def icon(d, kind, cx, cy, r, col, band=None):
    if kind in ("sun", "sun2"):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
        for k in range(8):
            a = k * math.pi / 4; d.line([cx + math.cos(a)*r*1.35, cy + math.sin(a)*r*1.35, cx + math.cos(a)*r*1.8, cy + math.sin(a)*r*1.8], fill=col, width=max(2, int(r*0.25)))
    else:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 236, 200)); d.ellipse([cx - r*0.25, cy - r*1.1, cx + r*1.45, cy + r*0.6], fill=band)

def screen_content(m, k):
    """one menu screen as an image (SW x SY1-SY0)."""
    sh = SY1 - SY0; im = Image.new("RGB", (SW, sh), m["bg"]); d = ImageDraw.Draw(im)
    title, items = m["screens"][k]
    d.rectangle([0, 0, SW, 92], fill=m["band"])
    T(d, (SW - 24, 46), title, rx(40), BG, "rm")
    if k < 2: icon(d, m["icon"], 44, 46, 17, BG, m["band"])
    if k == 2:  # offer screen
        d.rounded_rectangle([SW/2 - 70, 130, SW/2 + 70, 182], 26, fill=m["band"]); T(d, (SW/2, 156), "عرض", px(32), BG, "mm")
        T(d, (SW/2, 250), items[0], rx(58), m["ink"], "mm"); T(d, (SW/2, 320), items[1], px(40, "SemiBold"), m["sub"], "mm")
    else:
        y = 140
        for it in items:
            d.ellipse([SW - 40, y + 14, SW - 26, y + 28], fill=m["band"])
            T(d, (SW - 52, y + 21), it, px(36, "SemiBold"), m["ink"], "rm")
            y += 78
            d.line([24, y - 18, SW - 24, y - 18], fill=m["sub"] if m["bg"] != L2 else LN, width=1)
    return im
CACHE = {(p, k): screen_content(MENUS[p], k) for p in ORDER for k in range(3)}

def off_screen():
    sh = SY1 - SY0; im = Image.new("RGB", (SW, sh), OFF); d = ImageDraw.Draw(im, "RGBA")
    d.polygon([(SW*0.55, 0), (SW*0.8, 0), (SW*0.3, sh), (SW*0.05, sh)], fill=(255, 255, 255, 10)); return im
OFFIM = off_screen()

# ---------- scene pieces ----------
def room(img, d):
    d.rectangle([0, 470, W, COUNTER], fill=L1)                      # back wall
    for x in range(0, W, 120): d.line([x, 470, x, COUNTER], fill=(24, 30, 40), width=2)
    for i, x in enumerate(SX):                                       # hanging rods + bezels
        d.line([x + 60, 470, x + 60, SY0 - 14], fill=LN, width=4); d.line([x + SW - 60, 470, x + SW - 60, SY0 - 14], fill=LN, width=4)
        d.rounded_rectangle([x - 12, SY0 - 12, x + SW + 12, SY1 + 12], 16, fill=(4, 5, 8), outline=LN, width=3)

def counter(d):
    d.rectangle([0, COUNTER, W, 1350], fill=L2); d.rectangle([0, COUNTER, W, COUNTER + 10], fill=HO)
    d.rectangle([0, 1350, W, H], fill=BG)
    for x in range(40, W, 180): d.rounded_rectangle([x, COUNTER + 30, x + 120, 1330], 12, outline=LN, width=2)

def screens(img, t):
    """menu state over time: off until ON, then am/noon/pm with staggered wipes."""
    ON = 7.4; CUT = {"noon": 9.5, "pm": 11.5}
    for k, x in enumerate(SX):
        if t < ON: img.paste(OFFIM, (x, SY0)); continue
        cur = "am"; prev = None; p = 1.0
        for nxt, tc in CUT.items():
            if t >= tc + k*0.12: prev, cur = cur, nxt
            p = 1.0
        for nxt, tc in CUT.items():
            if tc + k*0.12 <= t < tc + k*0.12 + 0.35: p = ease((t - tc - k*0.12) / 0.35)
        new = CACHE[(cur, k)]
        if prev and p < 1:
            img.paste(CACHE[(prev, k)], (x, SY0)); cw = int(SW * p)
            if cw > 0: img.paste(new.crop((SW - cw, 0, SW, SY1 - SY0)), (x + SW - cw, SY0))
        else:
            img.paste(new, (x, SY0))
        # power-on flash
        f = seg(t, ON + k*0.1, ON + k*0.1 + 0.35)
        if f < 1:
            ov = Image.new("RGB", (SW, SY1 - SY0), (255, 255, 255)); img.paste(Image.blend(CACHE[("am", k)], ov, 1 - f), (x, SY0))

def daypart(t):
    return "pm" if t >= 11.5 else "noon" if t >= 9.5 else "am"

def chips(d, t):
    m = MENUS[daypart(t)]
    # time pill (always) + daypart chips (from screens on)
    fy = 922
    if t < 7.4:
        s = m["time"]; f = px(40); w = tw(d, s, f) + 110
        d.rounded_rectangle([W/2 - w/2, fy - 34, W/2 + w/2, fy + 34], 34, fill=L2, outline=LN, width=2)
        T(d, (W/2 + w/2 - 30, fy), s, f, TX, "rm"); clock(d, W/2 - w/2 + 44, fy, 20, 7.0)
        return
    labels = [MENUS[p]["chip"] for p in ORDER]; f = px(36); cw = 150; gap = 18
    tot = 3*cw + 2*gap + 220; x = W/2 + tot/2
    for p, lab in zip(ORDER, labels):
        on = p == daypart(t); col = MENUS[p]["band"]
        d.rounded_rectangle([x - cw, fy - 32, x, fy + 32], 32, fill=col if on else L2, outline=col if on else LN, width=2)
        T(d, (x - cw/2, fy), lab, f, BG if on else MU, "mm"); x -= cw + gap
    hrs = {"am": 7.0, "noon": 12.5, "pm": 20.0}[daypart(t)]
    s = m["time"]; ft = px(34); d.rounded_rectangle([x - 210, fy - 32, x, fy + 32], 32, fill=L1, outline=LN, width=2)
    T(d, (x - 20, fy), s, ft, TX, "rm"); clock(d, x - 178, fy, 18, hrs)

def clock(d, cx, cy, r, hrs):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=TX, width=3)
    a = (hrs % 12) / 12 * 2 * math.pi - math.pi/2; m = (hrs % 1) * 2 * math.pi - math.pi/2
    d.line([cx, cy, cx + math.cos(a)*r*0.5, cy + math.sin(a)*r*0.5], fill=HO, width=3)
    d.line([cx, cy, cx + math.cos(m)*r*0.8, cy + math.sin(m)*r*0.8], fill=TX, width=2)

def bubble(img, s, x0, y0, tail, p, name=None, fill=TX, ink=BG, size=46):
    if p <= 0: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    f = px(size); w = tw(d, s, f) + 70; h = 96 + (44 if name else 0)
    sc = back(p); cx, cy = x0 + w/2, y0 + h/2
    def S(x, y): return (cx + (x - cx)*sc, cy + (y - cy)*sc)
    a = int(255 * min(1, p*2))
    x1, y1 = S(x0, y0); x2, y2 = S(x0 + w, y0 + h)
    d.rounded_rectangle([x1, y1, x2, y2], int(36*sc), fill=fill + (a,))
    tx, ty = tail; bx = min(max(tx, x0 + 50), x0 + w - 50)
    d.polygon([S(bx - 22, y0 + h - 2), S(bx + 22, y0 + h - 2), S(tx, ty)], fill=fill + (a,))
    if sc > 0.6:
        yy = y0 + 18
        if name: T(d, (x0 + w - 35, yy + 20), name, px(30), HO + (a,) if fill != HO else BG + (a,), "rm"); yy += 44
        T(d, (cx, yy + 30), s, f, ink + (a,), "mm")
    img.paste(lay, (0, 0), lay)

def headline(d, lines, alpha=1.0, y=270, size=74):
    if alpha <= 0: return
    for k, ln in enumerate(lines):
        col = HO if k == len(lines) - 1 else TX
        col = tuple(int(BG[i] + (col[i] - BG[i]) * alpha) for i in range(3))
        T(d, (W - 70, y + (1 - ease(alpha))*24), ln, head(ln, size), col); y += int(size * 1.32)

def caption(d, s, p, y=1395):
    if p <= 0 or not s: return
    f = px(50); w = tw(d, s, f) + 90; off = (1 - ease(p)) * 30
    d.rounded_rectangle([W/2 - w/2, y + off, W/2 + w/2, y + 104 + off], 30, fill=TX)
    T(d, (W/2, y + 52 + off), s, f, BG, "mm")

def header(d, t):
    lockup(d, 70, 120, 70)
    chip = "كفو · الحلقة ١"; fc = px(34); cw = tw(d, chip, fc) + 60; R = W - 70
    d.rounded_rectangle([R - cw, 126, R, 190], 32, fill=L2, outline=HO, width=3); T(d, (R - cw/2, 158), chip, fc, HO, "mm")

def dashboard(img, t, p):
    if p <= 0: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0 = 560 + (1 - ease(p)) * 520; y0 = 975; w, h = 470, 262
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 26, fill=L1 + (250,), outline=HO + (255,), width=3)
    T(d, (x0 + w - 26, y0 + 38), "قهوة الحي", px(34), TX, "rm")
    d.ellipse([x0 + 26, y0 + 30, x0 + 42, y0 + 46], fill=MINT); T(d, (x0 + 50, y0 + 38), "مباشر", px(26, "SemiBold"), MINT, "lm")
    rows = ["شاشة الكاونتر", "شاشة المدخل", "شاشة الجلسات"]
    for k, r in enumerate(rows):
        yy = y0 + 86 + k*58; q = seg(t, 14.3 + k*0.35, 14.6 + k*0.35)
        d.line([x0 + 22, yy - 10, x0 + w - 22, yy - 10], fill=LN, width=1)
        T(d, (x0 + w - 26, yy + 18), r, px(30, "SemiBold"), MU, "rm")
        col = VIO if q >= 1 else LN
        d.rounded_rectangle([x0 + 24, yy, x0 + 150, yy + 38], 19, fill=col)
        if q >= 1:
            T(d, (x0 + 104, yy + 19), "مساء", px(26), BG, "mm")
            d.line([(x0 + 44, yy + 20), (x0 + 52, yy + 28), (x0 + 66, yy + 11)], fill=BG, width=4)
        else: T(d, (x0 + 87, yy + 19), "…", px(26), MU, "mm")
    img.paste(lay, (0, 0), lay)

# ---------- frame ----------
def frame(t):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    header(d, t); room(img, d); screens(img, t); d = ImageDraw.Draw(img); chips(d, t)

    # headline per beat
    if t < 3.6:   headline(d, ["أول يوم دوام في قهوة الحي…", "والشاشات طافية؟"], seg(t, 0.1, 0.6))
    elif t < 7.2: headline(d, ["وصل الموظف الجديد…", "كفو."], seg(t, 3.6, 4.0))
    elif t < 13.2: headline(d, ["الصبح فطور، الظهر غداء،", "والليل سهرة."], seg(t, 7.2, 7.6))
    else:         headline(d, ["من لوحة تحكم واحدة", "أو من جوالك، بلا ريموتات."], seg(t, 13.2, 13.6), size=68)

    # Kafu
    if t >= 3.6:
        rise = ease(seg(t, 3.6, 4.3)); cx = KX
        if t >= 13.2: cx = KX - 220 * ease(seg(t, 13.2, 13.7))
        cy = KY + (1 - rise) * 420
        talking = 0
        if 4.5 <= t < 6.4 or 7.6 <= t < 9.0 or 13.6 <= t < 14.6: talking = int(t * 8) % 2
        if t < 7.2: arms = "wave1" if (4.3 <= t < 6.8 and int(t * 5) % 2 == 0) else ("wave2" if 4.3 <= t < 6.8 else "idle")
        elif t < 13.2:
            arms = "cheer" if any(tc <= t < tc + 0.8 for tc in (7.5, 9.6, 11.6)) else "idle"
        else: arms = "phone" if t < 15.8 else "cheer"
        mouth = "open" if talking else "smile"
        sp = sprite(mouth, arms, False, KW)
        img.paste(sp, (int(cx - sp.width/2), int(cy - sp.height/2)), sp)
        d = ImageDraw.Draw(img)
    counter(d)

    # bubbles
    if 1.2 <= t < 3.6:
        bubble(img, "الزباين على الباب يا جماعة!", 70, 990, (140, 1130), seg(t, 1.2, 1.55), name="أبو سعود")
    if 4.5 <= t < 7.2:
        bubble(img, "خلّها على كفو!", 640, 960, (690, 1080), seg(t, 4.5, 4.85), fill=HO, ink=BG, size=50)
    d = ImageDraw.Draw(img)

    # bottom captions
    if 7.6 <= t < 13.2: caption(d, "المنيو يتبدّل وحده… في وقته.", seg(t, 7.6, 8.0))
    if t >= 13.2:
        dashboard(img, t, seg(t, 13.5, 14.0)); d = ImageDraw.Draw(img)
        caption(d, "وكل الشاشات تتبدّل معاً.", seg(t, 15.4, 15.8))
    return img

def render_body(path, t0, t1):
    tmp = path[:-4] + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    for i in range(int(round(t0*FPS)), int(round(t1*FPS))):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, path)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/kafu_ep01"
    os.makedirs(out, exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[2] == "stills":
        for t in [float(x) for x in sys.argv[3].split(",")]:
            frame(t).save(f"{out}/still_{t:05.2f}.jpg", quality=90)
        sys.exit()
    BODY = 16.5
    render_body(f"{out}/body.mp4", 0, BODY)
    ec = os.path.join(REPO, "reels/newid/endcard_1080x1920.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ec, "-vf", f"fps={FPS},tpad=stop_mode=clone:stop_duration=0.5,format=yuv420p", "-an",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", f"{out}/ec.mp4"], check=True)
    with open(f"{out}/list.txt", "w") as f: f.write(f"file '{out}/body.mp4'\nfile '{out}/ec.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{out}/list.txt", "-c", "copy", f"{out}/video.mp4"], check=True)
    print("video ok")
