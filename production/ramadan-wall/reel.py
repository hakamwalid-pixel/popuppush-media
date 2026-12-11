exec(open('vw.py').read())
import subprocess, os, math
SW,SH,GAP=320,180,12; X0=(1080-(3*SW+2*GAP))/2
os.makedirs('frames',exist_ok=True)
FPS=24; N=FPS*8
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
WY=820
for f in range(N):
    tt=f/FPS
    # wipe progress: in 2.0-2.7, out 7.3-8.0
    p = ease((tt-1.2)/0.7) if tt<7.3 else 1-ease((tt-7.3)/0.7)
    b=f'<rect width="1080" height="1920" fill="{BG}"/>'+DEFS
    b+=f'<circle cx="540" cy="{WY+90}" r="520" fill="{HN}" opacity="{0.04+0.06*p}"/>'
    b+=lock(375,150,0.42)
    b+=t(540,400,'جدار فيديو في مكانك',88)+t(540,505,'من ٣ شاشات',88,HN)
    a1=1-ease((tt-1.2)/0.4) if tt<7.3 else ease((tt-7.4)/0.4)
    a2=1-a1
    b+=f'<g opacity="{a1}">'+chip(540,650,'١','كل شاشة تعرض قسمها')+'</g>'
    b+=f'<g opacity="{a2}">'+chip(540,650,'٢','وبلمسة: إعلان واحد على الكل')+'</g>'
    wall=frame_wall(WY,separate,'s')
    wx=1080-(1080*p)  # RTL wipe: from right to left
    wall+=f'<defs><clipPath id="wipe"><rect x="{wx}" y="0" width="1080" height="1920"/></clipPath></defs><g clip-path="url(#wipe)">{merged(WY,"s")}</g>'
    z=1+0.03*(min(tt,7.3)/7.3) if tt<7.3 else 1.03-0.03*ease((tt-7.3)/0.7)
    b+=f'<g transform="translate(540,{WY+90}) scale({z}) translate(-540,{-(WY+90)})">'+wall+'</g>'
    a3=ease((tt-2.6)/0.5) if tt<7.3 else 1-ease((tt-7.3)/0.4)
    b+=f'<g opacity="{a3}">'+t(540,1230,'سهل ومرن',58,TX)+t(540,1305,'من منصة PopupPush أو من تطبيق PopupPush',36,T2,500)+'</g>'
    a4=ease((tt-3.6)/0.5) if tt<7.3 else 1-ease((tt-7.3)/0.4)
    b+=f'<g opacity="{a4}"><rect x="290" y="1420" width="500" height="110" rx="55" fill="{HN}"/>'+t(540,1492,'احجز ديمو مجاني',46,BG)+'</g>'
    b+=t(540,1640,'أرسله لمدير الفرع',32,T2,500)
    open('/tmp/f.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="720" height="1280">{b}</svg>')
    subprocess.run(['rsvg-convert','/tmp/f.svg','-o',f'frames/{f:04d}.png'],check=True)
