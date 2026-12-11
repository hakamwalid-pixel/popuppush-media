exec(open('vw2.py').read())
opts=[('شوف رمضان على شاشاتك','ديمو مجاني على مكانك — نوصيتي'),('جهّز شاشاتك قبل الهلال','بيربط الطلب بموعد رمضان'),('الحق مكانك قبل رمضان','استعجال بدون عرض وهمي'),('خلّ رمضان يبدأ من شاشتك','عاطفي ولطيف')]
W,H=1080,1000
b=f'<rect width="{W}" height="{H}" fill="{BG}"/>'
b+=t(540,90,'بدل «احجز ديمو مجاني»',52)
for i,(a,c) in enumerate(opts):
    y=170+i*200
    fill=HN if i==0 else '#1E2531'; col=BG if i==0 else HN
    b+=f'<rect x="190" y="{y}" width="700" height="110" rx="55" fill="{fill}" stroke="{HN}" stroke-width="3"/>'+t(540,y+72,a,46,col,800)
    b+=t(540,y+155,c,28,T2,500)
open('cta.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{b}</svg>')
