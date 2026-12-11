exec(open('vw2.py').read())
exec(open('art_r.py').read())
def wall_art(y,uid,artsvg,label,lcol):
    Wt=3*SW+2*GAP; sc=Wt/870
    big=f'<g transform="translate({X0},{y}) scale({sc},{SH/508})">{artsvg}</g>'
    s=frame_wall(y,uid)
    for i in range(3): s+=f'<g clip-path="url(#{uid}{i})">{big}</g>'
    x,yy,w,h=scr_rect(1,y)
    s+=label(x,yy,w,h)
    return s
def post(fn,h1,h2,artsvg,label,line3):
    W,Hh=1080,1350
    b=f'<rect width="{W}" height="{Hh}" fill="{BG}"/>'+DEFS
    b+=lock(330,40,0.45)
    b+=t(540,225,h1,70)+t(540,300,h2,42,HN,600)
    setup(286,508,6)
    b+=wall_art(370,'w',artsvg,label,None)
    b+=t(540,965,line3,30,T2,500)
    b+=t(540,1045,'سهل ومرن: من منصة PopupPush أو من تطبيق PopupPush',32,TX,500)
    b+=f'<rect x="320" y="1100" width="440" height="96" rx="48" fill="{HN}"/>'+t(540,1162,'احجز ديمو مجاني',40,BG)
    b+=t(540,1280,'جهّز شاشاتك لرمضان · للمطاعم والكافيهات في المملكة',24,T2,400)
    open(fn+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}">{b}</svg>')
post('ram1','زيّن مكانك لرمضان','فوانيس وزينة على كل الشاشات',lanterns_mural('L',0.15),
     lambda x,yy,w,h: t(x+w/2,yy+h-90,'رمضان كريم',44,"#FFE2A3",800),
     'جدارية وحدة على ٣ شاشات، والفوانيس تتمايل')
post('ram2','الإفطار على جدار واحد','غروب رمضان على ٣ شاشات',iftar_mural('I'),
     lambda x,yy,w,h: t(x+w/2,yy+70,'عرض الإفطار',42,"#FFE9B8",800),
     'وبعد الإفطار، كل شاشة ترجع لقسمها: المنيو، العرض، المباراة')
