import os, sys, subprocess
# المونتير — ٣ ريلز إعادة صنع بصوت (طلبات المحتوى ١٣ ديسمبر، D-20261212-2 + D-20261213-3):
#   matches    ← نشر ٢٠٢٦-١٢-١٨ «مباراتان… وشاشة واحدة؟» (PAS، رياضة ١/٢ + سطر البث)
#   storefront ← نشر ٢٠٢٦-١٢-١٩ «يمرّ… ولا يرى عرضك؟» (BAB، جدولة تلقائية)
#   printed    ← نشر ٢٠٢٦-١٢-٢٠ «المنيو مطبوع فقط؟» (PAS، منيو من صورة)
# من جذر الريبو: python3 production/montage/dec_sfx_reels.py <reel> keys [t ...] | render
# المصدر: popuppush.com (/areas/popuppush-marketing-core.md). بدون ساعة ولا رقم ولا سعر ولا شعار نادي/دوري/قناة ولا وجوه.
# الهوك ≤٤ كلمات بأول ١٫٥ ث، اللوغو صغير من ٠٫٦ ث (مش بأول فريم)، تغيير بصري كل ~٢ ث، آخره «غداً: …» (D-20261213-3).
# المنطقة الآمنة (D-20261209-6): كل نص وعنصر مهم جوّا x 70–950 · y 220–1600؛ النص متمركز على x=510.
# الصوت: مؤثرات بالكود بس (sfx_bed.py: هوا + whoosh + tick + ding) — ولا آلة ولا لحن.
ROOT = os.getcwd(); os.chdir('production/ramadan-wall')
exec(open(os.path.join(ROOT, 'production/montage/mlib.py')).read())

DUR = 10.0
CX = 510
GREEN = "#1E6B45"

def grp(content, cy0, cy, sc, cx=CX):
    return f'<g transform="translate({cx},{cy:.1f}) scale({sc:.4f}) translate({-cx},{-cy0})">{content}</g>'

def fade(tt, t0, t1=None, d=0.35):
    a = ease((tt - t0) / d) if t0 > 0 else 1.0
    if t1 is not None: a *= 1 - ease((tt - t1) / 0.2)
    return a

def head(tt, t0, t1, lines, y0=400, step=100):
    a = fade(tt, t0, t1); dy = 30 * (1 - ease((tt - t0) / 0.35)) if t0 > 0 else 0
    s = f'<g opacity="{a:.3f}" transform="translate(0,{dy:.1f})">'
    for i, (txt, col, size) in enumerate(lines):
        s += t(CX, y0 + i * step, txt, size, col, 800)
    return s + '</g>'

def badge(cx, y, txt, col, size=28):
    w = size * len(txt) * 0.62 + 44
    return f'<rect x="{cx-w/2:.0f}" y="{y}" width="{w:.0f}" height="{size+24}" rx="{(size+24)/2}" fill="{col}" opacity="0.18"/>' + t(cx, y + size + 8, txt, size, col, 700)

def check(cx, cy, r=30):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{MINT}"/>'
            f'<path d="M{cx-r*0.47:.1f} {cy} l{r*0.36:.1f} {r*0.36:.1f} l{r*0.62:.1f} {-r*0.68:.1f}" fill="none" stroke="{BG}" stroke-width="{r*0.23:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')

def wiped(uid, x, y, w, h, old, new, p, col=HN):
    wx = x + w * (1 - p)
    c = (f'<defs><clipPath id="{uid}o"><rect x="{x}" y="{y}" width="{max(0, wx - x):.1f}" height="{h}"/></clipPath>'
         f'<clipPath id="{uid}n"><rect x="{wx:.1f}" y="{y}" width="{x + w - wx:.1f}" height="{h}"/></clipPath></defs>')
    c += f'<g clip-path="url(#{uid}o)">{old}</g>'
    if p > 0: c += f'<g clip-path="url(#{uid}n)">{new}</g>'
    if 0 < p < 1: c += f'<rect x="{wx-4:.1f}" y="{y}" width="8" height="{h}" fill="{col}"/>'
    return c

def tap_ring(tt, t_tap, x, y, w, h, rx):
    g = ease((tt - t_tap + 0.15) / 0.5); a = ease((tt - t_tap + 0.3) / 0.2) * (1 - ease((tt - t_tap - 0.4) / 0.3))
    return (f'<rect x="{x-14*g:.1f}" y="{y-14*g:.1f}" width="{w+28*g:.1f}" height="{h+28*g:.1f}" rx="{rx+14*g:.1f}" '
            f'fill="none" stroke="{HN}" stroke-width="5" opacity="{a:.3f}"/>')

def logo(tt, t_out):
    return f'<g opacity="{ease((tt-0.6)/0.4)*(1-ease((tt-t_out)/0.3)):.3f}">' + lock(372, 236, 0.36) + '</g>'

def end_block(tt, t0, tomorrow, send_line, y_tom, y_cta, extra=''):
    s = f'<g opacity="{ease((tt-t0-0.2)/0.4):.3f}">' + extra + t(CX, y_tom, tomorrow, 32, "#F7C877", 600) + '</g>'
    return s + '<g transform="translate(-30,0)">' + cta_block(tt, t0 + 0.5, send_line, y=y_cta) + '</g>'

def base(cy=900):
    return f'<rect width="1080" height="1920" fill="{BG}"/>' + DEFS + f'<circle cx="{CX}" cy="{cy}" r="540" fill="{HN}" opacity="0.04"/>'

# ───────────────────────── ١٨ ديسمبر: مباراتان ─────────────────────────
MA = (290, 640, 440, 248); MB = (90, 1010, 390, 219); MC = (540, 1010, 390, 219)
M_TAP = 3.7; M_W = 3.9; M_END = 6.9

def pitch(x, y, w, h, tt, seed, label):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{GREEN}"/>'
    for k in range(6):
        if k % 2: s += f'<rect x="{x + k*w/6:.1f}" y="{y}" width="{w/6:.1f}" height="{h}" fill="#226F4A"/>'
    m = 14
    s += (f'<rect x="{x+m}" y="{y+m}" width="{w-2*m}" height="{h-2*m}" fill="none" stroke="#FFFFFF" stroke-opacity="0.7" stroke-width="3"/>'
          f'<line x1="{x+w/2}" y1="{y+m}" x2="{x+w/2}" y2="{y+h-m}" stroke="#FFFFFF" stroke-opacity="0.7" stroke-width="3"/>'
          f'<circle cx="{x+w/2}" cy="{y+h/2}" r="{h*0.16:.1f}" fill="none" stroke="#FFFFFF" stroke-opacity="0.7" stroke-width="3"/>'
          f'<rect x="{x+m}" y="{y+h*0.3:.1f}" width="{w*0.1:.1f}" height="{h*0.4:.1f}" fill="none" stroke="#FFFFFF" stroke-opacity="0.7" stroke-width="3"/>'
          f'<rect x="{x+w-m-w*0.1:.1f}" y="{y+h*0.3:.1f}" width="{w*0.1:.1f}" height="{h*0.4:.1f}" fill="none" stroke="#FFFFFF" stroke-opacity="0.7" stroke-width="3"/>')
    bx = x + w * (0.5 + 0.3 * math.sin(tt * 1.3 + seed)); by = y + h * (0.5 + 0.28 * math.sin(tt * 1.9 + seed * 2))
    s += f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{max(6, h*0.035):.1f}" fill="#FFFFFF"/>'
    s += f'<rect x="{x+w-150}" y="{y+18}" width="132" height="44" rx="22" fill="{BG}" opacity="0.75"/>' + t(x + w - 84, y + 49, label, 24, TX, 700)
    return s

def blank(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#050608"/>'
            f'<path d="M{x+30} {y+20} L{x+w*0.4:.0f} {y+h-20}" stroke="#FFFFFF" stroke-width="2" opacity="0.05"/>')

def m_wall(tt):
    p = ease((tt - M_W) / 0.6)
    s = ''
    # الشاشة A شغّالة من البداية (رياضة ١)
    x, y, w, h = MA
    s += screen(x, y, w, h, pitch(x, y, w, h, tt, 0.0, 'رياضة ١'), stand=False)
    for i, (r, lbl, seed) in enumerate([(MB, 'رياضة ٢', 1.7), (MC, 'رياضة ١', 3.1)]):
        x, y, w, h = r
        # نقطة التركيز قبل: توهّج وردي نابض حول الشاشات السودا
        if p < 1:
            pulse = (0.10 + 0.08 * math.sin(tt * 4)) * (1 - p)
            s += f'<rect x="{x-26}" y="{y-26}" width="{w+52}" height="{h+52}" rx="22" fill="{RED}" opacity="{pulse:.3f}"/>'
        if p >= 1:
            s += f'<rect x="{x-26}" y="{y-26}" width="{w+52}" height="{h+52}" rx="22" fill="{MINT}" opacity="{0.10*ease((tt-M_W-0.7)/0.4):.3f}"/>'
        s += screen(x, y, w, h, wiped(f'm{i}', x, y, w, h, blank(x, y, w, h), pitch(x, y, w, h, tt, seed, lbl), p), stand=False)
        # الحالة تحت الشاشة
        s += f'<g opacity="{1-ease((tt-M_W)/0.3):.3f}">' + badge(x + w / 2, y + h + 30, 'مطفأة', RED) + '</g>'
        s += f'<g opacity="{ease((tt-M_W-0.6)/0.3)*(1-ease((tt-M_END)/0.3)):.3f}">' + check(x + w / 2, y + h + 58, 26) + '</g>'
    return s

def m_panel(tt):
    a = fade(tt, 3.0, 6.6)
    if a <= 0: return ''
    x, y, w, h = 200, 1360, 620, 220
    dy = 40 * (1 - ease((tt - 3.0) / 0.35))
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28" fill="{L1}" stroke="{LN}" stroke-width="3"/>'
         + t(x + w - 30, y + 58, 'مشاهد جاهزة', 30, TX, 700, "start") + t(x + 30, y + 58, 'PopupPush', 22, T2, 600, "end"))
    pressed = tt >= M_TAP
    bx = [(x + w - 30 - 270, 'مباراة واحدة', False), (x + 30, 'مباراتان', True)]
    for bxx, lbl, tgt in bx:
        on = tgt and pressed
        s += (f'<rect x="{bxx}" y="{y+100}" width="270" height="84" rx="42" fill="{HN if on else L2}" stroke="{LN}" stroke-width="2"/>'
              + t(bxx + 135, y + 153, lbl, 30, BG if on else TX, 800 if on else 600))
    s += tap_ring(tt, M_TAP, x + 30, y + 100, 270, 84, 42)
    return f'<g opacity="{a:.3f}" transform="translate(0,{dy:.1f})">{s}</g>'

def m_body(tt):
    b = base(940)
    b += logo(tt, 2.8)
    m = ease((tt - M_END) / 0.6)
    sc = 1 + 0.03 * min(tt, M_END) / M_END - 0.42 * m
    b += grp(m_wall(tt), 935, 935 - 220 * m, sc)
    b += m_panel(tt)
    b += head(tt, 0, 2.75, [('مباراتان…', TX, 96), ('وشاشة واحدة؟', HN, 96)], y0=420, step=110)
    b += head(tt, 2.95, 5.15, [('لمسة واحدة…', TX, 78), ('كل مباراة', HN, 78), ('على شاشتها', HN, 78)], y0=380, step=90)
    b += head(tt, 5.35, M_END - 0.2, [('والتبديل', TX, 88), ('بلمسة', HN, 88)], y0=420, step=105)
    b += head(tt, M_END + 0.1, None, [('كل مباراة', TX, 76), ('على شاشتها', HN, 76)], y0=330, step=90)
    legal = (t(CX, 1010, 'PopupPush لا يوفّر قنوات ولا بثاً.', 30, T2, 500)
             + t(CX, 1057, 'المباريات تُعرض من اشتراك مكانك.', 30, T2, 500))
    b += end_block(tt, M_END, 'غداً: عرض المساء على واجهتك', 'أرسله لشريكك', 1130, 1180, extra=legal)
    return b

# ───────────────────────── ١٩ ديسمبر: الواجهة ─────────────────────────
F = (90, 560, 840, 760)              # x, y, w, h للمشهد كله
SCR = (310, 905, 400, 225)
S_W = 3.0; S_END = 6.9

def s_offer(x, y, w, h, evening):
    if not evening:
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1B2029"/>'
                + t(x + w / 2, y + 88, 'عرض الصباح', 50, DIM, 800) + t(x + w / 2, y + 148, 'قهوة + تميس', 34, DIM, 600))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#3A3229"/>'
            + t(x + w / 2, y + 82, 'عرض المساء', 52, HN, 800) + t(x + w / 2, y + 142, 'قهوة سعودية + لقيمات', 32, TX, 600)
            + ''.join(f'<circle cx="{x + w/2 - 40 + k*40}" cy="{y + 188}" r="15" fill="#C98A3A"/>' for k in range(3)))

def facade(tt):
    x, y, w, h = F
    s = (f'<defs><linearGradient id="sky2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141B3A"/><stop offset="1" stop-color="#0B0F1C"/></linearGradient></defs>'
         f'<rect x="{x}" y="{y}" width="{w}" height="230" rx="18" fill="url(#sky2)"/>')
    for (dx, dy, r) in [(60, 50, 3), (180, 120, 2), (300, 40, 2), (620, 60, 3), (760, 130, 2), (450, 100, 2)]:
        s += f'<circle cx="{x+dx}" cy="{y+dy}" r="{r}" fill="#FFFFFF" opacity="{0.6+0.3*math.sin(tt*2+dx):.2f}"/>'
    s += f'<circle cx="{x+700}" cy="{y+80}" r="34" fill="#F7E7B4"/><circle cx="{x+714}" cy="{y+70}" r="30" fill="#141B3A"/>'
    # جدار طيني نجدي بشرّافات
    wy = y + 150
    s += f'<rect x="{x}" y="{wy+20}" width="{w}" height="{h-170}" fill="#5A4130"/>'
    for k in range(14):
        cx0 = x + 30 + k * 60
        s += f'<path d="M{cx0-22} {wy+22} L{cx0} {wy-4} L{cx0+22} {wy+22}Z" fill="#5A4130"/>'
    s += f'<rect x="{x}" y="{wy+40}" width="{w}" height="8" fill="#6B4E3A"/>'
    # فتحات مثلّثة نجدية
    for k in range(7):
        cx0 = x + 90 + k * 110
        s += f'<path d="M{cx0-10} {wy+80} L{cx0} {wy+64} L{cx0+10} {wy+80}Z" fill="#2B1E16"/>'
    # الشباك الكبير
    s += (f'<rect x="{x+70}" y="{y+280}" width="{w-140}" height="390" rx="10" fill="#0B0F16" stroke="#3A2A1F" stroke-width="10"/>'
          f'<rect x="{x+80}" y="{y+290}" width="{w-160}" height="370" fill="#F2A93B" opacity="0.05"/>')
    # أنوار حبال
    for k in range(15):
        lx = x + 80 + k * 48
        s += f'<circle cx="{lx}" cy="{y+262 + 10*math.sin(k*0.9):.1f}" r="6" fill="#FFD27A" opacity="{0.55+0.35*math.sin(tt*3+k):.2f}"/>'
    # الرصيف
    s += f'<rect x="{x}" y="{y+h-20}" width="{w}" height="26" rx="6" fill="#2A3240"/>'
    return s

def car(tt):
    if not (0.1 < tt < 2.9): return ''
    cx = 1250 - 1700 * ease((tt - 0.1) / 2.8)
    y = 1320
    s = (f'<path d="M{cx} {y+70} h300 v-40 q-10 -30 -60 -34 l-40 -36 h-110 q-30 0 -50 36 q-40 4 -40 40 z" fill="#0A0D12" stroke="#2A3240" stroke-width="3"/>'
         f'<circle cx="{cx+60}" cy="{y+72}" r="22" fill="#151A23" stroke="#2A3240" stroke-width="3"/><circle cx="{cx+240}" cy="{y+72}" r="22" fill="#151A23" stroke="#2A3240" stroke-width="3"/>'
         f'<path d="M{cx} {y+40} l-200 -30 v80 z" fill="#FFF3C4" opacity="0.10"/>')
    return s

def s_scene(tt):
    x, y, w, h = SCR
    p = ease((tt - S_W) / 0.6)
    s = facade(tt)
    if p < 1:
        s += f'<rect x="{x-24}" y="{y-24}" width="{w+48}" height="{h+48}" rx="20" fill="{RED}" opacity="{(0.12+0.07*math.sin(tt*4))*(1-p):.3f}"/>'
    else:
        s += f'<rect x="{x-24}" y="{y-24}" width="{w+48}" height="{h+48}" rx="20" fill="{MINT}" opacity="{0.12*ease((tt-S_W-0.7)/0.4):.3f}"/>'
    s += screen(x, y, w, h, wiped('s', x, y, w, h, s_offer(x, y, w, h, False), s_offer(x, y, w, h, True), p), stand=False)
    s += f'<g opacity="{1-ease((tt-S_W)/0.3):.3f}">' + badge(x + w / 2, y + h + 34, 'انتهى وقته', RED) + '</g>'
    s += f'<g opacity="{ease((tt-S_W-0.7)/0.3):.3f}">' + check(x + w / 2, y + h + 64, 28) + '</g>'
    return s

def branches_row(tt):
    a = fade(tt, 5.3, S_END - 0.2)
    if a <= 0: return ''
    s = ''
    for i, nm in enumerate(['الفرع الثالث', 'الفرع الثاني', 'الفرع الأول']):
        ai = ease((tt - 5.3 - i * 0.2) / 0.35)
        x = 105 + i * 280; y = 1400; w = 250; h = 140
        c = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#3A3229"/>' + t(x + w / 2, y + 62, 'عرض المساء', 32, HN, 800)
             + t(x + w / 2, y + 108, 'قهوة سعودية + لقيمات', 20, TX, 600))
        s += f'<g opacity="{ai:.3f}">' + screen(x, y, w, h, c, stand=False) + t(x + w / 2, y + h + 50, nm, 26, T2, 600) + '</g>'
    return f'<g opacity="{a:.3f}">{s}</g>'

def s_body(tt):
    b = base(900)
    b += logo(tt, 2.8)
    m = ease((tt - S_END) / 0.6)
    z = 1 + 0.05 * ease(tt / 2.8) - 0.05 * ease((tt - 5.0) / 0.6)     # تقريب بطيء على الشاشة ثم رجوع
    sc = z - 0.45 * m
    b += grp(s_scene(tt), 940, 970 - 260 * m, sc)
    b += car(tt)
    b += branches_row(tt)
    b += head(tt, 0, 2.85, [('يمرّ…', TX, 92), ('ولا يرى عرضك؟', HN, 88)], y0=412, step=100)
    b += head(tt, 3.05, 5.05, [('يتبدّل وحده', TX, 88), ('في وقته', HN, 88)], y0=410, step=105)
    b += head(tt, 5.25, S_END - 0.2, [('العرض نفسه', TX, 88), ('في كل الفروع', HN, 88)], y0=410, step=105)
    b += head(tt, S_END + 0.1, None, [('عرضك الصحيح،', TX, 76), ('في وقته.', HN, 76)], y0=330, step=90)
    b += end_block(tt, S_END, 'غداً: المنيو المطبوع… فقط؟', 'أرسله لمدير الفرع', 1070, 1130)
    return b

# ───────────────────────── ٢٠ ديسمبر: المنيو المطبوع ─────────────────────────
P_TAP = 3.6; P_W = 4.3; P_END = 6.9
ITEMS = ['قهوة سعودية', 'شاي كرك', 'لقيمات', 'تميس']
MS = [(105, 640, 250, 420), (385, 640, 250, 420), (665, 640, 250, 420)]

def paper(cx, cy, rot):
    s = (f'<g transform="rotate({rot:.2f},{cx},{cy})">'
         f'<rect x="{cx-215}" y="{cy-290}" width="430" height="580" rx="8" fill="#F3EBDD"/>'
         f'<rect x="{cx-195}" y="{cy-270}" width="390" height="540" rx="4" fill="none" stroke="#B9A27F" stroke-width="2"/>'
         + t(cx, cy - 190, 'المنيو', 56, "#3A2A1F", 800))
    for i, a in enumerate(ITEMS):
        yy = cy - 90 + i * 80
        s += t(cx + 160, yy, a, 34, "#4A3A2C", 600, "start")
        s += f'<line x1="{cx-160}" y1="{yy-10}" x2="{cx-20}" y2="{yy-10}" stroke="#B9A27F" stroke-width="3" stroke-dasharray="3 8"/>'
    return s + '</g>'

def table(tt):
    s = f'<rect x="70" y="600" width="880" height="760" rx="30" fill="#4A3424"/>'
    for k in range(6):
        s += f'<path d="M70 {660+k*120} q440 {20*math.sin(k)} 880 0" stroke="#5A4030" stroke-width="3" fill="none"/>'
    s += paper(510, 980, -4 + 1.2 * math.sin(tt * 0.9))
    # فنجان ودلّة صغيرة + بخار
    s += (f'<ellipse cx="820" cy="1270" rx="62" ry="20" fill="#E9DCC6"/><path d="M780 1220 h80 l-10 48 h-60z" fill="#F3EBDD"/>'
          f'<ellipse cx="820" cy="1222" rx="40" ry="8" fill="#8A5A2B"/>')
    for k in range(3):
        o = (tt * 0.8 + k / 3) % 1
        s += f'<path d="M{805+k*15} {1205-60*o:.0f} q10 -15 0 -30" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="{0.35*(1-o):.2f}"/>'
    return s

def phone(tt):
    a = fade(tt, 2.95, None)
    if a <= 0 or tt > P_TAP + 0.75: return ''
    dy = 500 * (1 - ease((tt - 2.95) / 0.5)) + 1300 * ease((tt - P_TAP - 0.3) / 0.45)
    x, y, w, h = 330, 640, 360, 680
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="46" fill="#1A1F28" stroke="#3A4252" stroke-width="4"/>'
         f'<rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" rx="34" fill="#0A0D12"/>'
         f'<defs><clipPath id="vf"><rect x="{x+30}" y="{y+90}" width="{w-60}" height="{h-250}" rx="16"/></clipPath></defs>'
         + t(x + w / 2, y + 66, 'تطبيق PopupPush', 24, T2, 600))
    # الكاميرا: المنيو الورقي جوّا العدسة
    s += f'<g clip-path="url(#vf)"><rect x="{x+30}" y="{y+90}" width="{w-60}" height="{h-250}" fill="#4A3424"/>' \
         f'<g transform="translate({x+w/2},{y+90+(h-250)/2}) scale(0.62) translate(-510,-980)">{paper(510, 980, -2)}</g></g>'
    L = 34
    for (cx0, cy0, sx, sy) in [(x+44, y+104, 1, 1), (x+w-44, y+104, -1, 1), (x+44, y+h-174, 1, -1), (x+w-44, y+h-174, -1, -1)]:
        s += f'<path d="M{cx0} {cy0+sy*L} V{cy0} H{cx0+sx*L}" stroke="{HN}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    pressed = P_TAP <= tt < P_TAP + 0.2
    s += f'<circle cx="{x+w/2}" cy="{y+h-82}" r="{40 if pressed else 44}" fill="{HN}" stroke="#FFFFFF" stroke-width="6"/>'
    g = ease((tt - P_TAP + 0.15) / 0.5); ra = ease((tt - P_TAP + 0.3) / 0.2) * (1 - ease((tt - P_TAP - 0.4) / 0.3))
    s += f'<circle cx="{x+w/2}" cy="{y+h-82}" r="{52+18*g:.1f}" fill="none" stroke="{HN}" stroke-width="5" opacity="{ra:.3f}"/>'
    fl = max(0, 1 - abs(tt - P_TAP - 0.1) / 0.15)
    s += f'<rect x="{x+30}" y="{y+90}" width="{w-60}" height="{h-250}" rx="16" fill="#FFFFFF" opacity="{0.8*fl:.3f}"/>'
    return f'<g opacity="{a:.3f}" transform="translate(0,{dy:.1f})">{s}</g>'

def mscreen(i, x, y, w, h):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#3A3229"/>'
    if i == 0:
        s += t(x + w / 2, y + 70, 'المشروبات', 38, HN, 800)
        for k, a in enumerate(ITEMS[:2]):
            s += t(x + w / 2, y + 170 + k * 110, a, 32, TX, 600)
            s += f'<rect x="{x+w/2-40}" y="{y+192+k*110}" width="80" height="8" rx="4" fill="{T2}" opacity="0.4"/>'
    elif i == 1:
        s += t(x + w / 2, y + 80, 'لقيمات', 52, HN, 800)
        s += f'<ellipse cx="{x+w/2}" cy="{y+260}" rx="95" ry="34" fill="#E9DCC6"/>'
        for (dx, dy) in [(-50, 0), (-15, -6), (20, -2), (55, 4), (-30, -30), (8, -34), (40, -26), (-8, -58)]:
            s += f'<circle cx="{x+w/2+dx}" cy="{y+250+dy}" r="21" fill="#C98A3A"/><circle cx="{x+w/2+dx-6}" cy="{y+244+dy}" r="6" fill="#F7C877" opacity="0.7"/>'
    else:
        s += t(x + w / 2, y + 70, 'المخبوزات', 38, HN, 800)
        s += f'<ellipse cx="{x+w/2}" cy="{y+210}" rx="90" ry="60" fill="#D9A55A"/>'
        for k in range(5):
            s += f'<circle cx="{x+w/2-50+k*25}" cy="{y+200+12*math.sin(k)}" r="4" fill="#6B4E3A"/>'
        s += t(x + w / 2, y + 330, ITEMS[3], 34, TX, 600)
    return s

def board(tt):
    a = ease((tt - P_W) / 0.3)
    if a <= 0: return ''
    s = ''
    for i, (x, y, w, h) in enumerate(MS):
        p = ease((tt - P_W - i * 0.15) / 0.5)
        old = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#050608"/>'
        s += screen(x, y, w, h, wiped(f'p{i}', x, y, w, h, old, mscreen(i, x, y, w, h), p), stand=False)
    ga = 0.10 * ease((tt - P_W - 0.9) / 0.4)
    s = f'<rect x="80" y="610" width="860" height="480" rx="26" fill="{MINT}" opacity="{ga:.3f}"/>' + s
    s += f'<g opacity="{ease((tt-P_W-0.9)/0.3):.3f}">' + check(CX, 1150, 30) + '</g>'
    return f'<g opacity="{a:.3f}">{s}</g>'

def p_body(tt):
    b = base(900)
    b += logo(tt, 2.8)
    ta = 1 - ease((tt - P_W + 0.3) / 0.3)
    z = 1 + 0.04 * ease(tt / 2.9)
    if ta > 0:
        b += f'<g opacity="{ta:.3f}">' + grp(table(tt), 980, 980, z) + '</g>'
        # نقطة التركيز قبل: إطار وردي حول الورقة
        b += f'<g opacity="{(1-ease((tt-2.9)/0.3))*(0.5+0.3*math.sin(tt*4)):.3f}">' + grp(
            f'<rect x="280" y="675" width="460" height="610" rx="14" fill="none" stroke="{RED}" stroke-width="5" transform="rotate(-4,510,980)"/>', 980, 980, z) + '</g>'
    m = ease((tt - P_END) / 0.6)
    b += grp(board(tt), 850, 850 - 230 * m, 1 + 0.02 * ease((tt - P_W) / 2.5) - 0.47 * m)
    b += phone(tt)
    b += head(tt, 0, 2.8, [('المنيو مطبوع', TX, 96), ('فقط؟', HN, 104)], y0=410, step=115)
    b += head(tt, 3.0, P_W - 0.1, [('صوّر المنيو', TX, 84), ('بلمسة', HN, 84)], y0=400, step=100)
    b += head(tt, P_W + 0.1, None, [('من صورة واحدة', TX, 72), ('إلى شاشاتك', HN, 72)], y0=330, step=88)
    offer = (t(CX, 870, 'أرسل صورة المنيو على واتساب', 40, TX, 700)
             + t(CX, 926, 'ونرجع لك بتصميم لمكانك', 34, T2, 500) + t(CX, 974, 'على الشاشات', 34, T2, 500))
    b += end_block(tt, P_END, 'غداً: كم مرة ظهر عرضك؟', 'أرسله لشريكك', 1045, 1100, extra=offer)
    return b

import math
REELS = {
    'matches':    (m_body, 'PopupPush_two_matches_reel', dict(wh=[M_W, M_END], tk=[M_TAP], dg=[M_W + 0.65])),
    'storefront': (s_body, 'PopupPush_storefront_evening_reel', dict(wh=[0.4, S_W, S_END], tk=[], dg=[S_W + 0.75])),
    'printed':    (p_body, 'PopupPush_printed_menu_reel', dict(wh=[2.95, P_W, P_END], tk=[P_TAP], dg=[P_W + 0.95])),
}

if __name__ == '__main__':
    name, mode = sys.argv[1], sys.argv[2]
    body_fn, fname, sfx = REELS[name]
    frame = lambda tt: looped(body_fn, tt, DUR)
    out = os.path.join(ROOT, 'reels/2026-12'); os.makedirs(out, exist_ok=True)
    if mode == 'keys':
        for tt in [float(a) for a in (sys.argv[3:] or ['0.0', '4.6', '8.8'])]:
            png(frame(tt), f'/tmp/{name}_{tt}.png')
    else:
        silent = f'/tmp/{fname}_silent.mp4'
        render(frame, DUR, silent)
        wav = f'/tmp/{fname}.wav'
        j = lambda v: ','.join(f'{x:.2f}' for x in v)
        subprocess.run(['python3', 'sfx_bed.py', wav, str(DUR), j(sfx['wh']), j(sfx['tk']), j(sfx['dg'])], check=True)
        tmp = f'{out}/{fname}_tmp.mp4'
        subprocess.run(f'ffmpeg -y -loglevel error -i {silent} -i {wav} -map 0:v -map 1:a -c:v copy -c:a aac -b:a 128k -shortest -movflags +faststart {tmp}', shell=True, check=True)
        os.rename(tmp, f'{out}/{fname}.mp4')
        print('ok', f'{out}/{fname}.mp4')
