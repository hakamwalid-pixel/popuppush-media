import os, sys, subprocess, math
# المونتير — ٣ ريلز إعادة صنع بصوت (طلبات المحتوى ١٤ ديسمبر، نفس قواعد دفعة ١٣ ديسمبر):
#   clinic ← نشر ٢٠٢٦-١٢-٢٢ «ينتظر… ولا يعرف دوره؟» (PAS، النداء الصوتي بالدور — عيادات، 463909477)
#   studio ← نشر ٢٠٢٦-١٢-٢٣ «عرض جديد… بلا مصمم؟» (BAB، استوديو العروض بالذكاء الاصطناعي، 463909495)
#   gym    ← نشر ٢٠٢٦-١٢-٢٤ «الحصة تغيّرت… والجدول قديم؟» (PAS، جدول الحصص على كل الشاشات — أندية، 463910670)
# من جذر الريبو: python3 production/montage/dec_sector_reels.py <reel> keys [t ...] | render
# المصدر: popuppush.com (/areas/popuppush-marketing-core.md). بدون ساعة ولا سعر ولا وجوه ولا شعار جهة صحية أو صليب أحمر.
# الرقم «٢٤» بريل العيادة = مثال دور على الشاشة (مكتوب بالطلب)، مش إحصائية.
# الهوك ≤٤ كلمات بأول ١٫٥ ث، اللوغو صغير من ٠٫٦ ث، تغيير كل ~٢ ث، آخره «غداً: …» (D-20261213-3).
# المنطقة الآمنة x 70–950 · y 220–1600 (D-20261209-6). الصوت: مؤثرات بالكود بس (sfx_bed.py).
ROOT = os.getcwd()
_src = open(os.path.join(ROOT, 'production/montage/dec_sfx_reels.py')).read()
exec(_src.split('# ───────────────────────── ١٨ ديسمبر')[0])   # mlib + grp/fade/head/badge/check/wiped/tap_ring/logo/end_block/base
DUR = 10.0
END = 6.9
SC = (150, 640, 720, 405)  # الشاشة الكبيرة (وسطها x=510)

def qmarks(tt, ys=1330):
    s = ''
    for k, (qx, qy) in enumerate([(230, ys), (510, ys + 40), (790, ys)]):
        o = (tt * 0.7 + k / 3) % 1
        s += f'<g opacity="{0.8*math.sin(math.pi*o):.3f}">' + t(qx, qy - 60 * o, '؟', 90, RED, 800) + '</g>'
    return s

def glow(x, y, w, h, col, a):
    return f'<rect x="{x-30}" y="{y-30}" width="{w+60}" height="{h+60}" rx="24" fill="{col}" opacity="{a:.3f}"/>'

def phone(tt, t_in, t_tap, title, rows, tgt, t_out=None):
    t_out = t_out if t_out is not None else t_tap + 0.5
    if tt < t_in or tt > t_out + 0.5: return ''
    dy = 600 * (1 - ease((tt - t_in) / 0.45)) + 1300 * ease((tt - t_out) / 0.45)
    x, y, w, h = 330, 600, 360, 720
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="46" fill="#1A1F28" stroke="#3A4252" stroke-width="4"/>'
         f'<rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" rx="34" fill="#0A0D12"/>'
         + t(x + w / 2, y + 66, 'تطبيق PopupPush', 22, T2, 600) + t(x + w / 2, y + 122, title, 32, TX, 800))
    for i, lbl in enumerate(rows):
        on = (i == tgt) and tt >= t_tap
        ry = y + 170 + i * 112
        s += (f'<rect x="{x+36}" y="{ry}" width="{w-72}" height="88" rx="24" fill="{HN if on else L2}" stroke="{LN}" stroke-width="2"/>'
              + t(x + w / 2, ry + 57, lbl, 30, BG if on else TX, 800 if on else 600))
    s += tap_ring(tt, t_tap, x + 36, y + 170 + tgt * 112, w - 72, 88, 24)
    return f'<g transform="translate(0,{dy:.1f})">{s}</g>'

def small_screens(tt, t0, names, old_fn, new_fn, uid):
    s = ''
    for i, nm in enumerate(names):
        w, h = 250, 156; x = 95 + i * 285; y = 760
        p = ease((tt - t0 - i * 0.22) / 0.5)
        s += screen(x, y, w, h, wiped(f'{uid}{i}', x, y, w, h, old_fn(x, y, w, h), new_fn(x, y, w, h), p), stand=False)
        s += t(x + w / 2, y + h + 56, nm, 26, T2, 600)
        s += f'<g opacity="{ease((tt - t0 - i*0.22 - 0.5)/0.3):.3f}">' + check(x + w - 6, y - 6, 22) + '</g>'
    return s

# ───────────────────────── ٢٢ ديسمبر: العيادة ─────────────────────────
def speaker(cx, cy, tt, sc=1.0):
    s = (f'<g transform="translate({cx},{cy}) scale({sc})"><path d="M-40 -18 h22 l30 -28 v92 l-30 -28 h-22z" fill="{HN}"/>')
    for k in range(3):
        a = 0.9 * (0.5 + 0.5 * math.sin(tt * 6 - k * 0.9))
        s += f'<path d="M{24+k*18} -{18+k*12} q{14+k*6} {18+k*12} 0 {36+k*24}" transform="translate(0,{0})" fill="none" stroke="{HN}" stroke-width="6" stroke-linecap="round" opacity="{a:.3f}"/>'
    return s + '</g>'

def chairs(y=1210):
    s = ''
    for r in range(2):
        for k in range(5):
            x = 150 + k * 150 + r * 30; yy = y + r * 120
            s += (f'<rect x="{x}" y="{yy}" width="96" height="70" rx="16" fill="{L2}" stroke="{LN}" stroke-width="2"/>'
                  f'<rect x="{x+6}" y="{yy+60}" width="84" height="22" rx="8" fill="#252D3A"/>'
                  f'<rect x="{x+14}" y="{yy+82}" width="8" height="26" fill="#2E3644"/><rect x="{x+74}" y="{yy+82}" width="8" height="26" fill="#2E3644"/>')
    return s

def clinic_old(x, y, w, h, tt):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#161B24"/>'
            + t(x + w / 2, y + 190, 'انتظر دورك', 64, DIM, 700) + t(x + w / 2, y + 260, '…', 50, DIM, 700))

def clinic_turn(x, y, w, h, tt):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1B2230"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="10" fill="{HN}"/>'
    s += t(x + w - 70, y + 120, 'الدور', 52, T2, 700, "start")
    pz = 1 + 0.03 * math.sin(tt * 4)
    s += f'<g transform="translate({x+w-180},{y+290}) scale({pz:.3f}) translate({-(x+w-180)},{-(y+290)})">' + t(x + w - 180, y + 300, '٢٤', 170, HN, 800) + '</g>'
    s += speaker(x + 170, y + 210, tt, 1.3)
    return s

def clinic_info(x, y, w, h, tt):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1B2230"/><rect x="{x}" y="{y}" width="{w}" height="10" fill="{HN}"/>'
    s += f'<rect x="{x+w-250}" y="{y+40}" width="210" height="{h-80}" rx="18" fill="{L2}"/>'
    s += t(x + w - 145, y + 120, 'الدور', 34, T2, 700) + t(x + w - 145, y + 260, '٢٤', 110, HN, 800)
    s += t(x + 240, y + 110, 'إرشادات العيادة', 36, TX, 800)
    for k, lbl in enumerate(['الاستقبال', 'المواعيد', 'الخدمات']):
        yy = y + 160 + k * 66
        s += f'<rect x="{x+60}" y="{yy}" width="360" height="50" rx="14" fill="{L2}"/>' + t(x + 240, yy + 35, lbl, 26, T2, 600)
    return s

def clinic_body(tt):
    x, y, w, h = SC
    b = base(900) + logo(tt, 2.8)
    z = 1 + 0.05 * ease(tt / 2.9)
    sc = ''
    if tt < 3.0:
        sc += glow(x, y, w, h, RED, 0.10 + 0.06 * math.sin(tt * 4))
    elif tt < 5.2:
        sc += glow(x, y, w, h, MINT, 0.10 * ease((tt - 3.9) / 0.4))
    p1 = ease((tt - 3.1) / 0.6); p2 = ease((tt - 5.3) / 0.6)
    inner = wiped('c1', x, y, w, h, clinic_old(x, y, w, h, tt), clinic_turn(x, y, w, h, tt), p1)
    if p2 > 0: inner = wiped('c2', x, y, w, h, inner, clinic_info(x, y, w, h, tt), p2)
    sc += screen(x, y, w, h, inner, stand=False)
    sc += f'<g opacity="{ease((tt-3.8)/0.3):.3f}">' + check(x + w - 10, y + h + 4, 30) + '</g>'
    sc += f'<g opacity="{1-ease((tt-2.9)/0.3):.3f}">' + qmarks(tt, 1150) + '</g>'
    sc += f'<g opacity="{1-ease((tt-END)/0.4):.3f}">' + chairs() + '</g>'
    m = ease((tt - END) / 0.6)
    b += grp(sc, 840, 840 - 150 * m, z - 0.38 * m)
    b += head(tt, 0, 2.8, [('ينتظر…', TX, 100), ('ولا يعرف دوره؟', HN, 96)], y0=410, step=115)
    b += head(tt, 3.0, 5.1, [('نداء صوتي', TX, 92), ('بالدور', HN, 92)], y0=400, step=108)
    b += head(tt, 5.3, END - 0.2, [('وإرشادات', TX, 88), ('وخدمات العيادة', HN, 84)], y0=400, step=105)
    b += head(tt, END + 0.1, None, [('كل مراجع', TX, 80), ('يعرف دوره', HN, 80)], y0=330, step=94)
    b += end_block(tt, END, 'غداً: عرض جديد… بلا مصمم؟', 'أرسله لمدير العيادة', 1105, 1150)
    return b

# ───────────────────────── ٢٣ ديسمبر: استوديو العروض ─────────────────────────
def offer_card(x, y, w, h, tt, big=True):
    k = w / 720
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#3A3229"/>'
    sh = (tt * 0.6) % 1.6 - 0.3
    s += f'<rect x="{x + w*sh:.1f}" y="{y}" width="{w*0.12:.1f}" height="{h}" fill="#F7C877" opacity="0.10"/>'
    s += t(x + w / 2, y + 120 * k, 'عرض اليوم', 70 * k, HN, 800)
    if big: s += t(x + w / 2, y + 205 * k, 'لقيمات + قهوة سعودية', 42 * k, TX, 700)
    s += ''.join(f'<circle cx="{x + w/2 + (-70 + j*70)*k:.1f}" cy="{y + 300*k:.1f}" r="{26*k:.1f}" fill="#C98A3A"/>' for j in range(3))
    return s

def empty_scr(x, y, w, h, tt):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#161B24"/>' + t(x + w / 2, y + h / 2 + 40 * w / 720, '؟', 120 * w / 720, RED, 800)

def studio_phone(tt):
    t_in, t_tap, t_out = 2.95, 4.05, 4.5
    if tt < t_in or tt > t_out + 0.5: return ''
    dy = 600 * (1 - ease((tt - t_in) / 0.45)) + 1300 * ease((tt - t_out) / 0.45)
    x, y, w, h = 330, 600, 360, 720
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="46" fill="#1A1F28" stroke="#3A4252" stroke-width="4"/>'
         f'<rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" rx="34" fill="#0A0D12"/>'
         + t(x + w / 2, y + 66, 'تطبيق PopupPush', 22, T2, 600) + t(x + w / 2, y + 122, 'استوديو العروض', 32, TX, 800))
    s += f'<rect x="{x+36}" y="{y+170}" width="{w-72}" height="150" rx="22" fill="{L2}" stroke="{HN}" stroke-width="2"/>'
    words = ['لقيمات', '+ قهوة', 'سعودية']
    n = sum(1 for k in range(3) if tt >= 3.25 + k * 0.22)
    if n >= 1: s += t(x + w / 2, y + 235, words[0] + (' ' + words[1] if n >= 2 else ''), 30, TX, 700)
    if n >= 3: s += t(x + w / 2, y + 285, words[2], 30, TX, 700)
    on = tt >= t_tap
    s += (f'<rect x="{x+36}" y="{y+360}" width="{w-72}" height="88" rx="44" fill="{HN if on else L2}" stroke="{LN}" stroke-width="2"/>'
          + t(x + w / 2, y + 418, 'صمّم العرض', 32, BG if on else TX, 800))
    s += tap_ring(tt, t_tap, x + 36, y + 360, w - 72, 88, 44)
    if tt > t_tap:
        s += f'<g opacity="{ease((tt-t_tap-0.1)/0.25):.3f}"><rect x="{x+36}" y="{y+480}" width="{w-72}" height="{(w-72)*0.5625:.0f}" rx="12" fill="#3A3229"/>'
        s += offer_card(x + 36, y + 480, w - 72, (w - 72) * 0.5625, tt, False) + '</g>'
    return f'<g transform="translate(0,{dy:.1f})">{s}</g>'

def studio_body(tt):
    x, y, w, h = SC
    b = base(900) + logo(tt, 2.8)
    # ٠–١٫٥: النتيجة لحظة ← ترجع فاضية
    if tt < 3.0:
        z = 1 + 0.05 * ease(tt / 2.9)
        p = ease((tt - 1.1) / 0.5)
        inner = wiped('s0', x, y, w, h, offer_card(x, y, w, h, tt), empty_scr(x, y, w, h, tt), p, col=RED)
        sc = glow(x, y, w, h, HN if p < 0.5 else RED, 0.12) + screen(x, y, w, h, inner, stand=True)
        if p > 0.5: sc += qmarks(tt, 1300)
        dim = 0.97 * ease((tt - 2.95) / 0.4)
        b += grp(sc, 840, 840, z) + f'<rect width="1080" height="1920" fill="{BG}" opacity="{dim:.3f}"/>'
    # ٤٫٤–: ٣ شاشات فروع بمسح عسلي
    if tt >= 4.4:
        a = ease((tt - 4.4) / 0.3); m = ease((tt - END) / 0.6)
        ss = small_screens(tt, 4.6, ['الفرع الثالث', 'الفرع الثاني', 'الفرع الأول'],
                           lambda X, Y, W, H: empty_scr(X, Y, W, H, tt), lambda X, Y, W, H: offer_card(X, Y, W, H, tt, False), 'sb')
        b += f'<g opacity="{a:.3f}">' + grp(ss, 900, 900 - 130 * m, 1.0 - 0.1 * m) + '</g>'
    b += studio_phone(tt)
    b += head(tt, 0, 2.8, [('عرض جديد…', TX, 100), ('بلا مصمم؟', HN, 100)], y0=410, step=115)
    b += head(tt, 3.0, 5.1, [('استوديو العروض', TX, 84), ('بالذكاء الاصطناعي', HN, 72)], y0=400, step=100)
    b += head(tt, 5.3, END - 0.2, [('العرض نفسه', TX, 88), ('في كل الفروع', HN, 88)], y0=400, step=105)
    b += head(tt, END + 0.1, None, [('اكتب عرضك', TX, 80), ('وشاشاتك جاهزة', HN, 80)], y0=330, step=94)
    b += end_block(tt, END, 'غداً: الحصة تغيّرت… والجدول قديم؟', 'أرسله لمدير الفرع', 1105, 1150)
    return b

# ───────────────────────── ٢٤ ديسمبر: النادي الرياضي ─────────────────────────
def ic_dumbbell(cx, cy, s, col):
    return (f'<g transform="translate({cx},{cy}) scale({s})"><rect x="-26" y="-4" width="52" height="8" fill="{col}"/>'
            f'<rect x="-40" y="-18" width="14" height="36" rx="4" fill="{col}"/><rect x="26" y="-18" width="14" height="36" rx="4" fill="{col}"/></g>')
def ic_bike(cx, cy, s, col):
    return (f'<g transform="translate({cx},{cy}) scale({s})" fill="none" stroke="{col}" stroke-width="5"><circle cx="-22" cy="8" r="14"/><circle cx="22" cy="8" r="14"/>'
            f'<path d="M-22 8 L-4 -14 L14 -14 L22 8 M-4 -14 L4 8 L-22 8"/></g>')
def ic_heart(cx, cy, s, col):
    return f'<g transform="translate({cx},{cy}) scale({s})"><path d="M0 18 L-24 -4 a13 13 0 0 1 24 -14 a13 13 0 0 1 24 14z" fill="{col}"/></g>'

def schedule(x, y, w, h, tt, rows, k=1.0, hdr=True, new=False):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1B2230"/>'
    if new: s += f'<rect x="{x}" y="{y}" width="{w}" height="{8*k:.1f}" fill="{HN}"/>'
    top = y
    if hdr:
        s += t(x + w / 2, y + 72 * k, 'جدول الحصص', 46 * k, HN if new else TX, 800); top = y + 100 * k
    rh = (y + h - top - 16 * k) / len(rows)
    for i, (lbl, ic, cancel) in enumerate(rows):
        ry = top + i * rh
        jit = 3 * math.sin(tt * 18) * k if cancel else 0
        s += f'<g transform="translate({jit:.1f},0)">'
        s += f'<rect x="{x+24*k:.1f}" y="{ry+6*k:.1f}" width="{w-48*k:.1f}" height="{rh-12*k:.1f}" rx="{12*k:.1f}" fill="{L2}"/>'
        s += t(x + w - 70 * k, ry + rh / 2 + 14 * k, lbl, 38 * k, DIM if cancel else TX, 700, "start")
        s += ic(x + 80 * k, ry + rh / 2, 0.8 * k, MINT if new else T2)
        if cancel:
            s += f'<line x1="{x+w-260*k:.1f}" y1="{ry+rh/2:.1f}" x2="{x+w-50*k:.1f}" y2="{ry+rh/2:.1f}" stroke="{RED}" stroke-width="{6*k:.1f}"/>'
            s += badge(x + 300 * k, ry + rh / 2 - 26 * k, 'أُلغيت', RED, 28 * k) if k >= 0.9 else ''
        s += '</g>'
    return s

OLD = [('لياقة', ic_heart, False), ('دراجات', ic_bike, True), ('قوة', ic_dumbbell, False)]
NEW = [('لياقة', ic_heart, False), ('قوة', ic_dumbbell, False), ('دراجات', ic_bike, False)]

def gym_body(tt):
    x, y, w, h = SC
    b = base(900) + logo(tt, 2.8)
    if tt < 3.0:
        z = 1 + 0.05 * ease(tt / 2.9)
        sc = glow(x, y, w, h, RED, 0.10 + 0.06 * math.sin(tt * 4)) + screen(x, y, w, h, schedule(x, y, w, h, tt, OLD), stand=True)
        dim = 0.97 * ease((tt - 2.95) / 0.4)
        b += grp(sc, 840, 840, z) + f'<rect width="1080" height="1920" fill="{BG}" opacity="{dim:.3f}"/>'
    if tt >= 4.4:
        a = ease((tt - 4.4) / 0.3); m = ease((tt - END) / 0.6)
        ss = small_screens(tt, 4.6, ['غرفة الحصص', 'الصالة', 'الاستقبال'],
                           lambda X, Y, W, H: schedule(X, Y, W, H, tt, OLD, k=W / 720 * 1.4, hdr=False),
                           lambda X, Y, W, H: schedule(X, Y, W, H, tt, NEW, k=W / 720 * 1.4, hdr=False, new=True), 'gb')
        b += f'<g opacity="{a:.3f}">' + grp(ss, 900, 900 - 130 * m, 1.0 - 0.1 * m) + '</g>'
    b += phone(tt, 2.95, 3.95, 'جدول الحصص', ['الحصص', 'الشاشات', 'تحديث الجدول'], 2, t_out=4.45)
    b += head(tt, 0, 2.8, [('الحصة تغيّرت…', TX, 96), ('والجدول قديم؟', HN, 96)], y0=410, step=115)
    b += head(tt, 3.0, 5.1, [('غيّر الجدول', TX, 92), ('مرة واحدة', HN, 92)], y0=400, step=108)
    b += head(tt, 5.3, END - 0.2, [('ويظهر على', TX, 88), ('كل الشاشات', HN, 88)], y0=400, step=105)
    b += head(tt, END + 0.1, None, [('جدولك محدّث', TX, 80), ('في كل مكان', HN, 80)], y0=330, step=94)
    b += end_block(tt, END, 'غداً: عيد ميلاد ضيفك… والشاشات صامتة؟', 'أرسله لمدير النادي', 1105, 1150)
    return b

REELS = {
    'clinic': (clinic_body, 'PopupPush_clinic_turn_reel', dict(wh=[3.1, 5.3, END], tk=[3.4], dg=[3.8])),
    'studio': (studio_body, 'PopupPush_offer_studio_reel', dict(wh=[1.1, 4.6, END], tk=[4.05], dg=[5.1])),
    'gym':    (gym_body,    'PopupPush_gym_schedule_reel', dict(wh=[2.95, 4.6, END], tk=[3.95], dg=[5.1])),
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
