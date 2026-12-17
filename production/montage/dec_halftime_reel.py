import os, sys, subprocess, math
# المونتير — ريل ٢٦ ديسمبر «بين الشوطين… وعرضك لم يظهر؟» (PAS، العروض أثناء المباراة بإطار L — كافيهات/لاونجات المباريات، 463909521)
# إعادة صنع بصوت (طلب المحتوى ١٥ ديسمبر). اتعمل ١٧ ديسمبر بأمر حكم «اتصرف» (المنشور بيطلع ٢٦ ديسمبر، بعد نهاية D-20261207-3).
# من جذر الريبو: python3 production/montage/dec_halftime_reel.py keys [t ...] | render
# المصدر: popuppush.com (/areas/popuppush-marketing-core.md): «رياضة ١»، «إطار L»، «بين الشوطين»، «عروضك تظهر والمباراة مستمرة»،
# وسطر البث «PopupPush لا يوفّر قنوات ولا بثاً. المباريات تُعرض من اشتراك مكانك.» — ولا beIN ولا دوري ولا نادي ولا لاعبين ولا نتيجة ولا وقت ولا سعر.
ROOT = os.getcwd()
_src = open(os.path.join(ROOT, 'production/montage/dec_yearend_reels.py')).read()
exec(_src.rsplit("if __name__ == '__main__':", 1)[0])
_sfx = open(os.path.join(ROOT, 'production/montage/dec_sfx_reels.py')).read()
exec('def pitch' + _sfx.split('def pitch', 1)[1].split('def blank')[0])   # pitch()
DUR = 10.0
END = 6.9

def ribbon(x, y, w, h, tt, k=1.0):
    # شريط «بين الشوطين» بيلمع تحت المباراة
    sh = (tt * 0.8) % 1.6 - 0.3
    s = f'<rect x="{x}" y="{y+h-64*k:.1f}" width="{w}" height="{64*k:.1f}" fill="{BG}" opacity="0.82"/>'
    s += f'<rect x="{x + w*sh:.1f}" y="{y+h-64*k:.1f}" width="{w*0.1:.1f}" height="{64*k:.1f}" fill="#F7C877" opacity="0.18"/>'
    s += t(x + w / 2, y + h - 20 * k, 'بين الشوطين', 36 * k, TX, 700)
    return s

def match_full(x, y, w, h, tt):
    return pitch(x, y, w, h, tt, 0.0, 'رياضة ١') + ribbon(x, y, w, h, tt)

def match_lframe(x, y, w, h, tt):
    # إطار L: المباراة أصغر فوق اليمين، والعرض على اليسار وتحت (عسلي)
    mw, mh = w * 0.72, h * 0.72
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#3A3229"/>'
    sh = (tt * 0.6) % 1.6 - 0.3
    s += f'<rect x="{x + w*sh:.1f}" y="{y}" width="{w*0.1:.1f}" height="{h}" fill="#F7C877" opacity="0.10"/>'
    s += pitch(x + w - mw, y, mw, mh, tt, 0.0, 'رياضة ١')
    lw = w - mw
    s += t(x + lw / 2, y + 120, 'عرض', 44, HN, 800) + t(x + lw / 2, y + 175, 'المباراة', 44, HN, 800)
    s += f'<rect x="{x}" y="{y+mh}" width="{w}" height="4" fill="{HN}"/><rect x="{x+lw}" y="{y}" width="4" height="{mh}" fill="{HN}"/>'
    s += t(x + w / 2, y + mh + 72, 'قهوة سعودية + لقيمات', 46, TX, 800)
    return s

def halftime_body(tt):
    x, y, w, h = SC
    b = base(900) + logo(tt, 2.8)
    z = 1 + 0.05 * ease(min(tt, 2.9) / 2.9)
    sc = ''
    if tt < 3.0:
        sc += glow(x, y, w, h, RED, 0.10 + 0.06 * math.sin(tt * 4))
    elif tt >= 4.6:
        sc += glow(x, y, w, h, MINT, 0.10 * ease((tt - 5.2) / 0.4))
    p = ease((tt - 4.6) / 0.6)
    inner = wiped('ht', x, y, w, h, match_full(x, y, w, h, tt), match_lframe(x, y, w, h, tt), p)
    vis = 1 - ease((tt - 2.95) / 0.3) + ease((tt - 4.45) / 0.3)   # الشاشة بتغيب وقت الجوال
    sc += f'<g opacity="{min(1, vis):.3f}">' + screen(x, y, w, h, inner, stand=True)
    sc += f'<g opacity="{ease((tt-5.2)/0.3):.3f}">' + check(x + w - 10, y + h + 4, 30) + '</g></g>'
    sc += f'<g opacity="{(1-ease((tt-2.9)/0.3))*ease((tt-0.2)/0.4):.3f}">' + qmarks(tt, 1250) + '</g>'
    m = ease((tt - END) / 0.6)
    b += grp(sc, 840, 840 - 150 * m, z - 0.38 * m)
    b += phone(tt, 2.95, 4.0, 'العروض أثناء المباراة', ['المباراة فقط', 'إطار L', 'شريط سفلي'], 1, t_out=4.45)
    b += head(tt, 0, 2.8, [('بين الشوطين…', TX, 100), ('وعرضك لم يظهر؟', HN, 92)], y0=440, step=115)
    b += head(tt, 3.0, 4.4, [('لمسة واحدة', TX, 92), ('من التطبيق', HN, 92)], y0=400, step=108)
    b += head(tt, 4.6, END - 0.2, [('إطار L', TX, 92), ('حول المباراة', HN, 92)], y0=400, step=108)
    b += head(tt, END + 0.1, None, [('عرضك يظهر…', TX, 80), ('والمباراة مستمرة', HN, 80)], y0=330, step=94)
    legal = (t(CX, 985, 'PopupPush لا يوفّر قنوات ولا بثاً.', 28, T2, 500)
             + t(CX, 1030, 'المباريات تُعرض من اشتراك مكانك.', 28, T2, 500))
    b += end_block(tt, END, 'غداً: أذّن… ومن يوقف الشاشات؟', 'أرسله لشريكك', 1105, 1150, extra=legal)
    return b

FNAME = 'PopupPush_halftime_offer_reel'
SFX = dict(wh=[2.95, 4.6, END], tk=[4.0], dg=[5.2])

if __name__ == '__main__':
    mode = sys.argv[1]
    frame = lambda tt: looped(halftime_body, tt, DUR)
    out = os.path.join(ROOT, 'reels/2026-12'); os.makedirs(out, exist_ok=True)
    if mode == 'keys':
        for tt in [float(a) for a in (sys.argv[2:] or ['0.0', '4.6', '8.8'])]:
            png(frame(tt), f'/tmp/halftime_{tt}.png')
    else:
        silent = f'/tmp/{FNAME}_silent.mp4'
        render(frame, DUR, silent)
        wav = f'/tmp/{FNAME}.wav'
        j = lambda v: ','.join(f'{a:.2f}' for a in v)
        subprocess.run(['python3', 'sfx_bed.py', wav, str(DUR), j(SFX['wh']), j(SFX['tk']), j(SFX['dg'])], check=True)
        tmp = f'{out}/{FNAME}_tmp.mp4'
        subprocess.run(f'ffmpeg -y -loglevel error -i {silent} -i {wav} -map 0:v -map 1:a -c:v copy -c:a aac -b:a 128k -shortest -movflags +faststart {tmp}', shell=True, check=True)
        os.rename(tmp, f'{out}/{FNAME}.mp4')
        print('ok', f'{out}/{FNAME}.mp4')
