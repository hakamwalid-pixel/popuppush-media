from PIL import Image, ImageDraw
import subprocess
keys=[('G_tv2','١ — شاشتين: الكبيرة عليها الشعار'),('H_wall3','٢ — جدار ٣ شاشات منيو ومباراة'),('M_fan','٣ — شاشة بالنص وشاشتين ورا')]
W=1500; H=980
s=Image.new('RGB',(W,H),'#0D1016')
def label(t,x,y,size=32,color='#EEF1F6',w=480):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="60"><text x="{w//2}" y="42" text-anchor="middle" direction="rtl" font-family="Readex Pro" font-size="{size}" fill="{color}">{t}</text></svg>'
    open('/tmp/l.svg','w').write(svg); subprocess.run(['rsvg-convert','/tmp/l.svg','-o','/tmp/l.png'])
    im=Image.open('/tmp/l.png'); s.paste(im,(x,y),im)
for i,(k,t) in enumerate(keys):
    x=i*500+10
    s.paste(Image.open(f'{k}_icon.png').resize((480,480)),(x,10))
    label(t,x,495)
    # circular crop previews (IG/X profile) on a light card
    ImageDraw.Draw(s).rounded_rectangle((x+60,575,x+420,705),radius=24,fill='#F3F4F6')
    for j,sz in enumerate([110,64,40]):
        im=Image.open(f'{k}_icon.png').resize((sz,sz),Image.LANCZOS)
        m=Image.new('L',(sz,sz),0); ImageDraw.Draw(m).ellipse((0,0,sz-1,sz-1),fill=255)
        s.paste(im,(x+90+[0,140,240][j],640-sz//2),m)
    lk=Image.open(f'{k}_lockup.png'); lk=lk.resize((470,int(470*lk.height/lk.width)))
    s.paste(lk,(x+5,740))
label('تحت كل خيار: شكله كصورة بروفايل دائرية + الشعار مع الاسم',150,900,28,'#9AA4B5',1200)
s.save('PopupPush_logo_options_v3.png')
