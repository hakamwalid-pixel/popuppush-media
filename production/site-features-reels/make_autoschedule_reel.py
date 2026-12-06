"""PopupPush reel «autoschedule» — answer to installer-only competitor reels (Hakam 6 Dec 2026).
Angle: the screen got installed... who changes the menu every day? -> menu changes by itself (site: جدولة تلقائية / المحتوى يتغيّر وحده).
9 s loop, 1080x1920. usage: python3 make_autoschedule_reel.py OUTDIR [stills]  (run from repo root)
"""
import os, sys, math, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_site_reels as M
from make_site_reels import W, H, FPS, DUR, T, tw, px, rx, smooth, mixc, ar, screen_frame, draw_menu_tile
from make_site_reels import BG, L1, L2, LN, TX, MU, HO, MINT

BREAK = [("شكشوكة", 18), ("فول بالزيت", 12), ("بيض وجبن", 15), ("كرك", 6)]
LUNCH = [("كبسة دجاج", 32), ("مندي لحم", 48), ("سلطة الشيف", 19), ("لبن", 5)]
DINNER = [("كلاسيك", 29), ("دبل تشيز", 36), ("سموكي", 34), ("مشروم", 32)]
DRINK = [("لاتيه", 18), ("سبانش", 19), ("كولد برو", 17), ("موكا", 20)]
STATES = [  # (label, clock minutes, menus for 3 screens)
    ("الفطور", 7*60, [("الفطور", BREAK), ("المشروبات الساخنة", DRINK), ("عرض الصباح", [("فطور + كرك", 21), ("شكشوكة + لاتيه", 32)])]),
    ("الغداء", 12*60 + 30, [("الغداء", LUNCH), ("المشروبات", DRINK[:2] + [("عصير طازج", 12), ("ماء", 2)]), ("عرض الغداء", [("كبسة + لبن", 35), ("مندي لشخصين", 89)])]),
    ("العشاء", 19*60, [("العشاء", DINNER), ("المشروبات", DRINK), ("عرض العشاء", [("وجبة كلاسيك", 39), ("تشيز + مشروب", 42)])]),
]
SW_T = [3.0, 6.0, 8.35]  # switch times; last one wraps back to breakfast for a clean loop
SPEC = dict(acc=HO, chip="للمطاعم والكافيهات", kw="شاشات منيو الرياض",
            hook=["الشاشة تركّبت…", "ومن يغيّر المنيو كل يوم؟"],
            note="نركّب ونجهّز في مكانك، والمحتوى يتغيّر وحده.",
            events=[(t, "ding") for t in SW_T])

def state_at(t):
    cur, prev, tch = 0, 0, -9
    for k, s in enumerate(SW_T):
        if t >= s: prev, cur, tch = cur, (k + 1) % 3, s
    return prev, cur, tch

def clock(t):
    # minutes: piecewise-linear between states so the clock runs continuously
    pts = [(0, 6*60 + 50), (3.0, 12*60 + 30), (6.0, 19*60), (8.35, 23*60), (9.0, 24*60 + 6*60 + 50)]
    for (a, ma), (b, mb) in zip(pts, pts[1:]):
        if a <= t <= b: m = ma + (mb - ma)*(t - a)/(b - a); break
    m = int(m) % (24*60); h, mi = divmod(m, 60)
    ap = "ص" if h < 12 else "م"; h12 = h % 12 or 12
    return f"{ar(h12)}:{ar(mi).rjust(2, '٠')} {ap}"

def frame(base, t, spec):
    img = base.copy(); d = ImageDraw.Draw(img)
    prev, cur, tch = state_at(t)
    p = smooth((t - tch)/0.45) if tch > 0 else 1
    # wall clock above screens
    ck = clock(t); fc = rx(46); cw = tw(d, ck, fc) + 90
    d.rounded_rectangle([W/2 - cw/2, 588, W/2 + cw/2, 654], 33, fill=L1, outline=LN, width=2)
    T(d, (W/2 + 18, 621), ck, fc, TX, "mm")
    cx, cy = W/2 - cw/2 + 40, 621
    d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], outline=HO, width=4)
    a = 2*math.pi*t/1.5; d.line([cx, cy, cx + 10*math.sin(a), cy - 10*math.cos(a)], fill=HO, width=4)
    # three tall menu screens
    sw, sh, g = 290, 400, 30; boxes = []
    for i in range(3):
        x1 = W - 95 - i*(sw + g); boxes.append((x1 - sw, 685, x1, 685 + sh))
    for i, bx in enumerate(boxes):
        screen_frame(d, bx)
        tiles = []
        for st in (prev, cur):
            tl = Image.new("RGB", (sw, sh)); ttl, items = STATES[st][2][i]
            draw_menu_tile(tl, (0, 0, sw, sh), ttl, items); tiles.append(tl)
        q = smooth((t - tch - i*0.08)/0.4) if tch > 0 else 1
        img.paste(Image.blend(tiles[0], tiles[1], q) if q < 1 else tiles[1], (int(bx[0]), int(bx[1])))
    d = ImageDraw.Draw(img)
    lab = STATES[cur][0] if p > 0.5 else STATES[prev][0]
    T(d, (W/2, 1122), f"منيو {lab} يظهر في وقته… وحده", px(34, "Bold"), HO, "mm")
    # app card: automatic schedule, active pill follows the clock (no taps)
    x0, y0, x1, y1 = 70, 1160, W - 70, 1360
    d.rounded_rectangle([x0, y0, x1, y1], 30, fill=L1, outline=LN, width=2)
    T(d, (x1 - 32, y0 + 42), "جدولة تلقائية", px(30, "Bold"), MU, "rm")
    d.ellipse([x0 + 30, y0 + 34, x0 + 46, y0 + 50], fill=MINT); d.text((x0 + 58, y0 + 42), "تعمل الآن", font=px(26, "Bold"), fill=MINT, anchor="lm", direction="rtl", language="ar")
    names = ["الفطور", "الغداء", "العشاء"]; bw = (x1 - x0 - 64 - 36)/3
    for k, nm in enumerate(names):
        bx1 = x1 - 32 - k*(bw + 18); bx0 = bx1 - bw
        on = (k == cur)*p + (k == prev)*(1 - p) if prev != cur else (k == cur)*1.0
        d.rounded_rectangle([bx0, y0 + 80, bx1, y1 - 24], 22, fill=mixc(L2, HO, on), outline=LN, width=2)
        T(d, ((bx0 + bx1)/2, (y0 + 80 + y1 - 24)/2), nm, px(32, "Bold"), mixc(TX, BG, on), "mm")
    return img

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    base = M.chrome(SPEC)
    if len(sys.argv) > 2:
        for s in [float(x) for x in sys.argv[2].split(",")]: frame(base, s, SPEC).save(f"{out}/autoschedule_{s:.1f}.jpg", quality=88)
        return
    wav = "/tmp/autoschedule.wav"; M.audio("autoschedule", SPEC["events"], wav)
    tmp = f"{out}/autoschedule.tmp.mp4"
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-shortest", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)): pr.stdin.write(frame(base, i/FPS, SPEC).tobytes())
    pr.stdin.close()
    if pr.wait() == 0: os.replace(tmp, f"{out}/autoschedule.mp4"); print("ok")
    else: print("FAIL")

if __name__ == "__main__": main()
