import os, sys
# المونتير — ريل «كم تكلفة شاشة منيو؟» (طلب نشر ٢٠٢٧-٠١-٠٧، PAS). من جذر الريبو: python3 production/montage/price_per_screen.py keys|render
# المصدر: باقة المحتوى ٥٠ ريال/شاشة/شهر + «لا تشمل ضريبة القيمة المضافة» (popuppush.com، /areas/popuppush-marketing-core.md)
ROOT = os.getcwd(); os.chdir('production/ramadan-wall')
exec(open(os.path.join(ROOT, 'production/montage/mlib.py')).read())

DUR = 10.0
SX = [45, 385, 725]; SY = 600; SWd = 310; SHt = 500

def content(kind, x, y, w, h):
    if kind == 0:   # منيو
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#151A23"/>' + t(x + w - 24, y + 66, 'المنيو', 40, HN, 800, "start")
        for k, a in enumerate(['قهوة سعودية', 'شاي كرك', 'لاتيه', 'تمر', 'كيكة']):
            s += t(x + w - 24, y + 136 + k * 60, a, 30, TX, 500, "start")
            s += f'<rect x="{x+24}" y="{y+120+k*60}" width="60" height="12" rx="6" fill="{T2}" opacity="0.5"/>'
        return s
    if kind == 1:   # عرض
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#3A3229"/>'
                + t(x + w / 2, y + h * 0.36, 'عرض', 60, HN, 800) + t(x + w / 2, y + h * 0.36 + 76, 'اليوم', 60, HN, 800)
                + t(x + w / 2, y + h * 0.36 + 150, 'قهوة + كيكة', 32, TX, 500))
    # حلى
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#14324A"/>'
            + f'<circle cx="{x+w/2}" cy="{y+h*0.36}" r="70" fill="{HN}" opacity="0.9"/>'
            + f'<circle cx="{x+w/2-30}" cy="{y+h*0.36-20}" r="18" fill="#F7C877"/><circle cx="{x+w/2+26}" cy="{y+h*0.36+10}" r="16" fill="#F7C877"/>'
            + t(x + w / 2, y + h * 0.36 + 150, 'لقيمات', 50, TX, 800))

def screens(tt, sc=1.0, yy=SY):
    s = ''
    for i in range(3):
        x = SX[i]; y = SY; w = SWd; h = SHt
        ph = tt / 0.9 + i * 0.33               # كل شاشة بتتبدّل بوقتها
        k = int(ph) % 3; f = ease((ph - int(ph) - 0.7) / 0.3)
        wx = x + w * (1 - f)                     # مسح من اليمين بدل تذويب (نص نظيف)
        c = (f'<defs><clipPath id="cl{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/></clipPath>'
             f'<clipPath id="cw{i}"><rect x="{x}" y="{y}" width="{max(0,wx-x):.1f}" height="{h}"/></clipPath>'
             f'<clipPath id="cn{i}"><rect x="{wx:.1f}" y="{y}" width="{x+w-wx:.1f}" height="{h}"/></clipPath></defs>')
        c += f'<g clip-path="url(#cl{i})"><g clip-path="url(#cw{i})">{content(k, x, y, w, h)}</g>'
        c += f'<g clip-path="url(#cn{i})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#151A23"/>{content((k+1)%3, x, y, w, h)}</g>'
        if 0 < f < 1: c += f'<rect x="{wx-3:.1f}" y="{y}" width="6" height="{h}" fill="{HN}"/>'
        c += '</g>'
        s += screen(x, y, w, h, c)
    cy = SY + SHt / 2
    return f'<g transform="translate(540,{yy + SHt*sc/2}) scale({sc}) translate(-540,{-cy})">{s}</g>'

def body(tt):
    b = f'<rect width="1080" height="1920" fill="{BG}"/>' + DEFS
    b += f'<circle cx="540" cy="850" r="520" fill="{HN}" opacity="0.04"/>'
    # الهوك (ظاهر من أول فريم) ← بعدين الاسم
    hA = 1 - ease((tt - 1.9) / 0.4)
    b += f'<g opacity="{hA:.3f}">' + t(540, 300, 'كم تكلفة', 92, TX, 800) + t(540, 420, 'شاشة منيو؟', 104, HN, 800) + '</g>'
    b += f'<g opacity="{ease((tt-0.9)/0.4):.3f}">' + lock(375, 90, 0.42) + '</g>'
    # الشاشات: كبيرة أول ثانيتين، بعدين بتصغر لتحت
    m = ease((tt - 1.9) / 0.6)
    sc = 1 - 0.2 * m; yy = SY + (880 - SY) * m
    b += screens(tt, sc, yy)
    # السعر (٢–٥ ث)
    pA = ease((tt - 2.2) / 0.4) * (1 - ease((tt - 4.9) / 0.4))
    b += (f'<g opacity="{pA:.3f}">' + t(540, 400, '٥٠ ريال', 150, HN, 800)
          + t(540, 510, 'للشاشة شهرياً', 64, TX, 700)
          + t(540, 585, 'لا تشمل ضريبة القيمة المضافة', 30, T2, 500)
          + t(540, 700, 'باقة المحتوى', 40, TX, 600) + '</g>')
    # الميزة (٥–٨ ث)
    fA = ease((tt - 5.1) / 0.4) * (1 - ease((tt - 7.9) / 0.4))
    b += (f'<g opacity="{fA:.3f}">' + t(540, 360, 'المنيو والعروض والجدولة', 64, TX, 800)
          + t(540, 450, 'على كل شاشاتك', 64, HN, 800)
          + t(540, 560, 'من لوحة تحكم واحدة', 38, T2, 500)
          + t(540, 615, 'أو من تطبيق PopupPush', 38, T2, 500) + '</g>')
    # الدعوة (٨–١٠ ث)
    eA = ease((tt - 8.0) / 0.4)
    b += f'<g opacity="{eA:.3f}">' + t(540, 400, 'شاشاتك جاهزة', 76, TX, 800) + t(540, 500, 'لتعمل أكثر.', 76, HN, 800) + '</g>'
    b += cta_block(tt, 8.1, 'أرسله لشريكك', y=1560)
    return b

frame = lambda tt: looped(body, tt, DUR)

if __name__ == '__main__':
    out = os.path.join(ROOT, 'reels/2027-01'); os.makedirs(out, exist_ok=True)
    if sys.argv[1] == 'keys':
        for tt in [float(a) for a in (sys.argv[2:] or ['0.5', '3.5', '6.5', '9.2'])]:
            png(frame(tt), f'/tmp/k1_{tt}.png')
    else:
        render(frame, DUR, f'{out}/PopupPush_menu_screen_price_reel.mp4')
