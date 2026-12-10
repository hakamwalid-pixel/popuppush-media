import os, sys
# المونتير — ريل اعتراضات «شاشاتي الحالية… تنفع؟» (طلب نشر ٢٠٢٧-٠١-١١، BAB).
# من جذر الريبو: python3 production/montage/existing_screens.py keys [t ...] | render
# المصدر: جواب الموقع الرسمي «نعم في أغلب الحالات. في الديمو نرى شاشاتك ونحدّد الحل الأنسب لها» + العرض المجاني (D-20261209-1).
# ممنوع هون: شرح تقني، «بدون أجهزة إضافية» مطلقة، «نركّب ونجهّز»، أي وعد بمدة. المنطقة الآمنة x 70–950 · y 220–1600.
ROOT = os.getcwd(); os.chdir('production/ramadan-wall')
exec(open(os.path.join(ROOT, 'production/montage/mlib.py')).read())

DUR = 10.0
CX = 510
SX = [80, 375, 670]; SY = 800; SWd = 270; SHt = 420
TON, TEND = 2.8, 6.9

def lantern(cx, cy, sc=1.0):
    return (f'<g transform="translate({cx},{cy}) scale({sc})">'
            f'<line x1="0" y1="-90" x2="0" y2="-40" stroke="#C9A27A" stroke-width="3"/>'
            f'<path d="M-14 -40 H14 L22 -26 H-22Z" fill="{HN}"/>'
            f'<path d="M-24 -26 H24 L30 30 Q0 46 -30 30Z" fill="#7A4A1E"/>'
            f'<path d="M-16 -18 H16 L20 26 Q0 36 -20 26Z" fill="#FFD27A" opacity="0.9"/>'
            f'<path d="M-24 -26 H24 M-28 8 H28" stroke="{HN}" stroke-width="4"/>'
            f'<path d="M-10 40 H10 L0 56Z" fill="{HN}"/></g>')

def content(i, x, y, w, h):
    if i == 0:      # منيو
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#3A3229"/>' + t(x + w - 22, y + 66, 'المنيو', 40, HN, 800, "start")
        for k, a in enumerate(['قهوة سعودية', 'شاي كرك', 'لقيمات', 'تميس']):
            s += t(x + w - 22, y + 134 + k * 58, a, 28, TX, 500, "start")
            s += f'<rect x="{x+22}" y="{y+120+k*58}" width="46" height="11" rx="5" fill="{T2}" opacity="0.5"/>'
        return s
    if i == 1:      # عرض اليوم
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#14324A"/>'
                + t(x + w / 2, y + 110, 'عرض', 56, HN, 800) + t(x + w / 2, y + 180, 'اليوم', 56, HN, 800)
                + f'<circle cx="{x+w/2}" cy="{y+275}" r="50" fill="{HN}" opacity="0.9"/>'
                + f'<circle cx="{x+w/2-22}" cy="{y+262}" r="14" fill="#F7C877"/><circle cx="{x+w/2+20}" cy="{y+284}" r="13" fill="#F7C877"/><circle cx="{x+w/2+4}" cy="{y+250}" r="11" fill="#F7C877"/>'
                + t(x + w / 2, y + 375, 'لقيمات', 36, TX, 700))
    # جدار رمضان صغير بطابع سعودي
    s = (f'<defs><linearGradient id="rmd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141B3A"/><stop offset="1" stop-color="#0B0F1C"/></linearGradient></defs>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="url(#rmd)"/>')
    for (dx, dy) in [(30, 40), (200, 30), (240, 110), (60, 150), (150, 60)]:
        s += f'<circle cx="{x+dx}" cy="{y+dy}" r="2.5" fill="#fff" opacity="0.8"/>'
    s += f'<circle cx="{x+w/2}" cy="{y+70}" r="30" fill="#F7E7B4"/><circle cx="{x+w/2+13}" cy="{y+62}" r="27" fill="#141B3A"/>'
    s += lantern(x + 60, y + 190, 0.8) + lantern(x + w - 60, y + 175, 0.8)
    s += t(x + w / 2, y + 290, 'مبارك عليكم', 34, HN, 800) + t(x + w / 2, y + 336, 'الشهر', 34, HN, 800)
    s += (f'<path d="M{x} {y+h} V{y+h-46} H{x+70} V{y+h-62} H{x+120} V{y+h-40} H{x+190} V{y+h-56} H{x+w} V{y+h}Z" fill="#3B2C22"/>'
          f'<rect x="{x+90}" y="{y+h-34}" width="10" height="14" fill="#FFD27A" opacity="0.85"/><rect x="{x+215}" y="{y+h-30}" width="10" height="14" fill="#FFD27A" opacity="0.85"/>')
    return s

def screens(tt, sc, cy):
    s = ''
    for i in range(3):
        x = SX[i]; y = SY; w = SWd; h = SHt
        p = ease((tt - TON - i * 0.18) / 0.5)        # مسح عسلي، شاشة ورا شاشة
        wx = x + w * (1 - p)
        c = (f'<defs><clipPath id="c{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/></clipPath>'
             f'<clipPath id="o{i}"><rect x="{x}" y="{y}" width="{max(0, wx - x):.1f}" height="{h}"/></clipPath>'
             f'<clipPath id="n{i}"><rect x="{wx:.1f}" y="{y}" width="{x + w - wx:.1f}" height="{h}"/></clipPath></defs>')
        c += (f'<g clip-path="url(#c{i})"><g clip-path="url(#o{i})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#050608"/>'
              f'<path d="M{x+30} {y+24} L{x+120} {y+h-30}" stroke="#fff" stroke-width="2" opacity="0.05"/></g>')
        if p > 0: c += f'<g clip-path="url(#n{i})">{content(i, x, y, w, h)}</g>'
        if 0 < p < 1: c += f'<rect x="{wx-4:.1f}" y="{y}" width="8" height="{h}" fill="{HN}"/>'
        c += '</g>'
        s += screen(x, y, w, h, c)
    on = ease((tt - TON - 0.8) / 0.4)
    glow = f'<rect x="{SX[0]-30}" y="{SY-30}" width="{SX[2]+SWd-SX[0]+60}" height="{SHt+60}" rx="24" fill="{MINT}" opacity="{0.08*on:.3f}"/>'
    cy0 = SY + SHt / 2
    return f'<g transform="translate({CX},{cy}) scale({sc:.4f}) translate({-CX},{-cy0})">{glow}{s}</g>'

def body(tt):
    b = f'<rect width="1080" height="1920" fill="{BG}"/>' + DEFS
    b += f'<circle cx="{CX}" cy="1000" r="540" fill="{HN}" opacity="0.04"/>'
    # جدار المطعم: خط سدو رفيع فوق الشاشات (طابع سعودي، بدون معالم)
    b += f'<g opacity="{ease((tt-0.6)/0.4)*(1-ease((tt-TEND)/0.3)):.3f}">' + lock(352, 236, 0.40) + '</g>'
    # الشاشات: تحريك بطيء ٣٪، وبالمشهد الأخير بتصغر وبتطلع لفوق
    m = ease((tt - TEND) / 0.6)
    sc = 1 + 0.03 * min(tt, TEND) / TEND - 0.32 * m
    cy = SY + SHt / 2 - 300 * m
    b += f'<g opacity="{1-m:.3f}"><rect x="70" y="720" width="880" height="10" rx="5" fill="#B0413E" opacity="0.5"/><rect x="70" y="734" width="880" height="4" rx="2" fill="{HN}" opacity="0.5"/></g>'
    b += screens(tt, sc, cy)
    # المشهد ١: الهوك (ظاهر من أول فريم)
    a1 = 1 - ease((tt - TON + 0.3) / 0.3)
    b += (f'<g opacity="{a1:.3f}">' + t(CX, 400, 'سؤال نسمعه كثيراً', 34, T2, 600)
          + t(CX, 510, 'شاشاتي الحالية…', 84, TX, 800) + t(CX, 625, 'تنفع؟', 104, HN, 800) + '</g>')
    # المشهد ٢: الجواب
    a2 = ease((tt - TON - 0.6) / 0.4) * (1 - ease((tt - TEND) / 0.3))
    dy = 30 * (1 - ease((tt - TON - 0.6) / 0.4))
    b += (f'<g opacity="{a2:.3f}" transform="translate(0,{dy:.1f})">' + t(CX, 470, 'نعم', 120, MINT, 800)
          + t(CX, 640, 'في أغلب الحالات', 72, TX, 800) + '</g>')
    # المشهد ٣: الديمو + العرض المجاني + الدعوة
    a3 = ease((tt - TEND - 0.2) / 0.4)
    b += (f'<g opacity="{a3:.3f}">' + t(CX, 330, 'وفي الديمو نحدّد', 70, TX, 800) + t(CX, 425, 'الأنسب لشاشاتك', 70, HN, 800) + '</g>')
    a4 = ease((tt - TEND - 0.7) / 0.4)
    b += f'<g opacity="{a4:.3f}">' + t(CX, 1030, 'أرسل صورة شاشاتك', 42, TX, 700) + t(CX, 1088, 'على واتساب', 42, TX, 700) + '</g>'
    b += f'<g transform="translate(-30,0)">' + cta_block(tt, TEND + 0.9, 'أرسله لشريكك', y=1170) + '</g>'
    return b

frame = lambda tt: looped(body, tt, DUR)

if __name__ == '__main__':
    out = os.path.join(ROOT, 'reels/2027-01'); os.makedirs(out, exist_ok=True)
    if sys.argv[1] == 'keys':
        for tt in [float(a) for a in (sys.argv[2:] or ['0.0', '4.5', '9.0'])]:
            png(frame(tt), f'/tmp/k4_{tt}.png')
    else:
        render(frame, DUR, f'{out}/PopupPush_existing_screens_reel.mp4')
