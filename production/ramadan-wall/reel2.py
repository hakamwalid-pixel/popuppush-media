exec(open('vw2.py').read())
import subprocess, os
setup(318,566,6)
os.makedirs('frames2',exist_ok=True)
FPS=24; N=FPS*8
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
WY=660
for f in range(N):
    tt=f/FPS
    p = ease((tt-1.2)/0.7) if tt<7.3 else 1-ease((tt-7.3)/0.7)
    b=f'<rect width="1080" height="1920" fill="{BG}"/>'+DEFS
    b+=lock(375,130,0.42)
    b+=t(540,370,'٣ شاشات…',92)+t(540,480,'جدار فيديو واحد',92,HN)
    a1=1-ease((tt-1.2)/0.4) if tt<7.3 else ease((tt-7.4)/0.4)
    b+=f'<g opacity="{a1}">'+chip(540,590,'١','كل شاشة تعرض قسمها')+'</g>'
    b+=f'<g opacity="{1-a1}">'+chip(540,590,'٢','وبلمسة: جدارية وحدة على الثلاث',600)+'</g>'
    z=1+0.025*(min(tt,7.3)/7.3) if tt<7.3 else 1.025-0.025*ease((tt-7.3)/0.7)
    wall=frame_wall(WY,'s')+separate(WY)
    wx=1080-(1080*p)
    wall+=f'<defs><clipPath id="wipe"><rect x="{wx}" y="0" width="1080" height="1920"/></clipPath></defs><g clip-path="url(#wipe)">{merged(WY,"s")}</g>'
    b+=f'<g transform="translate(540,{WY+SH/2}) scale({z}) translate(-540,{-(WY+SH/2)})">'+wall+'</g>'
    a3=ease((tt-2.6)/0.5) if tt<7.3 else 1-ease((tt-7.3)/0.4)
    b+=f'<g opacity="{a3}">'+t(540,1380,'سهل ومرن',58,TX)+t(540,1450,'من منصة PopupPush أو من تطبيق PopupPush',36,T2,500)+'</g>'
    a4=ease((tt-3.6)/0.5) if tt<7.3 else 1-ease((tt-7.3)/0.4)
    b+=f'<g opacity="{a4}"><rect x="290" y="1530" width="500" height="110" rx="55" fill="{HN}"/>'+t(540,1602,'احجز ديمو مجاني',46,BG)+'</g>'
    b+=t(540,1730,'أرسله لمدير الفرع',32,T2,500)
    open('/tmp/f.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="720" height="1280">{b}</svg>')
    subprocess.run(['rsvg-convert','/tmp/f.svg','-o',f'frames2/{f:04d}.png'],check=True)
