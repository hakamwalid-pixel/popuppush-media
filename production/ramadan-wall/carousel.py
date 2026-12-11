exec(open('vw2.py').read())
exec(open('art_r.py').read())
exec(open('art_r2.py').read())
exec(open('art.py').read())
exec(open('art_sa.py').read())
W,Hh=1080,1350
b=f'<rect width="{W}" height="{Hh}" fill="{BG}"/>'+DEFS
b+=f'<g opacity="0.55"><g transform="translate(105,560) scale(1)">'+''+'</g></g>'
setup(286,508,6)
Wt=3*SW+2*GAP
art=f'<g transform="translate({X0},560) scale({Wt/870},1)">{lanterns_mural("C",0.2)}</g>'
b+=frame_wall(560,'c')+''.join(f'<g clip-path="url(#c{i})">{art}</g>' for i in range(3))
b+=lock(330,50,0.45)
b+=t(540,260,'٧ أفكار لشاشاتك',90)+t(540,380,'في رمضان',90,HN)
b+=t(540,470,'على جدار فيديو من ٣ شاشات',40,TX,500)
b+=t(540,1180,'اسحب ←',40,HN,700)+t(540,1250,'واحفظ المنشور قبل رمضان',30,T2,500)
open('car0.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}">{b}</svg>')
