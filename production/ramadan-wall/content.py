exec(open('gen3.py').read())
TX="#EEF1F6"; T2="#9AA4B5"
def t(x,y,s,size,col=TX,w=700,anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" direction="rtl" font-family="Readex Pro" font-weight="{w}" font-size="{size}" fill="{col}">{s}</text>'
def wa(cx,cy,sc=1):
    return (f'<g transform="translate({cx},{cy}) scale({sc})"><rect x="-60" y="-60" width="120" height="120" rx="32" fill="#25D366"/>'
            f'<path d="M0 -34 a34 34 0 1 1 -18 63 l-20 6 6 -19 a34 34 0 0 1 32 -50z" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-12 -12 q-2 14 12 26 q12 10 22 6 l2 -8 -10 -5 -5 5 q-10 -4 -14 -14 l5 -5 -5 -10 z" fill="#fff"/></g>')
def lock(x,y,s,body=None):
    body=body or G()
    return (f'<g transform="translate({x},{y}) scale({s*0.3125})">{body}</g>'
            f'<text x="{x+330*s}" y="{y+196*s}" font-family="Readex Pro" font-weight="700" font-size="{120*s}" fill="{TX}">Popup<tspan fill="{HN}">Push</tspan></text>')
# 1) Instagram 4:5 post
W,Hh=1080,1350
body=f'<rect width="{W}" height="{Hh}" fill="{BG}"/>'
body+=f'<circle cx="540" cy="640" r="420" fill="{CY}" opacity="0.05"/>'
body+=lock(250,70,0.55)
body+=t(540,300,'مكانك كله،',92)+t(540,410,'من تطبيق واحد.',92,HN)
body+=f'<g transform="translate(18,150) scale(1.02)">{H()}</g>'
body+=t(540,1000,'المباريات والمنيو والعروض والموسيقى',40,TX,500)
body+=t(540,1060,'من لوحة تحكم واحدة أو من تطبيق PopupPush',34,T2,400)
body+=f'<rect x="300" y="1130" width="480" height="110" rx="55" fill="{HN}"/>'+t(540,1200,'احجز ديمو مجاني',44,BG)
body+=t(540,1300,'للمطاعم والكافيهات واللاونجات في المملكة',28,T2,400)
open('ex_post.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}">{body}</svg>')
# 2) Reel end card 9:16
W,Hh=1080,1920
b=f'<rect width="{W}" height="{Hh}" fill="{BG}"/><circle cx="540" cy="700" r="480" fill="{HN}" opacity="0.05"/>'
b+=f'<g transform="translate(140,330) scale(0.78)">{M()}</g>'
b+=f'<text x="540" y="1200" text-anchor="middle" font-family="Readex Pro" font-weight="700" font-size="96" fill="{TX}">Popup<tspan fill="{HN}">Push</tspan></text>'
b+=t(540,1380,'شاشاتك جاهزة لتعمل أكثر.',60)
b+=t(540,1460,'احجز ديمو مجاني',52,HN)
b+=wa(540,1620,1)+t(540,1745,'واتساب',38,TX,500)
open('ex_endcard.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}">{b}</svg>')
