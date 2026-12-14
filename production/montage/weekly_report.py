import os, sys, subprocess, math
# المونتير — ريل ٢١ ديسمبر ٢٠٢٦ «كم مرة ظهر عرضك؟» (AIDA، أرقامك = تقارير أسبوعية، 463909459)
# من جذر الريبو: python3 production/montage/weekly_report.py keys [t ...] | render
# المصدر: popuppush.com (/areas/popuppush-marketing-core.md: «أرقامك (تقارير أسبوعية)» + «كل الفروع من حساب واحد، وكل مدير يرى فرعه»).
# بدون أي رقم أو تسمية رقمية على الأعمدة، بدون ساعة، بدون وجوه أو محلات أو ماركات حقيقية.
# الهوك ≤٤ كلمات بأول ١٫٥ ث، اللوغو صغير من ٠٫٦ ث، تغيير كل ~٢ ث، آخره «غداً: …» (D-20261213-3).
# المنطقة الآمنة x 70–950 · y 220–1600 (D-20261209-6). الصوت: مؤثرات بالكود بس (sfx_bed.py).
ROOT = os.getcwd()
_src = open(os.path.join(ROOT, 'production/montage/dec_sfx_reels.py')).read()
exec(_src.split('# ───────────────────────── ١٨ ديسمبر')[0])   # mlib + grp/fade/head/badge/check/wiped/tap_ring/logo/end_block/base
DUR = 10.0
TAP = 3.9; REP = 4.4; BR = 5.3; END = 6.9
SC = (150, 700, 720, 405)          # شاشة الكافيه
BARS = [0.45, 0.6, 0.5, 0.75, 0.65, 0.9, 0.8]

def offer(x, y, w, h, tt):
    pz = 1 + 0.02 * math.sin(tt * 3)
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#3A3229"/>'
    s += f'<g transform="translate({x+w/2},{y+h/2}) scale({pz:.4f}) translate({-(x+w/2)},{-(y+h/2)})">'
    s += t(x + w / 2, y + 110, 'عرض اليوم', 64, HN, 800) + t(x + w / 2, y + 190, 'قهوة سعودية + لقيمات', 40, TX, 600)
    s += ''.join(f'<circle cx="{x + w/2 - 60 + k*60}" cy="{y + 280}" r="24" fill="#C98A3A"/>' for k in range(3))
    return s + '</g>'

def cafe(tt):
    x, y, w, h = SC
    s = f'<rect x="{x-30}" y="{y-30}" width="{w+60}" height="{h+60}" rx="24" fill="{RED}" opacity="{0.10+0.06*math.sin(tt*4):.3f}"/>'
    s += screen(x, y, w, h, offer(x, y, w, h, tt), stand=True)
    # علامات «؟» وردية بتطلع وتختفي حول الشاشة (ما حدا عارف)
    for k, (qx, qy) in enumerate([(220, 1330), (510, 1370), (800, 1330)]):
        o = (tt * 0.7 + k / 3) % 1
        s += f'<g opacity="{0.8*math.sin(math.pi*o):.3f}">' + t(qx, qy - 60 * o, '؟', 96, RED, 800) + '</g>'
    return s

def phone(tt):
    if tt < 2.95 or tt > TAP + 0.9: return ''
    dy = 600 * (1 - ease((tt - 2.95) / 0.5)) + 1300 * ease((tt - TAP - 0.4) / 0.45)
    x, y, w, h = 330, 620, 360, 700
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="46" fill="#1A1F28" stroke="#3A4252" stroke-width="4"/>'
         f'<rect x="{x+14}" y="{y+14}" width="{w-28}" height="{h-28}" rx="34" fill="#0A0D12"/>'
         + t(x + w / 2, y + 70, 'تطبيق PopupPush', 24, T2, 600))
    rows = [('المحتوى', False), ('الشاشات', False), ('أرقامك', True)]
    for i, (lbl, tgt) in enumerate(rows):
        on = tgt and tt >= TAP
        ry = y + 130 + i * 120
        s += (f'<rect x="{x+40}" y="{ry}" width="{w-80}" height="92" rx="24" fill="{HN if on else L2}" stroke="{LN}" stroke-width="2"/>'
              + t(x + w / 2, ry + 60, lbl, 34, BG if on else TX, 800 if on else 600))
    s += tap_ring(tt, TAP, x + 40, y + 370, w - 80, 92, 24)
    # معاينة أعمدة صغيرة تحت
    for k, v in enumerate(BARS):
        bh = 120 * v * ease((tt - TAP) / 0.4)
        s += f'<rect x="{x+60+k*36}" y="{y+620-bh:.1f}" width="22" height="{bh:.1f}" rx="6" fill="{MINT}" opacity="0.8"/>'
    return f'<g transform="translate(0,{dy:.1f})">{s}</g>'

def report(tt):
    a = ease((tt - REP) / 0.35)
    if a <= 0: return ''
    x, y, w, h = 140, 620, 740, 560
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28" fill="{L1}" stroke="{LN}" stroke-width="3"/>'
         + t(x + w - 40, y + 70, 'تقرير الأسبوع', 40, TX, 800, "start") + t(x + 40, y + 70, 'PopupPush', 24, T2, 600, "end")
         + f'<line x1="{x+40}" y1="{y+110}" x2="{x+w-40}" y2="{y+110}" stroke="{LN}" stroke-width="2"/>')
    base_y = y + h - 70
    for k, v in enumerate(BARS):
        g = ease((tt - REP - 0.1 - k * 0.07) / 0.5)
        bh = 330 * v * g
        col = HN if k == 5 else MINT
        s += f'<rect x="{x+70+k*90}" y="{base_y-bh:.1f}" width="56" height="{bh:.1f}" rx="10" fill="{col}"/>'
    s += f'<line x1="{x+50}" y1="{base_y+2}" x2="{x+w-50}" y2="{base_y+2}" stroke="{LN}" stroke-width="3"/>'
    s += t(x + w / 2, base_y + 48, 'عرض اليوم', 28, T2, 600)
    gl = 0.10 * ease((tt - REP - 0.7) / 0.4)
    s = f'<rect x="{x-24}" y="{y-24}" width="{w+48}" height="{h+48}" rx="40" fill="{MINT}" opacity="{gl:.3f}"/>' + s
    s += f'<g opacity="{ease((tt-REP-0.7)/0.3):.3f}">' + check(x + w - 40, y + h - 10, 30) + '</g>'
    return f'<g opacity="{a:.3f}">{s}</g>'

def branches(tt):
    a = ease((tt - BR) / 0.35)
    if a <= 0: return ''
    s = ''
    for i, nm in enumerate(['الفرع الثالث', 'الفرع الثاني', 'الفرع الأول']):
        ai = ease((tt - BR - i * 0.2) / 0.35)
        x = 140 + i * 260; y = 1250; w = 220; h = 150
        c = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{L1}" stroke="{LN}" stroke-width="2"/>'
        for k in range(5):
            bh = 80 * BARS[(k + i * 2) % 7] * ease((tt - BR - i * 0.2 - k * 0.05) / 0.4)
            c += f'<rect x="{x+30+k*34}" y="{y+120-bh:.1f}" width="22" height="{bh:.1f}" rx="5" fill="{MINT}"/>'
        s += f'<g opacity="{ai:.3f}">' + c + t(x + w / 2, y + h + 46, nm, 26, T2, 600) + '</g>'
    return f'<g opacity="{a:.3f}">{s}</g>'

def body(tt):
    b = base(900)
    b += logo(tt, 2.8)
    ca = 1 - ease((tt - REP) / 0.3)
    if ca > 0:
        z = 1 + 0.05 * ease(tt / 2.9)
        dim = 0.97 * ease((tt - 2.95) / 0.4)
        b += f'<g opacity="{ca:.3f}">' + grp(cafe(tt), 900, 900, z) + f'<rect width="1080" height="1920" fill="{BG}" opacity="{dim:.3f}"/></g>'
    m = ease((tt - END) / 0.6)
    b += grp(report(tt) + branches(tt), 1010, 1010 - 310 * m, 1 + 0.02 * ease((tt - REP) / 2.5) - 0.5 * m)
    b += phone(tt)
    b += head(tt, 0, 2.8, [('كم مرة', TX, 100), ('ظهر عرضك؟', HN, 100)], y0=410, step=115)
    b += head(tt, 3.0, 5.1, [('أرقامك…', TX, 88), ('كل أسبوع', HN, 88)], y0=400, step=105)
    b += head(tt, 5.3, END - 0.2, [('كل الفروع', TX, 88), ('من حساب واحد', HN, 84)], y0=400, step=105)
    b += head(tt, END + 0.1, None, [('تقارير أسبوعية', TX, 76), ('عن شاشاتك', HN, 76)], y0=330, step=90)
    extra = t(CX, 1040, 'وكل مدير يرى فرعه', 38, TX, 700)
    b += end_block(tt, END, 'غداً: المراجع… ولا يعرف دوره؟', 'أرسله لشريكك', 1105, 1150, extra=extra)
    return b

if __name__ == '__main__':
    mode = sys.argv[1]
    frame = lambda tt: looped(body, tt, DUR)
    fname = 'PopupPush_weekly_report_reel'
    out = os.path.join(ROOT, 'reels/2026-12'); os.makedirs(out, exist_ok=True)
    if mode == 'keys':
        for tt in [float(a) for a in (sys.argv[2:] or ['0.0', '4.6', '8.8'])]:
            png(frame(tt), f'/tmp/wr_{tt}.png')
    else:
        silent = f'/tmp/{fname}_silent.mp4'
        render(frame, DUR, silent)
        wav = f'/tmp/{fname}.wav'
        subprocess.run(['python3', 'sfx_bed.py', wav, str(DUR), f'2.95,{REP:.2f},{END:.2f}', f'{TAP:.2f}', f'{REP+0.75:.2f}'], check=True)
        tmp = f'{out}/{fname}_tmp.mp4'
        subprocess.run(f'ffmpeg -y -loglevel error -i {silent} -i {wav} -map 0:v -map 1:a -c:v copy -c:a aac -b:a 128k -shortest -movflags +faststart {tmp}', shell=True, check=True)
        os.rename(tmp, f'{out}/{fname}.mp4')
        print('ok', f'{out}/{fname}.mp4')
