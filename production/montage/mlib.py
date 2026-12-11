# المونتير — أدوات مشتركة لريلز الطابور (٩ ديسمبر ٢٠٢٦). بيتحمّل من سكربتات production/montage/ بـexec بعد chdir لـproduction/ramadan-wall
for _f in ['vw2.py']:
    exec(open(_f).read())   # t(), wa(), lock(), tv(), BG, HN, TX, T2, DEFS ...
import subprocess, shutil, os
RED = "#FF7A8A"; MINT = "#4FD1A5"; DIM = "#6B7385"; L1 = "#151A23"; L2 = "#1E2531"; LN = "#2A3240"

def ease(x):
    x = max(0, min(1, x)); return x * x * (3 - 2 * x)

def screen(x, y, w, h, content, fill="#151A23", stand=True):
    s = ''
    if stand:
        s += (f'<rect x="{x+w/2-10}" y="{y+h}" width="20" height="40" fill="#3A4252"/>'
              f'<rect x="{x+w/2-70}" y="{y+h+36}" width="140" height="12" rx="6" fill="#3A4252"/>')
    s += f'<rect x="{x-10}" y="{y-10}" width="{w+20}" height="{h+20}" rx="14" fill="#1A1F28" stroke="#3A4252" stroke-width="3"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}"/>' + content
    return s

def cta_block(tt, t0, send_line, y=1560):
    """الدعوة: حبة عسلية «احجز ديمو مجاني» + كرت واتساب الأخضر + «ديمو مجاني على مكانك» + أرسله لـ..."""
    a = ease((tt - t0) / 0.45); b = ease((tt - t0 - 0.5) / 0.45)
    s = (f'<g opacity="{a:.3f}"><rect x="260" y="{y}" width="560" height="110" rx="55" fill="{HN}"/>'
         + t(540, y + 72, 'احجز ديمو مجاني', 48, BG, 800) + '</g>')
    s += (f'<g opacity="{b:.3f}">' + wa(330, y + 212, 0.55) + t(330, y + 278, 'واتساب', 22, TX, 500)
          + t(610, y + 206, 'ديمو مجاني على مكانك', 34, TX, 700)
          + t(610, y + 258, send_line, 28, HN, 600) + '</g>')
    return s

def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920">{body}</svg>'

def looped(body_fn, tt, dur, xf=0.5):
    """آخر xf ثانية: المحتوى بيختفي على الخلفية وبعدين أول فريم بيرجع — loop بدون قطع ولا نص فوق نص"""
    b = body_fn(tt)
    if tt > dur - xf:
        h = xf / 2; a = ease((tt - (dur - xf)) / h)
        b += f'<rect width="1080" height="1920" fill="{BG}" opacity="{a:.3f}"/>'
        if tt > dur - h:
            b += f'<g opacity="{ease((tt - (dur - h)) / h):.3f}">{body_fn(0)}</g>'
    return svg(b)

def png(svgtext, path, tmp='/tmp/mont_f.svg'):
    open(tmp, 'w').write(svgtext)
    subprocess.run(['rsvg-convert', tmp, '-o', path], check=True)

def render(frame_fn, dur, out_path, fps=30):
    d = '/tmp/montage_frames'; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    for f in range(int(fps * dur)):
        png(frame_fn(f / fps), f'{d}/{f:04d}.png')
    tmp = out_path[:-4] + '_tmp.mp4'
    subprocess.run(f'ffmpeg -y -loglevel error -framerate {fps} -i {d}/%04d.png -f lavfi -t {dur} -i anullsrc=r=48000:cl=stereo '
                   f'-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 64k -shortest -movflags +faststart {tmp}',
                   shell=True, check=True)
    os.rename(tmp, out_path)
