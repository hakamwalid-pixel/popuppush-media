import os, sys, subprocess, shutil
# المونتير — ريل «قبل وبعد» رمضان (٨ ديسمبر ٢٠٢٦). شغّله من جذر الريبو: python3 production/montage/ramadan_before_after.py keys|render (الخطوط من production/kafu-s1/fonts لازم تكون منزّلة)
ROOT=os.getcwd(); os.chdir('production/ramadan-wall')
for f in ['vw2.py', 'art_r.py', 'art_r2.py', 'art.py', 'art_sa.py']:
    exec(open(f).read())

def ease(x):
    x = max(0, min(1, x)); return x * x * (3 - 2 * x)

setup(318, 566, 6)
WY = 700
DIM = "#6B7385"
RED = "#FF7A8A"

def before_wall(y):
    s = ''
    x, yy, w, h = scr_rect(0, y)
    s += f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="#1B2029"/>'
    s += t(x + w - 26, yy + 70, 'منيو الغداء', 36, DIM, 700, "start")
    for k, a in enumerate(['برجر', 'باستا', 'سلطة', 'عصير']):
        s += t(x + w - 26, yy + 140 + k * 58, a, 28, DIM, 400, "start")
    x, yy, w, h = scr_rect(1, y)
    s += f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="#20252E"/>'
    s += t(x + w / 2, yy + h * 0.40, 'عرض', 50, DIM) + t(x + w / 2, yy + h * 0.40 + 64, 'الغداء', 50, DIM)
    s += t(x + w / 2, yy + h * 0.40 + 124, 'من ١٢ إلى ٤', 26, DIM, 400)
    x, yy, w, h = scr_rect(2, y)
    s += f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="#1B2029"/>'
    s += t(x + w / 2, yy + h * 0.42, 'فطور', 46, DIM) + t(x + w / 2, yy + h * 0.42 + 60, 'اليوم', 46, DIM)
    return s

def iftar_label(y):
    x, yy, w, h = scr_rect(1, y)
    return (f'<rect x="{x+20}" y="{yy+30}" width="{w-40}" height="96" rx="20" fill="#0D1016" opacity="0.7"/>'
            + t(x + w / 2, yy + 92, 'عرض الإفطار', 40, "#FFE2A3", 800))

DUR = 8.5
def frame(tt):
    b = f'<rect width="1080" height="1920" fill="{BG}"/>' + DEFS
    b += lock(375, 120, 0.42)
    # hook (0–2.4s), then headline after switch
    hA = 1 - ease((tt - 2.2) / 0.4)
    b += f'<g opacity="{hA:.3f}">' + t(540, 360, 'أول يوم في رمضان…', 68, TX) + t(540, 470, 'وشاشتك ما زالت على الغداء؟', 66, RED) + '</g>'
    b += f'<g opacity="{1-hA:.3f}">' + t(540, 360, 'بلمسة واحدة', 70, TX) + t(540, 470, 'أصبح الإفطار', 80, HN) + '</g>'
    # time tag above wall
    b += (f'<rect x="390" y="560" width="300" height="64" rx="32" fill="#1E2531" stroke="#2A3240" stroke-width="2"/>'
          + t(540, 604, 'وقت الإفطار' if tt > 2.4 else 'قبل المغرب', 34, HN if tt > 2.4 else RED, 700))
    # wall
    wall = frame_wall(WY, 's')
    wall += f'<g opacity="{0.55 + 0.45 * ease((tt-0.2)/0.4):.3f}">' + before_wall(WY) + '</g>'
    Wt = 3 * SW + 2 * GAP
    art = f'<g transform="translate({X0},{WY}) scale({Wt/870},{SH/508})">{iftar_mural("I")}</g>'
    m = ''.join(f'<g clip-path="url(#s{i})">{art}</g>' for i in range(3)) + iftar_label(WY)
    p = ease((tt - 1.9) / 0.7)
    wx = 1080 - 1080 * p
    wall += f'<defs><clipPath id="wipe"><rect x="{wx}" y="0" width="1080" height="1920"/></clipPath></defs><g clip-path="url(#wipe)">{m}</g>'
    b += wall
    # tap cue
    tap = ease((tt - 1.2) / 0.3) * (1 - ease((tt - 2.4) / 0.3))
    b += f'<g opacity="{tap:.3f}"><circle cx="540" cy="{WY+SH/2}" r="{50+30*ease((tt-1.4)/0.6):.1f}" fill="none" stroke="{HN}" stroke-width="6"/><circle cx="540" cy="{WY+SH/2}" r="22" fill="{HN}"/></g>'
    # copy
    a3 = ease((tt - 3.0) / 0.5)
    b += (f'<g opacity="{a3:.3f}">' + t(540, 1390, 'المنيو يتبدّل وحده حسب الوقت', 46, TX)
          + t(540, 1455, 'وشاشاتك نفسها تصير جدار فيديو، بدون أجهزة إضافية', 30, T2, 500)
          + t(540, 1500, 'من تطبيق PopupPush أو منصة PopupPush', 30, T2, 500) + '</g>')
    a4 = ease((tt - 4.2) / 0.5)
    b += (f'<g opacity="{a4:.3f}"><rect x="230" y="1560" width="620" height="110" rx="55" fill="{HN}"/>'
          + t(540, 1632, 'شوف رمضان على شاشاتك', 46, BG) + '</g>')
    a5 = ease((tt - 5.0) / 0.5)
    b += (f'<g opacity="{a5:.3f}">' + wa(330, 1772, 0.55) + t(600, 1778, 'ديمو مجاني على مكانك', 32, TX, 700)
          + t(600, 1830, 'أرسله لمدير الفرع', 26, T2, 500) + '</g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920">{b}</svg>'

def png(tt, path):
    open('/tmp/f.svg', 'w').write(frame(tt))
    subprocess.run(['rsvg-convert', '/tmp/f.svg', '-o', path], check=True)

if __name__ == '__main__':
    mode = sys.argv[1]
    out = os.path.join(ROOT, 'reels/ramadan-wall'); os.makedirs(out, exist_ok=True)
    if mode == 'keys':
        for tt in [0.8, 2.6, 6.0]:
            png(tt, f'{out}/key_{tt}.png')
    else:
        FPS = 30; N = int(FPS * DUR)
        d = '/tmp/montage_frames'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        for f in range(N):
            png(f / FPS, f'{d}/{f:04d}.png')
        tmp = f'{out}/render_tmp.mp4'
        subprocess.run(f'ffmpeg -y -loglevel error -framerate {FPS} -i {d}/%04d.png -f lavfi -t {DUR} -i anullsrc=r=48000:cl=stereo '
                       f'-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 64k -shortest -movflags +faststart {tmp}',
                       shell=True, check=True)
        os.rename(tmp, f'{out}/PopupPush_ramadan_before_after_reel.mp4')
