import os, sys, subprocess, math
# المونتير — ٣ ريلز إعادة صنع بصوت (طلبات المحتوى ١٦ ديسمبر، نفس قواعد دفعة ١٤ ديسمبر + D-20261213-3 + D-20261209-6):
#   newbranch ← نشر ٢٠٢٦-١٢-٢٩ «فرعك الجديد… والشاشات فارغة؟» (PAS، نركّب ونجهّز من أول يوم — افتتاحات، 463910628)
#   night     ← نشر ٢٠٢٦-١٢-٣٠ «الليل… وعرض الفطور؟» (BAB، الجدولة حسب الوقت في كل الفروع + سطر باقة المحتوى، 463910636)
#   wall      ← نشر ٢٠٢٦-١٢-٣١ «٤ شاشات… أو شاشة واحدة؟» (AIDA، جدار الفيديو — النتيجة بس، مطاعم، 463910652)
# من جذر الريبو: python3 production/montage/dec_yearend_reels.py <reel> keys [t ...] | render
# المصدر: popuppush.com + /areas/popuppush-marketing-core.md (باقة المحتوى ٥٠ ريالاً/شاشة/شهر، «لا تشمل ضريبة القيمة المضافة»،
# «نركّب ونجهّز في مكانك»، «شاشاتك الحالية؟ نعم في أغلب الحالات، وبالديمو نحدّد الأنسب»، جدار الفيديو D-20261207-3).
# بدون ساعات ولا تاريخ افتتاح ولا اسم مطعم/مول/عميل ولا وجوه ولا شرح تقني ولا لحن. الصوت مؤثرات بالكود (sfx_bed.py).
ROOT = os.getcwd()
_src = open(os.path.join(ROOT, 'production/montage/dec_cafe_reels.py')).read()
exec(_src.split("if __name__ == '__main__':")[0])   # كل أدوات الريلز السابقة: menu_scr/sun/moon/phone/small_screens/head/end_block/...
for _f in ['art_r.py', 'art_r2.py', 'art.py', 'art_sa.py']:
    exec(open(_f).read())   # جداريات سعودية: dallah / dates_bowl / sadu / najdi_house ...
DUR = 10.0
END = 6.9

def offer_scr(x, y, w, h, tt, title='عرض الافتتاح', sub='قهوة سعودية + تمر'):
    k = w / 720
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#3A3229"/>'
    sh = (tt * 0.6) % 1.6 - 0.3
    s += f'<rect x="{x + w*sh:.1f}" y="{y}" width="{w*0.12:.1f}" height="{h}" fill="#F7C877" opacity="0.12"/>'
    s += t(x + w / 2, y + 170 * k, title, 80 * k, HN, 800)
    s += t(x + w / 2, y + 285 * k, sub, 48 * k, TX, 700)
    return s

def black_scr(x, y, w, h, tt=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#05070A"/>'

# ───────────────────────── ٢٩ ديسمبر: الفرع الجديد ─────────────────────────
def facade(tt):
    # واجهة فرع جديد: بيت نجدي عصري بلا اسم ولا لوغو، وجوّا الزجاج ٣ شاشات مطفية
    s = (f'<g transform="translate(90,0)">'
         + najdi_house(0, 840, 560, base=1500, col="#5E4330", col2="#4A3426", lit=False, seed=31) + '</g>')
    s += f'<rect x="170" y="1000" width="680" height="380" rx="10" fill="#0E131B" stroke="#C98A3A" stroke-width="6"/>'
    s += f'<rect x="170" y="1000" width="680" height="380" rx="10" fill="#F7C877" opacity="0.04"/>'
    for i in range(3):
        X = 210 + i * 215
        s += f'<rect x="{X}" y="1080" width="180" height="104" rx="6" fill="#05070A" stroke="#3A4252" stroke-width="4"/>'
    s += f'<rect x="170" y="1300" width="680" height="10" fill="#C98A3A" opacity="0.6"/>'
    sh = 170 + ((tt * 0.35) % 1.4) * 680
    s += f'<path d="M{sh:.0f} 1000 h60 l-120 380 h-60z" fill="#FFFFFF" opacity="0.05"/>'
    s += f'<rect x="465" y="1392" width="90" height="108" rx="6" fill="#6B3E1F"/><rect x="471" y="1398" width="78" height="102" fill="#FFD27A" opacity="0.18"/>'
    for lx in (420, 600):
        s += f'<rect x="{lx-4}" y="1405" width="8" height="26" fill="#3A2620"/><circle cx="{lx}" cy="1440" r="10" fill="#FFD27A"/><circle cx="{lx}" cy="1440" r="34" fill="#FFD27A" opacity="0.12"/>'
    s += f'<rect x="90" y="1500" width="840" height="14" fill="#3A2620"/>'
    return s

def newbranch_body(tt):
    b = base(900) + logo(tt, 2.8)
    if tt < 3.0:
        z = 1 + 0.05 * ease(tt / 2.9)
        sc = glow(170, 1000, 680, 380, RED, 0.06 + 0.04 * math.sin(tt * 4)) + facade(tt)
        sc += f'<g opacity="{ease((tt-0.2)/0.4):.3f}">' + qmarks(tt, 1260) + '</g>'
        dim = 0.97 * ease((tt - 2.95) / 0.4)
        b += grp(sc, 1100, 1100, z) + f'<rect width="1080" height="1920" fill="{BG}" opacity="{dim:.3f}"/>'
    if tt >= 3.0:
        a = ease((tt - 3.0) / 0.3); m = ease((tt - END) / 0.6)
        ss = ''
        scr = [('الصالة', 'food'), ('المدخل', 'offer'), ('الكاونتر', 'menu')]
        for i, (nm, kind) in enumerate(scr):
            X, Y, W, H = 95 + i * 285, 760, 250, 156
            j = 2 - i   # يمين ← يسار
            p1 = ease((tt - 3.2 - j * 0.3) / 0.55)
            new = {'menu': lambda X, Y, W, H: menu_scr(X, Y, W, H, tt),
                   'offer': lambda X, Y, W, H: offer_scr(X, Y, W, H, tt),
                   'food': lambda X, Y, W, H: food_scr(X, Y, W, H, tt)}[kind]
            inner = wiped(f'nb{i}', X, Y, W, H, black_scr(X, Y, W, H), new(X, Y, W, H), p1)
            if kind == 'food':
                p2 = ease((tt - 5.4) / 0.6)
                if p2 > 0: inner = wiped('nbn', X, Y, W, H, inner, food_scr(X, Y, W, H, tt, True), p2, col="#9C8CFF")
            ss += screen(X, Y, W, H, inner, stand=False) + t(X + W / 2, Y + H + 56, nm, 26, T2, 600)
            ss += f'<g opacity="{ease((tt - 3.8 - j*0.3)/0.3):.3f}">' + check(X + W - 6, Y - 6, 22) + '</g>'
        q = ease((tt - 5.3) / 0.6); fo = 1 - ease((tt - END) / 0.4)
        ss += f'<g opacity="{fo*(1-q)*ease((tt-3.6)/0.4):.3f}">' + sun(510, 1130, 40, HN) + '</g>'
        ss += f'<g opacity="{fo*q:.3f}">' + moon(510, 1130, 48, "#9C8CFF") + '</g>'
        b += f'<g opacity="{a:.3f}">' + grp(ss, 900, 900 - 130 * m, 1.0 - 0.1 * m) + '</g>'
    b += head(tt, 0, 2.8, [('فرعك الجديد…', TX, 100), ('والشاشات فارغة؟', HN, 92)], y0=450, step=115)
    b += head(tt, 3.0, 5.1, [('جاهزة', TX, 96), ('من أول يوم', HN, 92)], y0=400, step=108)
    b += head(tt, 5.3, END - 0.2, [('ثم كل عرض', TX, 92), ('في وقته', HN, 92)], y0=400, step=108)
    b += head(tt, END + 0.1, None, [('نركّب ونجهّز', TX, 84), ('في مكانك', HN, 84)], y0=330, step=96)
    b += end_block(tt, END, 'غداً: ٢٠٢٧… وشاشاتك على حالها؟', 'أرسله لشريكك', 1105, 1150)
    return b

# ───────────────────────── ٣٠ ديسمبر: الليل وعرض الفطور ─────────────────────────
def breakfast_scr(x, y, w, h, tt):
    k = w / 720
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#2A2418"/>'
    s += sun(x + w / 2, y + 95 * k, 36 * k, HN)
    s += t(x + w / 2, y + 245 * k, 'عرض الفطور', 82 * k, TX, 800)
    s += t(x + w / 2, y + 340 * k, 'تميس + شاي', 46 * k, "#F7C877", 700)
    return s

def evening_scr(x, y, w, h, tt):
    k = w / 720
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1D1A2E"/>'
    s += moon(x + w / 2, y + 95 * k, 46 * k, "#9C8CFF")
    s += t(x + w / 2, y + 245 * k, 'عروض المساء', 80 * k, TX, 800)
    s += t(x + w / 2, y + 340 * k, 'لقيمات + قهوة سعودية', 44 * k, "#F7C877", 700)
    return s

def night_sky(tt):
    s = ''
    for i in range(36):
        x = 90 + (i * 197) % 840; y = 1150 + (i * 89) % 330
        a = 0.35 + 0.35 * math.sin(tt * 3 + i)
        s += f'<circle cx="{x}" cy="{y}" r="{2 + i % 3}" fill="#EEF1F6" opacity="{a:.2f}"/>'
    return s + moon(800, 1300, 70, "#F7C877")

def night_body(tt):
    x, y, w, h = SC
    b = base(900) + logo(tt, 2.8)
    if tt < 3.0:
        z = 1 + 0.05 * ease(tt / 2.9)
        shake = 6 * math.sin(tt * 18) * ease((tt - 0.3) / 0.3)
        sc = night_sky(tt) + glow(x, y, w, h, RED, 0.08 + 0.05 * math.sin(tt * 4))
        sc += screen(x, y, w, h, breakfast_scr(x, y, w, h, tt), stand=True)
        sc += f'<g transform="translate({shake:.1f},0)" opacity="{ease((tt-0.2)/0.4):.3f}">' + t(250, 1340, '؟', 150, RED, 800) + '</g>'
        dim = 0.97 * ease((tt - 2.95) / 0.4)
        b += grp(sc, 840, 840, z) + f'<rect width="1080" height="1920" fill="{BG}" opacity="{dim:.3f}"/>'
    b += phone(tt, 2.95, 4.0, 'الجدولة', ['الفطور صباحاً', 'العروض مساءً', 'فعّل الجدولة'], 2, t_out=4.45)
    if tt >= 4.4:
        a = ease((tt - 4.4) / 0.3); m = ease((tt - END) / 0.6)
        ss = small_screens(tt, 4.6, ['الفرع الثالث', 'الفرع الثاني', 'الفرع الأول'],
                           lambda X, Y, W, H: breakfast_scr(X, Y, W, H, tt),
                           lambda X, Y, W, H: evening_scr(X, Y, W, H, tt), 'nt')
        q1 = ease((tt - 4.6) / 0.35); q2 = ease((tt - 5.0) / 0.4); fo = 1 - ease((tt - END) / 0.4)
        ss += f'<g opacity="{fo*(1-q1):.3f}">' + sun(510, 1130, 40, HN) + '</g>'
        ss += f'<g opacity="{fo*q2:.3f}">' + moon(510, 1130, 48, "#9C8CFF") + '</g>'
        b += f'<g opacity="{a:.3f}">' + grp(ss, 900, 900 - 130 * m, 1.0 - 0.1 * m) + '</g>'
    b += head(tt, 0, 2.8, [('الليل…', TX, 104), ('وعرض الفطور؟', HN, 96)], y0=430, step=118)
    b += head(tt, 3.0, 4.4, [('جدولة', TX, 96), ('حسب الوقت', HN, 92)], y0=400, step=108)
    b += head(tt, 4.6, END - 0.2, [('كل عرض', TX, 96), ('في وقته', HN, 96)], y0=400, step=110)
    b += head(tt, END + 0.1, None, [('يتبدّل وحده', TX, 84), ('في كل الفروع', HN, 84)], y0=330, step=96)
    price = (t(CX, 985, 'باقة المحتوى ٥٠ ريالاً للشاشة شهرياً', 30, TX, 600)
             + t(CX, 1030, 'لا تشمل ضريبة القيمة المضافة', 24, T2, 500))
    b += end_block(tt, END, 'غداً: شاشاتك… شاشة واحدة كبيرة؟', 'أرسله لشريكك', 1105, 1150, extra=price)
    return b

# ───────────────────────── ٣١ ديسمبر: جدار الفيديو ─────────────────────────
WX, WY, WW, WH, GW = 172, 700, 330, 186, 16   # ٤ شاشات ٢×٢ (عرضي)
WALL_W, WALL_H = 2 * WW + GW, 2 * WH + GW

def wall_rects():
    return [(WX + c * (WW + GW), WY + r * (WH + GW)) for r in range(2) for c in range(2)]

def dates_mural(tag='D'):
    s = defs(tag) + nightbg(tag, "#1B1840", "#0B0F1C", 30, 13, 120)
    s += bunting(lambda x: 20 + 50 * (1 - ((x - 435) / 435) ** 2))
    s += f'<circle cx="470" cy="250" r="170" fill="url(#{tag}glow)"/>' + dallah(470, 245, 0.85, tag)
    s += sadu(452, tag)
    s += dates_bowl(185, 400, 1.25) + dates_bowl(685, 400, 1.25)
    s += finjan(300, 405, 0.7) + finjan(570, 405, 0.7)
    return s

def wall_menu(i, x, y, w, h, tt):
    titles = [('المشروبات', ['قهوة سعودية', 'شاي كرك']), ('المنيو', ['تميس', 'شكشوكة']),
              ('الحلويات', ['لقيمات', 'كليجا']), ('عرض اليوم', ['قهوة + تمر'])]
    ti, rows = titles[i]
    fill = "#3A3229" if i == 3 else "#1B2230"
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/><rect x="{x}" y="{y}" width="{w}" height="6" fill="{HN}"/>'
    s += t(x + w / 2, y + 52, ti, 34, HN, 800)
    for k, r in enumerate(rows):
        s += f'<rect x="{x+40}" y="{y+76+k*50}" width="{w-80}" height="40" rx="10" fill="{L2}" opacity="{0 if i == 3 else 1}"/>' + t(x + w / 2, y + 104 + k * 50, r, 24 if i != 3 else 34, T2 if i != 3 else TX, 600)
    return s

def wall(tt, p_merge, uid, col=HN):
    """p_merge 0 = كل شاشة لحالها، 1 = صورة وحدة كبيرة على الأربع (مسح من اليمين)"""
    big = f'<g transform="translate({WX},{WY}) scale({WALL_W/870:.4f},{WALL_H/508:.4f})">{dates_mural(uid)}</g>'
    # لمعة عسلية بتمرّ على الصورة الكبيرة
    sh = (tt * 0.5) % 1.6 - 0.3
    big += f'<rect x="{WX + WALL_W*sh:.1f}" y="{WY}" width="{WALL_W*0.1:.1f}" height="{WALL_H}" fill="#FFE2A3" opacity="0.10"/>'
    s = f'<rect x="{WX-16}" y="{WY-16}" width="{WALL_W+32}" height="{WALL_H+32}" rx="16" fill="#0A0D12" stroke="#3A4252" stroke-width="3"/>'
    wx = WX + WALL_W * (1 - p_merge)
    s += (f'<defs><clipPath id="{uid}L"><rect x="{WX}" y="{WY}" width="{max(0, wx-WX):.1f}" height="{WALL_H}"/></clipPath>'
          f'<clipPath id="{uid}R"><rect x="{wx:.1f}" y="{WY}" width="{WX+WALL_W-wx:.1f}" height="{WALL_H}"/></clipPath>')
    for i, (x, y) in enumerate(wall_rects()):
        s += f'<clipPath id="{uid}s{i}"><rect x="{x}" y="{y}" width="{WW}" height="{WH}" rx="4"/></clipPath>'
    s += '</defs>'
    for i, (x, y) in enumerate(wall_rects()):
        s += f'<rect x="{x-5}" y="{y-5}" width="{WW+10}" height="{WH+10}" rx="6" fill="#1A1F28"/>'
        s += f'<g clip-path="url(#{uid}L)">{wall_menu(i, x, y, WW, WH, tt)}</g>'
        if p_merge > 0: s += f'<g clip-path="url(#{uid}R)"><g clip-path="url(#{uid}s{i})">{big}</g></g>'
    if 0 < p_merge < 1: s += f'<rect x="{wx-4:.1f}" y="{WY-16}" width="8" height="{WALL_H+32}" fill="{col}"/>'
    return s

def wall_body(tt):
    b = base(900) + logo(tt, 2.8)
    m = ease((tt - END) / 0.6)
    if tt < 1.1:   p = 1.0
    elif tt < 3.0: p = 1 - ease((tt - 1.1) / 0.5)
    elif tt < 5.3: p = ease((tt - 3.1) / 0.6)
    else:          p = 1 - ease((tt - 5.4) / 0.6)
    col = RED if 1.0 < tt < 3.0 else (MINT if tt >= 5.3 else HN)
    z = (1 + 0.05 * ease(tt / 2.9)) if tt < 3.0 else 1.0
    g = 0.14 if p > 0.5 else 0.05
    sc = glow(WX, WY, WALL_W, WALL_H, HN if (p > 0.5 or tt >= 3) else RED, g) + wall(tt, p, 'w', col)
    if 1.6 < tt < 3.0: sc += f'<g opacity="{ease((tt-1.6)/0.3)*(1-ease((tt-2.85)/0.15)):.3f}">' + qmarks(tt, 1330) + '</g>'
    if tt >= 3.0:
        sc += f'<g opacity="{ease((tt-3.8)/0.3)*(1-ease((tt-5.3)/0.3)):.3f}">' + check(WX + WALL_W - 4, WY + WALL_H + 4, 30) + '</g>'
        sc += f'<g opacity="{ease((tt-6.0)/0.3)*(1-ease((tt-END)/0.3)):.3f}">' + check(WX + WALL_W - 4, WY + WALL_H + 4, 30) + '</g>'
    dip = 0.9 * math.sin(math.pi * max(0, min(1, (tt - 2.8) / 0.4))) if 2.8 < tt < 3.2 else 0
    b += grp(sc, 900, 900 - 210 * m, z - 0.22 * m) + f'<rect width="1080" height="1920" fill="{BG}" opacity="{dip:.3f}"/>'
    b += head(tt, 0, 2.8, [('٤ شاشات…', TX, 104), ('أو شاشة واحدة؟', HN, 96)], y0=430, step=118)
    b += head(tt, 3.0, 5.1, [('شاشة واحدة', TX, 96), ('كبيرة', HN, 96)], y0=400, step=110)
    b += head(tt, 5.3, END - 0.2, [('ثم تعود كل شاشة', TX, 84), ('إلى منيوها', HN, 88)], y0=400, step=104)
    b += head(tt, END + 0.1, None, [('نحوّل شاشاتك نفسها', TX, 72), ('إلى جدار فيديو', HN, 80)], y0=330, step=92)
    note = (t(CX, 985, 'شاشاتك الحالية؟ نعم في أغلب الحالات', 28, TX, 600)
            + t(CX, 1030, 'وبالديمو نحدّد الأنسب', 26, T2, 500))
    b += end_block(tt, END, 'غداً: سنة جديدة… وشاشاتك جاهزة؟', 'أرسله لشريكك', 1105, 1150, extra=note)
    return b

REELS = {
    'newbranch': (newbranch_body, 'PopupPush_new_branch_reel', dict(wh=[3.2, 5.4, END], tk=[], dg=[3.9])),
    'night':     (night_body,     'PopupPush_breakfast_night_reel', dict(wh=[2.95, 4.6, END], tk=[4.0], dg=[5.2])),
    'wall':      (wall_body,      'PopupPush_one_big_screen_reel', dict(wh=[1.1, 3.1, 5.4, END], tk=[], dg=[3.9])),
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
