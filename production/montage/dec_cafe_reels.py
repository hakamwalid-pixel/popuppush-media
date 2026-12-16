import os, sys, subprocess, math
# المونتير — ٣ ريلز إعادة صنع بصوت (طلبات المحتوى ١٤–١٥ ديسمبر، نفس قواعد دفعة ١٤ ديسمبر + D-20261213-3):
#   birthday ← نشر ٢٠٢٦-١٢-٢٥ «عيد ميلاده… والشاشات صامتة؟» (AIDA، أعياد الميلاد — كافيهات، 463909509)
#   prayer   ← نشر ٢٠٢٦-١٢-٢٧ «أذّن… ومن يوقف الشاشات؟» (BAB، وقت الصلاة في كل الفروع، 463910600) — صوت هوا خفيف بس
#   hotel    ← نشر ٢٠٢٦-١٢-٢٨ «ماذا تعرض شاشات فندقك الآن؟» (AIDA، كل شاشة بمحتواها في وقته — فنادق، 463910617)
# من جذر الريبو: python3 production/montage/dec_cafe_reels.py <reel> keys [t ...] | render
# المصدر: popuppush.com (/areas/popuppush-marketing-core.md). بدون ساعة ولا سعر ولا وجوه ولا آية ولا صوت أذان ولا لحن.
# «سارة» = اسم مثال عام مكتوب بالطلب. المنطقة الآمنة x 70–950 · y 220–1600 (D-20261209-6).
ROOT = os.getcwd()
_src = open(os.path.join(ROOT, 'production/montage/dec_sector_reels.py')).read()
exec(_src.split('# ───────────────────────── ٢٢ ديسمبر')[0])   # helpers: screen/phone/small_screens/qmarks/glow/head/end_block/...
DUR = 10.0
END = 6.9
SC = (150, 640, 720, 405)

def menu_scr(x, y, w, h, tt, dim=False):
    k = w / 720
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{"#141921" if dim else "#1B2230"}"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{8*k:.1f}" fill="{DIM if dim else HN}"/>'
    s += t(x + w / 2, y + 80 * k, 'المنيو', 50 * k, DIM if dim else TX, 800)
    for i, lbl in enumerate(['قهوة سعودية', 'لقيمات', 'تميس']):
        ry = y + 120 * k + i * 86 * k
        s += f'<rect x="{x+60*k:.1f}" y="{ry:.1f}" width="{w-120*k:.1f}" height="{66*k:.1f}" rx="{14*k:.1f}" fill="{L2}" opacity="{0.5 if dim else 1}"/>'
        s += t(x + w / 2, ry + 45 * k, lbl, 32 * k, DIM if dim else T2, 600)
    return s

def confetti(x, y, w, h, tt, seed=0):
    s = ''; cols = [HN, MINT, "#9C8CFF", RED, "#F7C877"]
    for i in range(26):
        u = ((i * 97 + seed * 31) % 100) / 100
        rx = x + (u * 0.16 if i % 2 else 0.84 + u * 0.16) * w
        sp = 0.35 + ((i * 53) % 10) / 20
        ry = y + ((tt * sp + i * 0.137) % 1) * h
        rot = (tt * 200 + i * 40) % 360
        sz = max(4, w / 60)
        s += f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{sz:.1f}" height="{sz*1.8:.1f}" fill="{cols[i%5]}" transform="rotate({rot:.0f} {rx:.1f} {ry:.1f})"/>'
    return s

def bday_scr(x, y, w, h, tt, uid='b'):
    k = w / 720
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#2A2140"/>'
    s += f'<defs><clipPath id="{uid}cf"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#{uid}cf)">' + confetti(x, y, w, h, tt) + '</g>'
    s += t(x + w / 2, y + 150 * k, 'كل عام وأنتِ بخير', 62 * k, TX, 700)
    s += t(x + w / 2, y + 315 * k, 'يا سارة', 120 * k, HN, 800)
    return s

def cake(cx, cy, tt):
    fl = 1 + 0.15 * math.sin(tt * 17) + 0.08 * math.sin(tt * 29)
    return (f'<ellipse cx="{cx}" cy="{cy+92}" rx="260" ry="30" fill="#1E2531"/>'
            f'<rect x="{cx-330}" y="{cy+92}" width="660" height="24" rx="10" fill="#2A3240"/>'
            f'<ellipse cx="{cx}" cy="{cy+82}" rx="130" ry="16" fill="#3A4252"/>'
            f'<rect x="{cx-100}" y="{cy}" width="200" height="80" rx="18" fill="#C98A3A"/>'
            f'<rect x="{cx-100}" y="{cy}" width="200" height="24" rx="12" fill="#F7C877"/>'
            f'<rect x="{cx-6}" y="{cy-50}" width="12" height="50" rx="4" fill="{MINT}"/>'
            f'<ellipse cx="{cx}" cy="{cy-66}" rx="{10*fl:.1f}" ry="{20*fl:.1f}" fill="{HN}"/>'
            f'<ellipse cx="{cx}" cy="{cy-62}" rx="5" ry="10" fill="#FFF3D6"/>'
            f'<circle cx="{cx}" cy="{cy-62}" r="48" fill="{HN}" opacity="0.12"/>')

def bday_phone(tt):
    t_in, t_tap, t_out = 2.95, 4.0, 4.45
    if tt < t_in or tt > t_out + 0.5: return ''
    dy = 600 * (1 - ease((tt - t_in) / 0.45)) + 1300 * ease((tt - t_out) / 0.45)
    x, y, w, h = 330, 600, 360, 720
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="46" fill="#1A1F28" stroke="#3A4252" stroke-width="4"/>'
         f'<rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" rx="34" fill="#0A0D12"/>'
         + t(x + w / 2, y + 66, 'تطبيق PopupPush', 22, T2, 600) + t(x + w / 2, y + 122, 'عيد ميلاد', 34, TX, 800))
    s += f'<rect x="{x+36}" y="{y+170}" width="{w-72}" height="110" rx="22" fill="{L2}" stroke="{HN}" stroke-width="2"/>'
    s += t(x + w - 60, y + 205, 'الاسم', 20, T2, 600, "start")
    nm = 'سارة'; n = min(4, max(0, int((tt - 3.3) / 0.12) + 1)) if tt >= 3.3 else 0
    if n: s += t(x + w / 2, y + 258, nm[:n], 36, TX, 800)
    on = tt >= t_tap
    s += (f'<rect x="{x+36}" y="{y+330}" width="{w-72}" height="88" rx="44" fill="{HN if on else L2}" stroke="{LN}" stroke-width="2"/>'
          + t(x + w / 2, y + 388, 'احتفل الآن', 32, BG if on else TX, 800))
    s += tap_ring(tt, t_tap, x + 36, y + 330, w - 72, 88, 44)
    return f'<g transform="translate(0,{dy:.1f})">{s}</g>'

# ───────────────────────── ٢٥ ديسمبر: عيد الميلاد ─────────────────────────
def birthday_body(tt):
    x, y, w, h = SC
    b = base(900) + logo(tt, 2.8)
    if tt < 3.0:
        z = 1 + 0.05 * ease(tt / 2.9)
        sc = screen(x, y, w, h, menu_scr(x, y, w, h, tt, dim=True), stand=False)
        sc += f'<rect x="0" y="560" width="1080" height="560" fill="{BG}" opacity="0.25"/>'
        sc += glow(400, 1150, 220, 200, RED, 0.06 + 0.04 * math.sin(tt * 4))
        sc += cake(510, 1250, tt)
        dim = 0.97 * ease((tt - 2.95) / 0.4)
        b += grp(sc, 840, 840, z) + f'<rect width="1080" height="1920" fill="{BG}" opacity="{dim:.3f}"/>'
    if tt >= 4.4:
        a = ease((tt - 4.4) / 0.3); m = ease((tt - END) / 0.6)
        ss = small_screens(tt, 4.55, ['الشاشة الثالثة', 'الشاشة الثانية', 'الشاشة الأولى'],
                           lambda X, Y, W, H: menu_scr(X, Y, W, H, tt, True),
                           lambda X, Y, W, H: bday_scr(X, Y, W, H, tt, f'b{X}'), 'bb')
        # المنيو يرجع بوقته — مسح عسلي ٦٫٠
        p = ease((tt - 6.0) / 0.6)
        if p > 0:
            for i in range(3):
                X = 95 + i * 285; Y = 760
                ss += wiped(f'br{i}', X, Y, 250, 156, '', menu_scr(X, Y, 250, 156, tt), p)
        ss += f'<g opacity="{1-ease((tt-END)/0.4):.3f}">' + cake(510, 1180, tt) + '</g>'
        b += f'<g opacity="{a:.3f}">' + grp(ss, 900, 900 - 130 * m, 1.0 - 0.1 * m) + '</g>'
    b += bday_phone(tt)
    b += head(tt, 0, 2.8, [('عيد ميلاده…', TX, 100), ('والشاشات صامتة؟', HN, 92)], y0=410, step=115)
    b += head(tt, 3.0, 5.1, [('اكتب الاسم', TX, 92), ('واضغط', HN, 92)], y0=400, step=108)
    b += head(tt, 5.3, END - 0.2, [('احتفل بضيفك', TX, 88), ('على كل الشاشات', HN, 84)], y0=400, step=105)
    b += head(tt, END + 0.1, None, [('ثم يعود المنيو', TX, 80), ('في وقته', HN, 80)], y0=330, step=94)
    b += end_block(tt, END, 'غداً: بين الشوطين… وعرضك لم يظهر؟', 'أرسله لشريكك', 1105, 1150)
    return b

# ───────────────────────── ٢٧ ديسمبر: وقت الصلاة ─────────────────────────
def minaret(cx, by, s, col):
    # مئذنة نجدية مربّعة متدرّجة + هلال صغير (أيقونة مسطّحة)
    return (f'<g transform="translate({cx},{by}) scale({s})" fill="{col}">'
            f'<path d="M-34 0 v-120 h68 v120z"/><path d="M-26 -120 v-60 h52 v60z"/><path d="M-18 -180 v-40 h36 v40z"/>'
            f'<path d="M-34 -120 h-6 v-8 h80 v8 h-6z"/><path d="M-26 -180 h-5 v-7 h62 v7 h-5z"/>'
            + ''.join(f'<rect x="{-30+i*12}" y="-232" width="7" height="12"/>' for i in range(6))
            + f'<rect x="-8" y="-90" width="16" height="30" rx="8" fill="{BG}"/><rect x="-6" y="-160" width="12" height="22" rx="6" fill="{BG}"/>'
            f'<path d="M0 -290 a24 24 0 1 0 18 40 a19 19 0 1 1 -18 -40z"/></g>')

def promo_scr(x, y, w, h, tt):
    k = w / 720
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#3A3229"/>'
    sh = (tt * 0.6) % 1.6 - 0.3
    s += f'<rect x="{x + w*sh:.1f}" y="{y}" width="{w*0.12:.1f}" height="{h}" fill="#F7C877" opacity="0.12"/>'
    s += f'<circle cx="{x+60*k:.1f}" cy="{y+h-60*k:.1f}" r="{40*k:.1f}" fill="#9C8CFF" opacity="0.35"/><circle cx="{x+w-60*k:.1f}" cy="{y+h-60*k:.1f}" r="{40*k:.1f}" fill="{MINT}" opacity="0.25"/>'
    s += t(x + w / 2, y + 150 * k, 'عرض المساء', 74 * k, HN, 800)
    s += t(x + w / 2, y + 245 * k, 'قهوة سعودية + تمر', 44 * k, TX, 700)
    return s

def prayer_scr(x, y, w, h, tt):
    k = w / 720
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#10141B"/>'
    s += minaret(x + w / 2, y + 190 * k, 0.5 * k, "#4A5468")
    s += t(x + w / 2, y + 330 * k, 'وقت الصلاة', 96 * k, T2, 800)
    return s

def prayer_body(tt):
    x, y, w, h = SC
    b = base(900) + logo(tt, 2.8)
    if tt < 3.0:
        z = 1 + 0.05 * ease(tt / 2.9)
        sc = glow(x, y, w, h, HN, 0.08) + screen(x, y, w, h, promo_scr(x, y, w, h, tt), stand=True)
        ia = ease((tt - 0.35) / 0.5)
        sc += f'<g opacity="{ia:.3f}">' + minaret(510, 1400, 0.9 + 0.05 * ia, "#3A4252") + '</g>'
        qa = ease((tt-0.6)/0.4)
        for k2, qx in enumerate([300, 720]):
            o = (tt * 0.7 + k2 / 2) % 1
            sc += f'<g opacity="{qa*0.85*math.sin(math.pi*o):.3f}">' + t(qx, 1330 - 60 * o, '؟', 90, RED, 800) + '</g>'
        dim = 0.97 * ease((tt - 2.95) / 0.4)
        b += grp(sc, 840, 840, z) + f'<rect width="1080" height="1920" fill="{BG}" opacity="{dim:.3f}"/>'
    if tt >= 3.0:
        a = ease((tt - 3.0) / 0.3); m = ease((tt - END) / 0.6)
        names = ['الفرع الثالث', 'الفرع الثاني', 'الفرع الأول']
        ss = ''
        for i, nm in enumerate(names):
            X, Y, W, H = 95 + i * 285, 760, 250, 156
            p1 = ease((tt - 3.2 - i * 0.22) / 0.6)
            p2 = ease((tt - 5.3 - i * 0.22) / 0.6)
            inner = wiped(f'pa{i}', X, Y, W, H, promo_scr(X, Y, W, H, tt), prayer_scr(X, Y, W, H, tt), p1, col=T2)
            if p2 > 0: inner = wiped(f'pb{i}', X, Y, W, H, inner, menu_scr(X, Y, W, H, tt), p2)
            ss += screen(X, Y, W, H, inner, stand=False) + t(X + W / 2, Y + H + 56, nm, 26, T2, 600)
            ss += f'<g opacity="{ease((tt - 3.8 - i*0.22)/0.3):.3f}">' + check(X + W - 6, Y - 6, 22) + '</g>'
        ss += f'<g opacity="{ease((tt-3.4)/0.5)*(1-ease((tt-5.2)/0.4)):.3f}">' + minaret(510, 1300, 0.7, "#2A3240") + '</g>'
        b += f'<g opacity="{a:.3f}">' + grp(ss, 900, 900 - 130 * m, 1.0 - 0.1 * m) + '</g>'
    b += head(tt, 0, 2.8, [('أذّن…', TX, 104), ('ومن يوقف الشاشات؟', HN, 86)], y0=460, step=112)
    b += head(tt, 3.0, 5.1, [('تتوقف وحدها', TX, 92), ('وقت الصلاة', HN, 92)], y0=400, step=108)
    b += head(tt, 5.3, END - 0.2, [('وتعود', TX, 92), ('بعدها', HN, 92)], y0=400, step=108)
    b += head(tt, END + 0.1, None, [('في كل الفروع', TX, 80), ('دون أن تلمسها', HN, 80)], y0=330, step=94)
    b += end_block(tt, END, 'غداً: ماذا تعرض شاشات فندقك؟', 'أرسله لمدير الفرع', 1105, 1150)
    return b

# ───────────────────────── ٢٨ ديسمبر: الفندق ─────────────────────────
def welcome_scr(x, y, w, h, tt):
    k = w / 720
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1B2230"/><rect x="{x}" y="{y}" width="{w}" height="{8*k:.1f}" fill="{HN}"/>'
    sh = (tt * 0.6) % 1.6 - 0.3
    s += f'<rect x="{x + w*sh:.1f}" y="{y}" width="{w*0.12:.1f}" height="{h}" fill="#F7C877" opacity="0.10"/>'
    s += t(x + w / 2, y + 175 * k, 'أهلاً بكم', 92 * k, HN, 800)
    s += f'<text x="{x + w/2:.1f}" y="{y + 290*k:.1f}" text-anchor="middle" font-family="Readex Pro" font-weight="700" font-size="{64*k:.1f}" fill="{TX}">Welcome</text>'
    return s

def off_scr(x, y, w, h, tt):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#05070A"/>'

def sun(cx, cy, r, col):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>'
    for i in range(8):
        a = i * math.pi / 4
        s += f'<line x1="{cx+math.cos(a)*r*1.35:.1f}" y1="{cy+math.sin(a)*r*1.35:.1f}" x2="{cx+math.cos(a)*r*1.75:.1f}" y2="{cy+math.sin(a)*r*1.75:.1f}" stroke="{col}" stroke-width="{r*0.22:.1f}" stroke-linecap="round"/>'
    return s

def moon(cx, cy, r, col):
    return f'<path d="M{cx+r*0.3:.1f} {cy-r:.1f} a{r} {r} 0 1 0 {r*0.7:.1f} {r*1.55:.1f} a{r*0.8:.1f} {r*0.8:.1f} 0 1 1 {-r*0.7:.1f} {-r*1.55:.1f}z" fill="{col}"/>'

def food_scr(x, y, w, h, tt, night=False):
    k = w / 720
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{"#1D1A2E" if night else "#2A2418"}"/>'
    s += (moon(x + w / 2, y + 120 * k, 56 * k, "#9C8CFF") if night else sun(x + w / 2, y + 120 * k, 44 * k, HN))
    s += t(x + w / 2, y + 300 * k, 'عروض المساء' if night else 'الفطور', 80 * k, TX, 800)
    return s

def event_scr(x, y, w, h, tt):
    k = w / 720
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#162129"/>'
    s += f'<rect x="{x+w/2-70*k:.1f}" y="{y+50*k:.1f}" width="{140*k:.1f}" height="{120*k:.1f}" rx="{16*k:.1f}" fill="none" stroke="{MINT}" stroke-width="{10*k:.1f}"/>'
    s += f'<rect x="{x+w/2-70*k:.1f}" y="{y+50*k:.1f}" width="{140*k:.1f}" height="{34*k:.1f}" fill="{MINT}"/>'
    s += t(x + w / 2, y + 300 * k, 'فعاليات اليوم', 76 * k, TX, 800)
    return s

def hotel_body(tt):
    x, y, w, h = SC
    b = base(900) + logo(tt, 2.8)
    if tt < 3.0:
        z = 1 + 0.05 * ease(tt / 2.9)
        p = ease((tt - 1.1) / 0.5)
        inner = wiped('h0', x, y, w, h, welcome_scr(x, y, w, h, tt), off_scr(x, y, w, h, tt), p, col=RED)
        sc = glow(x, y, w, h, HN if p < 0.5 else RED, 0.12) + screen(x, y, w, h, inner, stand=True)
        if p > 0.5: sc += f'<g opacity="{ease((tt-1.6)/0.3):.3f}">' + qmarks(tt, 1300) + '</g>'
        dim = 0.97 * ease((tt - 2.95) / 0.4)
        b += grp(sc, 840, 840, z) + f'<rect width="1080" height="1920" fill="{BG}" opacity="{dim:.3f}"/>'
    if tt >= 3.0:
        a = ease((tt - 3.0) / 0.3); m = ease((tt - END) / 0.6)
        ss = ''
        scr = [('القاعة', event_scr), ('المطعم', None), ('الاستقبال', welcome_scr)]
        for i, (nm, fn) in enumerate(scr):
            X, Y, W, H = 95 + i * 285, 760, 250, 156
            j = 2 - i  # الاستقبال أول (يمين) ثم المطعم ثم القاعة
            p1 = ease((tt - 3.2 - j * 0.45) / 0.55)
            new = (lambda X, Y, W, H: food_scr(X, Y, W, H, tt)) if fn is None else (lambda X, Y, W, H, fn=fn: fn(X, Y, W, H, tt))
            inner = wiped(f'ha{i}', X, Y, W, H, off_scr(X, Y, W, H, tt), new(X, Y, W, H), p1)
            if fn is None:
                p2 = ease((tt - 5.5) / 0.6)
                if p2 > 0: inner = wiped('hn', X, Y, W, H, inner, food_scr(X, Y, W, H, tt, True), p2, col="#9C8CFF")
            ss += screen(X, Y, W, H, inner, stand=False) + t(X + W / 2, Y + H + 56, nm, 26, T2, 600)
            ss += f'<g opacity="{ease((tt - 3.8 - j*0.45)/0.3):.3f}">' + check(X + W - 6, Y - 6, 22) + '</g>'
        # شمس ← قمر
        q = ease((tt - 5.4) / 0.6); fo = 1 - ease((tt - END) / 0.4)
        ss += f'<g opacity="{fo*(1-q)*ease((tt-3.6)/0.4):.3f}">' + sun(510, 1130, 40, HN) + '</g>'
        ss += f'<g opacity="{fo*q:.3f}">' + moon(510, 1130, 48, "#9C8CFF") + '</g>'
        b += f'<g opacity="{a:.3f}">' + grp(ss, 900, 900 - 130 * m, 1.0 - 0.1 * m) + '</g>'
    b += head(tt, 0, 2.8, [('ماذا تعرض', TX, 100), ('شاشات فندقك الآن؟', HN, 84)], y0=410, step=115)
    b += head(tt, 3.0, 5.1, [('كل شاشة', TX, 92), ('بمحتواها', HN, 92)], y0=400, step=108)
    b += head(tt, 5.3, END - 0.2, [('وفي وقته', TX, 92), ('صباحاً ومساءً', HN, 88)], y0=400, step=108)
    b += head(tt, END + 0.1, None, [('كل شيء يتبدّل', TX, 80), ('وحده في وقته', HN, 80)], y0=330, step=94)
    b += end_block(tt, END, 'غداً: فرعك الجديد يفتح قريباً؟', 'أرسله لمدير الفندق', 1105, 1150)
    return b

REELS = {
    'birthday': (birthday_body, 'PopupPush_birthday_reel', dict(wh=[2.95, 4.55, 6.0, END], tk=[4.0], dg=[5.1])),
    'prayer':   (prayer_body,   'PopupPush_prayer_time_reel', dict(wh=[], tk=[], dg=[])),
    'hotel':    (hotel_body,    'PopupPush_hotel_screens_reel', dict(wh=[1.1, 3.2, 5.5, END], tk=[], dg=[3.9])),
}

if __name__ == '__main__':
    name, mode = sys.argv[1], sys.argv[2]
    body, fname, sfx = REELS[name]
    frame = lambda tt: looped(body, tt, DUR)
    out = os.path.join(ROOT, 'reels/2026-12'); os.makedirs(out, exist_ok=True)
    if mode == 'keys':
        for tt in [float(a) for a in (sys.argv[3:] or ['0.0', '4.6', '8.8'])]:
            png(frame(tt), f'/tmp/{name}_{tt}.png')
    else:
        silent = f'/tmp/{fname}_silent.mp4'
        render(frame, DUR, silent)
        wav = f'/tmp/{fname}.wav'
        j = lambda v: ','.join(f'{a:.2f}' for a in v)
        subprocess.run(['python3', 'sfx_bed.py', wav, str(DUR), j(sfx['wh']), j(sfx['tk']), j(sfx['dg'])], check=True)
        tmp = f'{out}/{fname}_tmp.mp4'
        subprocess.run(f'ffmpeg -y -loglevel error -i {silent} -i {wav} -map 0:v -map 1:a -c:v copy -c:a aac -b:a 128k -shortest -movflags +faststart {tmp}', shell=True, check=True)
        os.rename(tmp, f'{out}/{fname}.mp4')
        print('ok', f'{out}/{fname}.mp4')
