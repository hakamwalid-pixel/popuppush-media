import os, sys
# المونتير — نسخة v2 من ريلز جدار رمضان (١١ ديسمبر ٢٠٢٦، فحص جودة المجدول).
# السبب: النسخ الأصلية (production/ramadan-wall/reelgen.py) بتفتح على شاشة «المباراة» بملعب — ممنوع لحد ١٧ ديسمبر (D-20261207-3 بند ١ب)،
# وكانت 720x1280 بـ24fps، والدعوة واللوغو برّا المنطقة الآمنة، وبدون كرت الواتساب.
# v2: الشاشة الثالثة صارت «الطلبات الجاهزة» (ميزة من الموقع)، المنيو بطابع سعودي، 1080x1920، 30fps، كل شي جوّا x 70–950 · y 220–1600،
#     حبة «شوف رمضان على شاشاتك» + كرت واتساب + «ديمو مجاني على مكانك» + «أرسله لمدير الفرع».
# من جذر الريبو: python3 production/montage/ramadan_wall_v2.py <prayer|menu|suhoor|montage|iftar|lanterns|taraweeh> [keys t ...]
ROOT = os.getcwd(); os.chdir('production/ramadan-wall')
exec(open(os.path.join(ROOT, 'production/montage/mlib.py')).read())
for _f in ['art_r.py', 'art_r2.py', 'art.py', 'art_sa.py']:
    exec(open(_f).read())

DUR = 9.0; CX = 510
setup(278, 495, 6, x0=510 - (3 * 278 + 2 * 6) / 2)
WY = 672

def separate(y):
    s = ''
    x, yy, w, h = scr_rect(0, y); s += f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="url(#scr)"/>'
    s += t(x + w - 24, yy + 66, 'المنيو', 40, HN, 700, "start")
    for k, a in enumerate(['قهوة سعودية', 'شاي كرك', 'لقيمات', 'تميس']):
        s += t(x + w - 24, yy + 136 + k * 58, a, 28, TX, 500, "start") + f'<rect x="{x+22}" y="{yy+124+k*58}" width="22" height="10" rx="5" fill="{T2}" opacity="0.6"/>'
    x, yy, w, h = scr_rect(1, y); s += f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="url(#scr2)"/>'
    s += t(x + w / 2, yy + h * 0.42, 'عرض', 52, HN) + t(x + w / 2, yy + h * 0.42 + 66, 'اليوم', 52, HN) + t(x + w / 2, yy + h * 0.42 + 126, 'قهوة + تمر', 28, TX, 500)
    x, yy, w, h = scr_rect(2, y); s += f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="#10261F"/>'
    s += t(x + w / 2, yy + 66, 'الطلبات', 38, MINT, 800) + t(x + w / 2, yy + 112, 'الجاهزة', 38, MINT, 800)
    for k, n in enumerate(['١٠٤', '١٠٥', '١٠٦']):
        s += (f'<rect x="{x+40}" y="{yy+150+k*92}" width="{w-80}" height="72" rx="14" fill="#0D1016" opacity="0.6"/>'
              + t(x + w / 2, yy + 200 + k * 92, n, 44, TX, 800))
    return s

def lab_mid(txt, dy, size=46, col="#FFE2A3"):
    def f(y):
        x, yy, w, h = scr_rect(1, y); return t(x + w / 2, yy + dy, txt, size, col, 800)
    return f

def menu_lab(y):
    s = ''
    items = {2: ('الإفطار', ['تمر وقهوة', 'شوربة', 'سمبوسة', 'لقيمات']), 0: ('السحور', ['فول', 'تميس', 'شكشوكة', 'شاي'])}
    for i, (ttl, its) in items.items():
        x, yy, w, h = scr_rect(i, y)
        s += f'<rect x="{x+16}" y="{yy+110}" width="{w-32}" height="300" rx="16" fill="#0D1016" opacity="0.6"/>'
        s += t(x + w / 2, yy + 162, ttl, 40, HN, 800)
        for k, it in enumerate(its): s += t(x + w / 2, yy + 218 + k * 50, it, 29, TX, 500)
    x, yy, w, h = scr_rect(1, y)
    s += t(x + w / 2, yy + h - 110, 'منيو رمضان', 38, "#FFE2A3", 800) + t(x + w / 2, yy + h - 68, 'يتبدّل وحده', 30, TX, 500)
    return s

def eid_free(tag):  # الجدارية العامة بدون عيد
    return mural(tag)

REELS = {
    'prayer':  ('PopupPush_ramadan_prayer_wall_reel_v2', 'وقت الصلاة؟', 'شاشاتك تعرف', 'الشاشات تتوقف وقت الصلاة', lambda: prayer_mural('P'), lab_mid('وقت الصلاة', 62, 42)),
    'menu':    ('PopupPush_ramadan_menu_reel_v2', 'منيو رمضان', 'يتبدّل وحده', 'الإفطار… ثم السحور', lambda: menu_mural('N'), menu_lab),
    'suhoor':  ('PopupPush_ramadan_suhoor_reel_v2', 'السحور على', 'جدار فيديو واحد', 'وبلمسة: ليل رمضان على الثلاث', lambda: suhoor_mural('S'), lab_mid('عرض السحور', 70, 38)),
    'iftar':   ('PopupPush_ramadan_iftar_reel_v2', 'الإفطار على', 'جدار فيديو واحد', 'وبلمسة: غروب رمضان على الثلاث', lambda: iftar_mural('I'), lab_mid('عرض الإفطار', 70, 38)),
    'taraweeh':('PopupPush_ramadan_taraweeh_reel_v2', 'قهوة بعد', 'التراويح', 'وبلمسة: الدلّة على الثلاث', lambda: mural('K'), lab_mid('بعد التراويح', 60, 40)),
    'lanterns':('PopupPush_ramadan_lanterns_reel_v2', 'فوانيس رمضان', 'على جدار واحد', 'وبلمسة: فوانيس الحارة على الثلاث', lambda: lanterns_mural('L', 0.2), lab_mid('مبارك عليكم الشهر', 62, 34)),
    'montage': ('PopupPush_ramadan_montage_reel_v2', 'جدار رمضان', 'كل ليلة بشكل', 'فوانيس، إفطار، سحور، صلاة', None, None),
}
MONTAGE = None
def montage_list():
    def ldeco(y):
        x, yy, w, h = scr_rect(1, y)
        return (f'<rect x="{x+18}" y="{yy+330}" width="{w-36}" height="112" rx="20" fill="#0D1016" opacity="0.78"/>'
                + lab_mid('مبارك عليكم', 376, 38)(y) + lab_mid('الشهر', 426, 38)(y))
    return [(lanterns_mural('L', 0.2), ldeco), (iftar_mural('I'), lab_mid('عرض الإفطار', 70, 38)),
            (suhoor_mural('S'), lab_mid('عرض السحور', 70, 38)), (prayer_mural('P'), lab_mid('وقت الصلاة', 62, 42))]

def cta(tt, t0, y=1395):
    a = ease((tt - t0) / 0.45) * (1 - ease((tt - 8.0) / 0.4)); b = ease((tt - t0 - 0.5) / 0.45) * (1 - ease((tt - 8.0) / 0.4))
    s = (f'<g opacity="{a:.3f}"><rect x="{CX-300}" y="{y}" width="600" height="96" rx="48" fill="{HN}"/>'
         + t(CX, y + 64, 'شوف رمضان على شاشاتك', 42, BG, 800) + '</g>')
    s += (f'<g opacity="{b:.3f}">' + wa(300, y + 152, 0.42) + t(300, y + 200, 'واتساب', 18, TX, 500)
          + t(590, y + 148, 'ديمو مجاني على مكانك', 32, TX, 700) + '</g>')
    return s

def make_body(key):
    out, h1, h2, chip2, art_fn, label_fn = REELS[key]
    ml = montage_list() if key == 'montage' else None
    static_art = None if ml else art_fn()
    Wt = 3 * SW + 2 * GAP
    def body(tt):
        p = ease((tt - 1.2) / 0.7) if tt < 7.9 else 1 - ease((tt - 7.9) / 0.7)
        b = f'<rect width="1080" height="1920" fill="{BG}"/>' + DEFS
        b += f'<circle cx="{CX}" cy="900" r="520" fill="{HN}" opacity="0.04"/>'
        b += lock(352, 236, 0.40)
        b += t(CX, 432, h1, 76) + t(CX, 522, h2, 76, HN)
        a1 = 1 - ease((tt - 1.2) / 0.3) if tt < 7.9 else ease((tt - 8.25) / 0.3)
        a2c = ease((tt - 1.55) / 0.3) * (1 - ease((tt - 7.9) / 0.3))
        b += f'<g opacity="{a1:.3f}">' + chip(CX, 612, '١', 'كل شاشة تعرض قسمها') + '</g>'
        b += f'<g opacity="{a2c:.3f}">' + chip(CX, 612, '٢', chip2, 620) + '</g>'
        # تحريك بطيء ٣٪ للجدار (حركة من أول فريم)
        z = 1 + 0.03 * ease(min(tt, 7.9) / 7.9); cy0 = WY + SH / 2
        wall = frame_wall(WY, 's') + separate(WY)
        if ml:
            idx = min(len(ml) - 1, int(max(0, tt - 1.2) / 1.6)); artsvg, lab = ml[idx]
        else:
            artsvg, lab = static_art, label_fn
        art = f'<g transform="translate({X0},{WY}) scale({Wt/870},{SH/508})">{artsvg}</g>'
        m = ''.join(f'<g clip-path="url(#s{i})">{art}</g>' for i in range(3)) + lab(WY)
        wx = X0 + Wt * (1 - p)
        wall += f'<defs><clipPath id="wipe"><rect x="{wx:.1f}" y="0" width="1080" height="1920"/></clipPath></defs><g clip-path="url(#wipe)">{m}</g>'
        if 0 < p < 1: wall += f'<rect x="{wx-4:.1f}" y="{WY+7}" width="8" height="{SH-14}" fill="{HN}"/>'
        b += f'<g transform="translate({CX},{cy0}) scale({z:.4f}) translate({-CX},{-cy0})">{wall}</g>'
        a3 = ease((tt - 2.6) / 0.5) * (1 - ease((tt - 8.0) / 0.4))
        b += (f'<g opacity="{a3:.3f}">' + t(CX, 1252, 'نحوّل شاشاتك نفسها إلى جدار فيديو', 42, TX)
              + t(CX, 1306, 'بدون أجهزة إضافية', 40, HN) + t(CX, 1352, 'من تطبيق PopupPush أو منصة PopupPush', 28, T2, 500) + '</g>')
        b += cta(tt, 3.6)
        b += f'<g opacity="{1-ease((tt-3.2)/0.3)+ease((tt-8.45)/0.3):.3f}">' + t(CX, 1460, 'أرسله لمدير الفرع', 30, T2, 500) + '</g>'
        b += f'<g opacity="{ease((tt-4.1)/0.45)*(1-ease((tt-8.0)/0.4)):.3f}">' + t(590, 1590, 'أرسله لمدير الفرع', 28, HN, 600) + '</g>'
        return b
    return out, body

if __name__ == '__main__':
    key = sys.argv[1]; out, body = make_body(key)
    frame = lambda tt: looped(body, tt, DUR, xf=0.3)
    dest = os.path.join(ROOT, 'reels/ramadan-wall')
    if len(sys.argv) > 2 and sys.argv[2] == 'keys':
        for tt in [float(a) for a in (sys.argv[3:] or ['0.0', '4.5', '7.0'])]:
            png(frame(tt), f'/tmp/v2_{key}_{tt}.png')
    else:
        render(frame, DUR, f'{dest}/{out}.mp4')
