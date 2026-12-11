exec(open('vw2.py').read())
exec(open('art_r.py').read()); exec(open('art_r2.py').read()); exec(open('art.py').read()); exec(open('art_sa.py').read())
import subprocess
def card(fn, h1, h2, art, label=None):
    W,H=1600,900
    b=f'<rect width="{W}" height="{H}" fill="{BG}"/>'+DEFS
    # wall on left: 3 screens portrait

    setup(230,409,5,70)
    y=220
    Wt=3*SW+2*GAP
    b+=frame_wall(y,'x')
    a=f'<g transform="translate({X0},{y}) scale({Wt/870},{SH/508})">{art}</g>'
    b+=''.join(f'<g clip-path="url(#x{i})">{a}</g>' for i in range(3))
    if label:
        x,yy,w,h=scr_rect(1,y); b+=t(x+w/2,yy+50,label,30,"#FFE2A3",800)
    # right text column
    cx=1205
    b+=f'<g transform="translate({cx-170},70) scale(0.36)">'+'</g>'
    b+=f'<text x="{cx}" y="140" text-anchor="middle" font-family="Readex Pro" font-weight="700" font-size="46" fill="#EEF1F6">Popup<tspan fill="{HN}">Push</tspan></text>'
    b+=t(cx,300,h1,58)+t(cx,380,h2,58,HN)
    b+=t(cx,500,'نحوّل شاشاتك نفسها إلى جدار فيديو',32,TX,600)
    b+=t(cx,550,'بدون أجهزة إضافية',34,HN,700)
    b+=t(cx,600,'من تطبيق PopupPush أو منصة PopupPush',24,T2,500)
    b+=f'<rect x="{cx-230}" y="660" width="460" height="86" rx="43" fill="{HN}"/>'+t(cx,716,'شوف رمضان على شاشاتك',34,BG,800)
    b+=t(cx,790,'ديمو مجاني على مكانك',24,HN,500)
    open('/tmp/x.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{b}</svg>')
    subprocess.run(['rsvg-convert','/tmp/x.svg','-o',fn],check=True)
cards=[('r03_menu.png','منيو رمضان','يتبدّل وحده',menu_mural('N'),None),
 ('r04_iftar.png','عرض الإفطار','على جدار واحد',iftar_mural('I'),'عرض الإفطار'),
 ('r05_taraweeh.png','قهوة بعد','التراويح',mural('K'),'بعد التراويح'),
 ('r06_wall.png','٣ شاشات…','جدار رمضان واحد',lanterns_mural('L',0.2),None),
 ('r07_prayer.png','وقت الصلاة؟','شاشاتك تعرف',prayer_mural('P'),'وقت الصلاة'),
 ('r08_suhoor.png','عرض السحور','على جدار واحد',suhoor_mural('S'),'عرض السحور'),
 ('r09_hilal.png','جهّز شاشاتك','قبل الهلال',lanterns_mural('L',0.6),None)]
for c in cards: card(*c)
