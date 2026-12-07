CTA='شوف رمضان على شاشاتك'
CTA2='ديمو مجاني على مكانك · الحجز لرمضان حتى ١٥ يناير'
exec(open('vw2.py').read())
exec(open('art_r.py').read())
exec(open('art_r2.py').read())
exec(open('art.py').read())
exec(open('art_sa.py').read())
def wall_art(y,uid,artsvg,label):
    Wt=3*SW+2*GAP; sc=Wt/870
    big=f'<g transform="translate({X0},{y}) scale({sc},{SH/508})">{artsvg}</g>'
    s=frame_wall(y,uid)
    for i in range(3): s+=f'<g clip-path="url(#{uid}{i})">{big}</g>'
    s+=label(y)
    return s
def post(fn,h1,h2,artsvg,label,line3,footer='جهّز شاشاتك لرمضان · للمطاعم والكافيهات في المملكة',line3b=None):
    W,Hh=1080,1350
    b=f'<rect width="{W}" height="{Hh}" fill="{BG}"/>'+DEFS
    b+=lock(330,40,0.45)
    b+=t(540,225,h1,70)+t(540,300,h2,42,HN,600)
    setup(286,508,6)
    b+=wall_art(370,'w',artsvg,label)
    b+=t(540,965,'نحوّل شاشاتك نفسها إلى جدار فيديو',38,TX,700)
    b+=t(540,1015,'بدون أجهزة إضافية',34,HN,700)
    b+=t(540,1062,'من تطبيق PopupPush أو منصة PopupPush',28,T2,500)
    b+=f'<rect x="250" y="1100" width="580" height="100" rx="50" fill="{HN}"/>'+t(540,1164,CTA,42,BG,800)+t(540,1232,CTA2,24,HN,500)
    b+=t(540,1300,'شاشاتك الحالية؟ نعم في أغلب الحالات، وبالديمو نحدّد الأنسب',22,T2,400)
    open(fn+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}">{b}</svg>')
def mid(y): return scr_rect(1,y)
def L_center_top(txt,col="#FFE2A3",size=42,dy=70):
    return lambda y: (lambda x,yy,w,h: t(x+w/2,yy+dy,txt,size,col,800))(*mid(y))
# 3 suhoor
post('ram3','عرض السحور','ليل رمضان على ٣ شاشات',suhoor_mural('S'),L_center_top('عرض السحور'),
     'جدارية وحدة: قمر، رمال، وبيت شعر')
# 4 menu switches by time
def menu_labels(y):
    s=''
    items={2:('الإفطار',['تمر وقهوة','شوربة','سمبوسة','لقيمات']),0:('السحور',['فول','تميس','شكشوكة','شاي'])}
    for i,(ttl,its) in items.items():
        x,yy,w,h=scr_rect(i,y)
        s+=f'<rect x="{x+18}" y="{yy+120}" width="{w-36}" height="290" rx="16" fill="#0D1016" opacity="0.55"/>'
        s+=t(x+w/2,yy+170,ttl,38,HN,800)
        for k,it in enumerate(its): s+=t(x+w/2,yy+225+k*48,it,28,"#EEF1F6",500)
    x,yy,w,h=scr_rect(1,y)
    s+=t(x+w/2,yy+h-110,'منيو رمضان',36,"#FFE2A3",800)+t(x+w/2,yy+h-72,'يتبدّل وحده',28,"#EEF1F6",500)
    return s
post('ram4','منيو رمضان يتبدّل وحده','الإفطار… ثم السحور، بدون ما تلمس شي',menu_mural('N'),menu_labels,
     'المنيو يتغيّر حسب الوقت على كل الشاشات')
# 5 prayer time
post('ram5','وقت الصلاة؟','شاشاتك تعرف',prayer_mural('P'),L_center_top('وقت الصلاة','#FFE2A3',40,60),
     'الشاشات تتوقف وقت الصلاة، وما حدا يحتاج يتذكّر',footer='بالك مرتاح بكل الفروع · للمطاعم والكافيهات في المملكة')
# 6 Ramadan match nights
# 7 Eid
post('ram7','عيدكم مبارك','ألعاب نارية على ٣ شاشات',eid_mural('E'),L_center_top('عيدكم مبارك','#FFE2A3',40,440),
     'رمضان والمناسبات: محتوى جاهز لكل مناسبة',footer='للمطاعم والكافيهات في المملكة')

post('ram1','زيّن مكانك لرمضان','فوانيس وزينة على كل الشاشات',lanterns_mural('L',0.15),(lambda y:(lambda x,yy,w,h: f'<rect x="{x+20}" y="{yy+h-170}" width="{w-40}" height="118" rx="20" fill="#0D1016" opacity="0.78"/>'+t(x+w/2,yy+h-120,'مبارك عليكم',38,"#FFE2A3",800)+t(x+w/2,yy+h-75,'الشهر',38,"#FFE2A3",800))(*mid(y))),'')
post('ram2','الإفطار على جدار واحد','غروب رمضان على ٣ شاشات',iftar_mural('I'),L_center_top('عرض الإفطار'),'')
post('ram8','قهوة بعد التراويح','الدلّة تصبّ على ٣ شاشات',mural('K'),L_center_top('بعد التراويح','#FFE2A3',38,62),'')
