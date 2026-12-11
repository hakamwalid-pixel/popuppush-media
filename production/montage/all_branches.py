import os, sys
# المونتير — ريل «كيف تغيّر المنيو في كل الفروع؟» (طلب نشر ٢٠٢٧-٠١-٠٨، BAB). من جذر الريبو: python3 production/montage/all_branches.py keys|render
# المصدر: «كل الفروع من حساب واحد، وكل مدير يرى فرعه» + «من تطبيق PopupPush» (popuppush.com، /areas/popuppush-marketing-core.md، D-20261122-1)
# بدون أسعار رقمية على الشاشات (قاعدة: ولا رقم مش مكتوب بالذاكرة أو الموقع) — «قبل» = كل فرع على منيو مختلف/قديم
ROOT = os.getcwd(); os.chdir('production/ramadan-wall')
exec(open(os.path.join(ROOT, 'production/montage/mlib.py')).read())

DUR = 10.0
SX = [45, 385, 725]; SY = 560; SWd = 310; SHt = 500
NAMES = ['الفرع الأول', 'الفرع الثاني', 'الفرع الثالث']
OLD = [('منيو الصيف', ['عصير بارد', 'آيس لاتيه', 'سلطة فواكه']),
       ('منيو الغداء', ['برجر', 'باستا', 'عصير']),
       ('عرض انتهى', ['قهوة + كيكة', 'كرواسون'])]
NEW = ('منيو الشتاء', ['قهوة سعودية', 'شاي كرك', 'لقيمات', 'تميس'])

def bmenu(x, y, w, h, title, items, old):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{"#1B2029" if old else "#3A3229"}"/>'
    s += t(x + w - 24, y + 70, title, 38, DIM if old else HN, 800, "start")
    for k, a in enumerate(items):
        s += t(x + w - 24, y + 145 + k * 62, a, 30, DIM if old else TX, 500, "start")
        s += f'<rect x="{x+24}" y="{y+129+k*62}" width="56" height="12" rx="6" fill="{DIM if old else T2}" opacity="0.5"/>'
    if old:
        s += (f'<rect x="{x+20}" y="{y+h-80}" width="110" height="52" rx="26" fill="{RED}" opacity="0.18"/>'
              + t(x + 75, y + h - 44, 'قديم', 28, RED, 700))
    else:
        s += (f'<circle cx="{x+60}" cy="{y+h-54}" r="30" fill="{MINT}"/>'
              f'<path d="M{x+46} {y+h-54} l10 10 l18 -20" fill="none" stroke="{BG}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    return s

def branches(tt):
    p = ease((tt - 3.9) / 0.6)          # المسح لكل الفروع بنفس اللحظة
    s = ''
    for i in range(3):
        x = SX[i]; y = SY; w = SWd; h = SHt
        wx = x + w * (1 - p)
        c = (f'<defs><clipPath id="o{i}"><rect x="{x}" y="{y}" width="{max(0,wx-x):.1f}" height="{h}"/></clipPath>'
             f'<clipPath id="n{i}"><rect x="{wx:.1f}" y="{y}" width="{x+w-wx:.1f}" height="{h}"/></clipPath></defs>')
        c += f'<g clip-path="url(#o{i})">{bmenu(x, y, w, h, OLD[i][0], OLD[i][1], True)}</g>'
        c += f'<g clip-path="url(#n{i})">{bmenu(x, y, w, h, NEW[0], NEW[1], False)}</g>'
        if 0 < p < 1: c += f'<rect x="{wx-3:.1f}" y="{y}" width="6" height="{h}" fill="{HN}"/>'
        s += screen(x, y, w, h, c)
        s += t(x + w / 2, y + h + 100, NAMES[i], 30, T2, 600)
    return s

def phone(tt):
    a = ease((tt - 2.9) / 0.4) * (1 - ease((tt - 6.7) / 0.4))
    if a <= 0: return ''
    x, y, w, h = 390, 1270, 300, 470
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="40" fill="#1A1F28" stroke="#3A4252" stroke-width="4"/>'
         f'<rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" rx="28" fill="{L1}"/>'
         f'<rect x="{x+w/2-40}" y="{y+26}" width="80" height="10" rx="5" fill="#3A4252"/>')
    s += t(x + w - 36, y + 90, 'المنيو', 30, TX, 700, "start")
    for k, a2 in enumerate(NEW[1][:3]):
        s += f'<rect x="{x+34}" y="{y+120+k*58}" width="{w-68}" height="44" rx="12" fill="{L2}"/>' + t(x + w - 50, y + 150 + k * 58, a2, 22, TX, 500, "start")
    pressed = 3.75 < tt < 4.0
    tap = ease((tt - 3.4) / 0.25) * (1 - ease((tt - 4.3) / 0.3))
    cx, cy = x + w / 2, y + h - 83
    # حلقة اللمسة ورا الزر (ما بتغطّي النص)، والزر بيفتح لونه لحظة الضغط
    s += f'<g opacity="{tap:.3f}"><rect x="{x+34-18*ease((tt-3.6)/0.6):.1f}" y="{y+h-118-18*ease((tt-3.6)/0.6):.1f}" width="{w-68+36*ease((tt-3.6)/0.6):.1f}" height="{70+36*ease((tt-3.6)/0.6):.1f}" rx="50" fill="none" stroke="{HN}" stroke-width="5"/></g>'
    s += (f'<rect x="{x+34}" y="{y+h-118}" width="{w-68}" height="70" rx="35" fill="{"#F7C877" if pressed else HN}"/>'
          + t(x + w / 2, y + h - 73, 'انشر على كل الفروع', 22, BG, 800))
    return f'<g opacity="{a:.3f}">{s}</g>'

def body(tt):
    b = f'<rect width="1080" height="1920" fill="{BG}"/>' + DEFS
    b += f'<circle cx="540" cy="820" r="520" fill="{HN}" opacity="0.04"/>'
    hA = 1 - ease((tt - 2.8) / 0.35)
    b += f'<g opacity="{hA:.3f}">' + t(540, 290, 'كيف تغيّر المنيو', 84, TX, 800) + t(540, 400, 'في كل الفروع؟', 92, HN, 800) + '</g>'
    b += f'<g opacity="{ease((tt-1.0)/0.4):.3f}">' + lock(375, 90, 0.42) + '</g>'
    mA = ease((tt - 3.0) / 0.35) * (1 - ease((tt - 6.8) / 0.35))
    b += f'<g opacity="{mA:.3f}">' + t(540, 290, 'لمسة واحدة', 84, TX, 800) + t(540, 395, 'والمنيو الجديد في كل فرع', 62, HN, 800) + '</g>'
    b += branches(tt)
    b += phone(tt)
    pA = ease((tt - 4.6) / 0.4) * (1 - ease((tt - 6.7) / 0.4))
    b += f'<g opacity="{pA:.3f}">' + t(540, 1830, 'من تطبيق PopupPush أو منصة PopupPush', 32, T2, 500) + '</g>'
    eA = ease((tt - 7.0) / 0.4)
    b += f'<g opacity="{eA:.3f}">' + t(540, 290, 'كل الفروع من حساب واحد،', 66, TX, 800) + t(540, 390, 'وكل مدير يرى فرعه', 66, HN, 800) + '</g>'
    b += cta_block(tt, 7.2, 'أرسله لمدير الفرع', y=1560)
    return b

frame = lambda tt: looped(body, tt, DUR)

if __name__ == '__main__':
    out = os.path.join(ROOT, 'reels/2027-01'); os.makedirs(out, exist_ok=True)
    if sys.argv[1] == 'keys':
        for tt in [float(a) for a in (sys.argv[2:] or ['1.2', '4.2', '5.5', '8.8'])]:
            png(frame(tt), f'/tmp/k2_{tt}.png')
    else:
        render(frame, DUR, f'{out}/PopupPush_all_branches_menu_reel.mp4')
