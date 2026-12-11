exec(open('content.py').read())
TX="#EEF1F6"; T2="#9AA4B5"
SW,SH,GAP=318,179,16; X0=(1080-(3*SW+2*GAP))/2
def frame_wall(y, contents_fn, uid):
    s=f'<rect x="{X0}" y="{y-58}" width="{3*SW+2*GAP}" height="14" rx="7" fill="{EDGE}"/>'
    for i in range(3):
        x=X0+i*(SW+GAP)
        s+=f'<rect x="{x+SW/2-12}" y="{y-50}" width="24" height="52" fill="{EDGE}"/>'
        s+=f'<rect x="{x}" y="{y}" width="{SW}" height="{SH}" rx="12" fill="{BEZ}" stroke="{EDGE}" stroke-width="5"/>'
    s+=f'<defs>'+''.join(f'<clipPath id="{uid}{i}"><rect x="{X0+i*(SW+GAP)+9}" y="{y+9}" width="{SW-18}" height="{SH-18}" rx="5"/></clipPath>' for i in range(3))+'</defs>'
    s+=contents_fn(y,uid)
    return s
def separate(y,uid):
    s=''
    xs=[X0+i*(SW+GAP) for i in range(3)]
    # screen 1 menu
    x=xs[0]; s+=f'<rect x="{x+9}" y="{y+9}" width="{SW-18}" height="{SH-18}" rx="5" fill="url(#scr)"/>'
    s+=t(x+SW-34,y+56,'المنيو',30,HN,700,"start")
    for k,(a,b) in enumerate([('قهوة اليوم','١٤'),('لاتيه','١٨'),('كرواسون','١٢')]):
        s+=t(x+SW-34,y+96+k*30,a,22,TX,400,"start")+f'<rect x="{x+34}" y="{y+86+k*30}" width="60" height="8" rx="4" fill="{T2}" opacity="0.6"/>'
    # screen 2 offer
    x=xs[1]; s+=f'<rect x="{x+9}" y="{y+9}" width="{SW-18}" height="{SH-18}" rx="5" fill="url(#scr2)"/>'
    s+=t(x+SW/2,y+78,'عرض الصباح',34,HN)+t(x+SW/2,y+122,'قهوة + كرواسون',24,TX,400)
    # screen 3 match
    x=xs[2]; s+=f'<rect x="{x+9}" y="{y+9}" width="{SW-18}" height="{SH-18}" rx="5" fill="#0F2A22"/>'
    s+=f'<rect x="{x+40}" y="{y+40}" width="{SW-80}" height="{SH-80}" rx="8" fill="none" stroke="{MINT}" stroke-width="3"/><line x1="{x+SW/2}" y1="{y+40}" x2="{x+SW/2}" y2="{y+SH-40}" stroke="{MINT}" stroke-width="3"/><circle cx="{x+SW/2}" cy="{y+SH/2}" r="22" fill="none" stroke="{MINT}" stroke-width="3"/>'
    s+=t(x+SW/2,y+SH-14,'المباراة',20,TX,500)
    return s
def merged(y,uid):
    big=(f'<rect x="{X0}" y="{y}" width="{3*SW+2*GAP}" height="{SH}" fill="url(#adg)"/>'
         f'<path d="M{X0} {y+SH*0.78} C {X0+250} {y+SH*0.35}, {X0+700} {y+SH*1.05}, {X0+3*SW+2*GAP} {y+SH*0.45} V{y+SH} H{X0} Z" fill="#0D1016" opacity="0.35"/>'
         f'<circle cx="{X0+120}" cy="{y+60}" r="70" fill="#FFFFFF" opacity="0.12"/><circle cx="{X0+880}" cy="{y+120}" r="90" fill="#FFFFFF" opacity="0.10"/>'
         # coffee cup centred on middle screen
         f'<g transform="translate(540,{y+92})"><path d="M-42 -30 H42 L34 40 Q32 52 20 52 H-20 Q-32 52 -34 40 Z" fill="{BG}"/><path d="M42 -14 q30 0 24 26 q-4 16 -26 14" fill="none" stroke="{BG}" stroke-width="9"/>'
         f'<path d="M-14 -46 q-10 -14 0 -26 M6 -46 q-10 -14 0 -26" fill="none" stroke="{BG}" stroke-width="6" stroke-linecap="round"/></g>'
         )
    s=f'<defs><linearGradient id="adg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F7C877"/><stop offset="0.5" stop-color="{HN}"/><stop offset="1" stop-color="#E8892B"/></linearGradient></defs>'
    for i in range(3): s+=f'<g clip-path="url(#{uid}{i})">{big}</g>'
    # text only inside side screens (not on gaps)
    s+=t(X0+2*(SW+GAP)+SW/2,y+SH/2+14,'عرض الليلة',38,BG,800)
    s+=t(X0+SW/2,y+SH/2+14,'على كل الشاشات',28,BG,700)
    return s
def chip(cx,y,num,txt):
    return (f'<rect x="{cx-230}" y="{y-38}" width="460" height="54" rx="27" fill="#1E2531" stroke="#2A3240" stroke-width="2"/>'
            f'<circle cx="{cx+200}" cy="{y-11}" r="19" fill="{HN}"/>'+t(cx+200,y-3,num,22,BG,800)+t(cx-15,y-2,txt,26,TX,500))
W,Hh=1080,1350
b=f'<rect width="{W}" height="{Hh}" fill="{BG}"/>'+DEFS
b+=lock(330,46,0.45)
b+=t(540,240,'جدار فيديو في مكانك',80)+t(540,330,'من ٣ شاشات',80,HN)
b+=chip(540,420,'١','كل شاشة تعرض قسمها')
b+=frame_wall(510,separate,'s')
b+=chip(540,800,'٢','وبلمسة: إعلان واحد على الكل')
b+=frame_wall(890,merged,'m')
b+=t(540,1135,'سهل ومرن: من منصة PopupPush أو من تطبيق PopupPush',32,TX,500)
b+=f'<rect x="320" y="1180" width="440" height="96" rx="48" fill="{HN}"/>'+t(540,1242,'احجز ديمو مجاني',40,BG)
b+=t(540,1318,'ضمن باقة المحتوى · للمطاعم والكافيهات في المملكة',24,T2,400)
open('vw_post.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}">{b}</svg>')
