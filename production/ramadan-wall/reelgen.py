exec(open('vw2.py').read())
exec(open('art_r.py').read())
exec(open('art_r2.py').read())
exec(open('art.py').read())
exec(open('art_sa.py').read())
import subprocess, os, sys, shutil
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def make_reel(out, h1, h2, chip2, art_fn, label_fn, sub1, sub2, extra=None, montage=None):
    setup(318,566,6); WY=660; FPS=24; N=FPS*8
    d=f'fr_{out}'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    for f in range(N):
        tt=f/FPS
        p = ease((tt-1.2)/0.7) if tt<7.3 else 1-ease((tt-7.3)/0.7)
        b=f'<rect width="1080" height="1920" fill="{BG}"/>'+DEFS
        b+=lock(375,130,0.42)
        b+=t(540,370,h1,88)+t(540,478,h2,88,HN)
        a1=1-ease((tt-1.2)/0.4) if tt<7.3 else ease((tt-7.4)/0.4)
        b+=f'<g opacity="{a1}">'+chip(540,590,'١','كل شاشة تعرض قسمها')+'</g>'
        b+=f'<g opacity="{1-a1}">'+chip(540,590,'٢',chip2,620)+'</g>'
        wall=frame_wall(WY,'s')+separate(WY)
        Wt=3*SW+2*GAP
        if montage:
            idx=min(len(montage)-1,int(max(0,tt-1.2)/1.5)); artsvg,lab=montage[idx]
        else:
            artsvg=art_fn(tt); lab=label_fn
        art=f'<g transform="translate({X0},{WY}) scale({Wt/870},{SH/508})">{artsvg}</g>'
        m=''.join(f'<g clip-path="url(#s{i})">{art}</g>' for i in range(3))
        m+=lab(WY)
        wx=1080-(1080*p)
        wall+=f'<defs><clipPath id="wipe"><rect x="{wx}" y="0" width="1080" height="1920"/></clipPath></defs><g clip-path="url(#wipe)">{m}</g>'
        b+=wall
        a3=ease((tt-2.6)/0.5) if tt<7.3 else 1-ease((tt-7.3)/0.4)
        b+=f'<g opacity="{a3}">'+t(540,1350,'نحوّل شاشاتك نفسها إلى جدار فيديو',46,TX)+t(540,1415,'بدون أجهزة إضافية',44,HN)+t(540,1470,'من تطبيق PopupPush أو منصة PopupPush',30,T2,500)
        pass
        b+='</g>'
        a4=ease((tt-3.6)/0.5) if tt<7.3 else 1-ease((tt-7.3)/0.4)
        b+=f'<g opacity="{a4}"><rect x="230" y="1540" width="620" height="110" rx="55" fill="{HN}"/>'+t(540,1612,'شوف رمضان على شاشاتك',46,BG)+t(540,1700,'ديمو مجاني على مكانك',30,HN,500)+'</g>'
        b+=t(540,1790,'أرسله لمدير الفرع',30,T2,500)
        open(f'/tmp/{out}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="720" height="1280">{b}</svg>')
        subprocess.run(['rsvg-convert',f'/tmp/{out}.svg','-o',f'{d}/{f:04d}.png'],check=True)
    subprocess.run(f'ffmpeg -y -loglevel error -framerate 24 -i {d}/%04d.png -f lavfi -t 8 -i anullsrc=r=48000:cl=stereo -c:v libx264 -preset veryfast -b:v 640k -maxrate 700k -bufsize 1400k -pix_fmt yuv420p -c:a aac -b:a 48k -shortest -movflags +faststart {out}.mp4',shell=True,check=True)
def lab_mid(txt,dy,size=46,col="#FFE2A3"):
    def f(y):
        x,yy,w,h=scr_rect(1,y); return t(x+w/2,yy+dy,txt,size,col,800)
    return f
def menu_lab(y):
    s=''
    items={2:('الإفطار',['تمر وقهوة','شوربة','سمبوسة','لقيمات']),0:('السحور',['فول','تميس','شكشوكة','شاي'])}
    for i,(ttl,its) in items.items():
        x,yy,w,h=scr_rect(i,y)
        s+=f'<rect x="{x+18}" y="{yy+130}" width="{w-36}" height="320" rx="16" fill="#0D1016" opacity="0.55"/>'
        s+=t(x+w/2,yy+185,ttl,42,HN,800)
        for k,it in enumerate(its): s+=t(x+w/2,yy+245+k*52,it,30,"#EEF1F6",500)
    x,yy,w,h=scr_rect(1,y)
    s+=t(x+w/2,yy+h-120,'منيو رمضان',40,"#FFE2A3",800)+t(x+w/2,yy+h-78,'يتبدّل وحده',30,"#EEF1F6",500)
    return s
CTRL='من منصة PopupPush أو من تطبيق PopupPush'
which=sys.argv[1]
if which=='iftar': make_reel('PopupPush_ramadan_iftar_reel','الإفطار على','جدار فيديو واحد','وبلمسة: غروب رمضان على الثلاث',lambda tt: iftar_mural('I'),lab_mid('عرض الإفطار',75),'جهّز شاشاتك لرمضان',CTRL)
if which=='suhoor': make_reel('PopupPush_ramadan_suhoor_reel','السحور على','جدار فيديو واحد','وبلمسة: ليل رمضان على الثلاث',lambda tt: suhoor_mural('S'),lab_mid('عرض السحور',75),'جهّز شاشاتك لرمضان',CTRL)
if which=='menu': make_reel('PopupPush_ramadan_menu_reel','منيو رمضان','يتبدّل وحده','الإفطار… ثم السحور، بدون ما تلمس شي',lambda tt: menu_mural('N'),menu_lab,'المنيو يتغيّر حسب الوقت',CTRL)
if which=='prayer': make_reel('PopupPush_ramadan_prayer_wall_reel','وقت الصلاة؟','شاشاتك تعرف','الشاشات تتوقف وقت الصلاة',lambda tt: prayer_mural('P'),lab_mid('وقت الصلاة',65,44),'وما حدا يحتاج يتذكّر',CTRL)
if which=='matches': make_reel('PopupPush_ramadan_matches_reel','ليالي رمضان','والمباريات','وبلمسة: الملعب على الثلاث',lambda tt: matches_mural('M'),lab_mid('ليالي رمضان',120,42),'للكافيهات واللاونجات',CTRL,extra='PopupPush لا يوفّر قنوات ولا بثاً. المباريات تُعرض من اشتراك مكانك.')
if which=='montage': make_reel('PopupPush_ramadan_montage_reel','جدار رمضان','كل ليلة بشكل','فوانيس، إفطار، سحور، صلاة',None,None,'جهّز شاشاتك لرمضان',CTRL,
    montage=[(lanterns_mural('L',0.2),(lambda y: (lambda x,yy,w,h: f'<rect x="{x+20}" y="{yy+375}" width="{w-40}" height="120" rx="20" fill="#0D1016" opacity="0.78"/>')(*scr_rect(1,y))+lab_mid('مبارك عليكم',422,40)(y)+lab_mid('الشهر',475,40)(y))),(iftar_mural('I'),lab_mid('عرض الإفطار',75)),(suhoor_mural('S'),lab_mid('عرض السحور',75)),(prayer_mural('P'),lab_mid('وقت الصلاة',65,44))])
if which=='taraweeh':
    pass
    def coffee_r(tag):
        return mural(tag)
    make_reel('PopupPush_ramadan_taraweeh_reel','قهوة بعد','التراويح','وبلمسة: الدلّة على الثلاث',lambda tt: coffee_r('K'),lab_mid('بعد التراويح',62,40),'جهّز شاشاتك لرمضان',CTRL)

if which=='lanterns': make_reel('PopupPush_ramadan_lanterns_reel','رمضان على','جدار فيديو واحد','وبلمسة: زينة رمضان على الثلاث',lambda tt: lanterns_mural('L',tt/2.0),(lambda y: (lambda x,yy,w,h: f'<rect x="{x+20}" y="{yy+375}" width="{w-40}" height="120" rx="20" fill="#0D1016" opacity="0.78"/>')(*scr_rect(1,y))+lab_mid('مبارك عليكم',422,40)(y)+lab_mid('الشهر',475,40)(y)),'','')
