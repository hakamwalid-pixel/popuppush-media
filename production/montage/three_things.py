import os, sys
# المونتير — ريل «عرض الغداء… وما زال يعمل في الليل؟» (طلب نشر ٢٠٢٧-٠١-١٠، PAS، «٣ أشياء يراها زبونك»).
# من جذر الريبو: python3 production/montage/three_things.py keys [t ...] | render
# المصدر: الجدولة التلقائية (popuppush.com) + العرض المجاني «أرسل صورة المنيو على واتساب» (D-20261209-1). بدون ساعة ولا رقم ولا اسم سلسلة.
# المنطقة الآمنة (D-20261209-6): كل نص وعنصر جوّا x 70–950 · y 220–1600؛ النص متمركز على x=510.
ROOT = os.getcwd(); os.chdir('production/ramadan-wall')
exec(open(os.path.join(ROOT, 'production/montage/mlib.py')).read())

DUR = 10.0
CX = 510                                   # منتصف المنطقة الآمنة
WX, WY, WW, WH = 90, 800, 220, 330         # الشباك (السما ليل) — مؤشر الوقت بدل الساعة
SX, SY, SWd, SHt = 360, 780, 580, 400      # الشاشة الوحدة
T1, T2s, T3 = 2.6, 4.6, 6.6                # بدايات المشاهد ٢، ٣، ٤

def window():
    s = (f'<rect x="{WX-12}" y="{WY-12}" width="{WW+24}" height="{WH+24}" rx="10" fill="#2A3240"/>'
         f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141B3A"/><stop offset="1" stop-color="#0B0F1C"/></linearGradient></defs>'
         f'<rect x="{WX}" y="{WY}" width="{WW}" height="{WH}" fill="url(#sky)"/>')
    for (dx, dy, r) in [(30, 40, 3), (80, 90, 2), (150, 30, 3), (190, 120, 2), (50, 170, 2), (120, 150, 3), (170, 220, 2), (40, 260, 2)]:
        s += f'<circle cx="{WX+dx}" cy="{WY+dy}" r="{r}" fill="#FFFFFF" opacity="0.8"/>'
    s += (f'<circle cx="{WX+150}" cy="{WY+80}" r="34" fill="#F7E7B4"/><circle cx="{WX+164}" cy="{WY+70}" r="30" fill="#141B3A"/>'
          # بيوت نجدية بسيطة تحت
          f'<path d="M{WX} {WY+WH} V{WY+260} H{WX+70} V{WY+240} H{WX+130} V{WY+275} H{WX+WW} V{WY+WH}Z" fill="#3B2C22"/>'
          f'<rect x="{WX+30}" y="{WY+285}" width="14" height="18" fill="#FFD27A" opacity="0.8"/><rect x="{WX+160}" y="{WY+295}" width="14" height="18" fill="#FFD27A" opacity="0.8"/>'
          f'<rect x="{WX+WW/2-3}" y="{WY}" width="6" height="{WH}" fill="#2A3240"/><rect x="{WX}" y="{WY+WH/2-3}" width="{WW}" height="6" fill="#2A3240"/>')
    s += t(WX + WW / 2, WY + WH + 60, 'في الليل', 30, T2, 600)
    return s

def badge(x, y, txt, col):
    w = 30 * len(txt) * 0.62 + 44
    return f'<rect x="{x}" y="{y}" width="{w:.0f}" height="52" rx="26" fill="{col}" opacity="0.18"/>' + t(x + w / 2, y + 36, txt, 28, col, 700)

def scr(k, x, y, w, h):
    """محتوى الشاشة: 0 عرض الغداء · 1 مطفأة · 2 منيو قديم · 3 منيو العشاء الصح"""
    if k == 0:
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#3A3229"/>'
                + t(x + w / 2, y + 120, 'عرض الغداء', 64, HN, 800)
                + t(x + w / 2, y + 200, 'كبسة + لبن', 40, TX, 600)
                + f'<circle cx="{x+w/2}" cy="{y+268}" r="48" fill="#C98A3A"/><ellipse cx="{x+w/2}" cy="{y+260}" rx="40" ry="20" fill="#F7C877"/>'
                + badge(x + 24, y + h - 76, 'انتهى وقته', RED))
    if k == 1:
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#050608"/>'
                f'<path d="M{x+40} {y+30} L{x+180} {y+h-40}" stroke="#FFFFFF" stroke-width="2" opacity="0.05"/>'
                + badge(x + 24, y + h - 76, 'مطفأة', RED))
    if k == 2:
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#1B2029"/>' + t(x + w - 30, y + 74, 'المنيو', 46, DIM, 800, "start")
        for i, a in enumerate(['عصير بارد', 'آيس لاتيه', 'سلطة فواكه']):
            s += t(x + w - 30, y + 150 + i * 62, a, 34, DIM, 500, "start")
            s += f'<rect x="{x+150}" y="{y+134+i*62}" width="70" height="12" rx="6" fill="{DIM}" opacity="0.5"/>'
        return s + badge(x + 24, y + h - 76, 'قديم', RED)
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#3A3229"/>' + t(x + w - 30, y + 74, 'منيو العشاء', 46, HN, 800, "start")
    for i, a in enumerate(['قهوة سعودية', 'شاي كرك', 'لقيمات', 'تميس']):
        s += t(x + w - 30, y + 146 + i * 58, a, 34, TX, 500, "start")
        s += f'<rect x="{x+150}" y="{y+130+i*58}" width="70" height="12" rx="6" fill="{T2}" opacity="0.5"/>'
    s += (f'<circle cx="{x+64}" cy="{y+h-56}" r="32" fill="{MINT}"/>'
          f'<path d="M{x+49} {y+h-56} l11 11 l19 -21" fill="none" stroke="{BG}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    return s

def screen_wiped(tt):
    x, y, w, h = SX, SY, SWd, SHt
    k = 0; p = 0; col = RED
    for i, (ts, c) in enumerate([(T1, RED), (T2s, RED), (T3, HN)]):
        if tt >= ts - 0.0:
            k = i; p = ease((tt - ts) / (0.55 if c == HN else 0.4)); col = c
    if tt < T1: k, p = -1, 0
    a, b = (0, 0) if k < 0 else (k, k + 1)
    wx = x + w * (1 - p)
    c = (f'<defs><clipPath id="sc"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/></clipPath>'
         f'<clipPath id="so"><rect x="{x}" y="{y}" width="{max(0, wx - x):.1f}" height="{h}"/></clipPath>'
         f'<clipPath id="sn"><rect x="{wx:.1f}" y="{y}" width="{x + w - wx:.1f}" height="{h}"/></clipPath></defs>')
    c += f'<g clip-path="url(#sc)"><g clip-path="url(#so)">{scr(a, x, y, w, h)}</g>'
    if p > 0: c += f'<g clip-path="url(#sn)">{scr(b, x, y, w, h)}</g>'
    if 0 < p < 1: c += f'<rect x="{wx-4:.1f}" y="{y}" width="8" height="{h}" fill="{col}"/>'
    c += '</g>'
    return screen(x, y, w, h, c)

def scene(tt):
    # تحريك بطيء ٣٪ للمشهد كله (ولا فريم ثابت)، وبالمشهد الأخير بيصغر وبيطلع لفوق ليفسح للدعوة
    m = ease((tt - T3 - 0.6) / 0.6)
    sc = 1 + 0.03 * min(tt, T3) / T3 - 0.3 * m
    cy0 = 980; cy = cy0 - 270 * m
    g = window() + screen_wiped(tt)
    if tt >= T3 + 0.4:                     # توهّج نعناعي خفيف = «بعد»
        g = f'<rect x="{SX-30}" y="{SY-30}" width="{SWd+60}" height="{SHt+60}" rx="24" fill="{MINT}" opacity="{0.10*ease((tt-T3-0.4)/0.4):.3f}"/>' + g
    return f'<g transform="translate({CX},{cy}) scale({sc:.4f}) translate({-CX},{-cy0})">{g}</g>'

def head(tt, t0, t1, lines, counter=None):
    a = ease((tt - t0) / 0.35) * (1 - ease((tt - t1) / 0.3)) if t0 > 0 else (1 - ease((tt - t1) / 0.3))
    dy = 30 * (1 - ease((tt - t0) / 0.35)) if t0 > 0 else 0
    s = f'<g opacity="{a:.3f}" transform="translate(0,{dy:.1f})">'
    if counter:
        s += t(CX, 410, counter, 34, T2, 600)
    for i, (txt, col, size) in enumerate(lines):
        s += t(CX, 510 + i * 95, txt, size, col, 800)
    return s + '</g>'

def body(tt):
    b = f'<rect width="1080" height="1920" fill="{BG}"/>' + DEFS
    b += f'<circle cx="{CX}" cy="960" r="540" fill="{HN}" opacity="0.04"/>'
    b += f'<g opacity="{ease((tt-0.6)/0.4)*(1-ease((tt-T3)/0.3)):.3f}">' + lock(352, 236, 0.40) + '</g>'
    b += scene(tt)
    # المشهد ١: الهوك ظاهر من أول فريم
    b += head(tt, 0, T1 - 0.25, [('عرض الغداء…', TX, 76), ('وما زال يعمل', HN, 76), ('في الليل؟', HN, 76)],
              counter='١ / ٣ أشياء يراها زبونك')
    b += head(tt, T1 + 0.1, T2s - 0.25, [('شاشة مطفأة', TX, 88)], counter='٢ / ٣ أشياء يراها زبونك')
    b += head(tt, T2s + 0.1, T3 - 0.25, [('منيو قديم', TX, 88)], counter='٣ / ٣ أشياء يراها زبونك')
    # المشهد ٤: الحل
    a = ease((tt - T3 - 0.3) / 0.4)
    b += (f'<g opacity="{a:.3f}">' + t(CX, 330, 'كل شيء يتبدّل', 76, TX, 800) + t(CX, 425, 'وحده في وقته', 76, HN, 800) + '</g>')
    o = ease((tt - T3 - 1.0) / 0.4)
    b += (f'<g opacity="{o:.3f}">' + t(CX, 1010, 'أرسل صورة المنيو على واتساب', 40, TX, 700)
          + t(CX, 1066, 'ونرجع لك بتصميم لمكانك', 36, T2, 500) + t(CX, 1116, 'على الشاشات', 36, T2, 500) + '</g>')
    b += f'<g transform="translate(-30,0)">' + cta_block(tt, T3 + 1.3, 'أرسله لشريكك', y=1190) + '</g>'
    return b

frame = lambda tt: looped(body, tt, DUR)

if __name__ == '__main__':
    out = os.path.join(ROOT, 'reels/2027-01'); os.makedirs(out, exist_ok=True)
    if sys.argv[1] == 'keys':
        for tt in [float(a) for a in (sys.argv[2:] or ['0.0', '3.5', '5.5', '9.0'])]:
            png(frame(tt), f'/tmp/k3_{tt}.png')
    else:
        render(frame, DUR, f'{out}/PopupPush_three_things_reel.mp4')
