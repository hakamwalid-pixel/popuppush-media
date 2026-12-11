from PIL import Image, ImageDraw, ImageFont
import subprocess
keys=[('current','الحالي — شاشة وحدة'),('A_wall','أ — جدار شاشات'),('B_stack','ب — شاشات ورا بعض'),('C_triptych','ج — شاشة رئيسية + شاشتين')]
W=1800; H=900
s=Image.new('RGB',(W,H),'#0D1016'); d=ImageDraw.Draw(s)
# arabic text via rsvg (proper shaping)
def label(t,x,y,size=30,color='#9AA4B5',w=440):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="60"><text x="{w//2}" y="42" text-anchor="middle" direction="rtl" font-family="Readex Pro" font-size="{size}" fill="{color}">{t}</text></svg>'
    open('/tmp/l.svg','w').write(svg); subprocess.run(['rsvg-convert','/tmp/l.svg','-o','/tmp/l.png'])
    im=Image.open('/tmp/l.png'); s.paste(im,(x,y),im)
for i,(k,t) in enumerate(keys):
    x=i*450+5
    s.paste(Image.open(f'{k}_icon.png').resize((440,440)),(x,20))
    label(t,x,470)
    # small sizes
    for j,sz in enumerate([96,48]):
        im=Image.open(f'{k}_icon.png').resize((sz,sz),Image.LANCZOS)
        s.paste(im,(x+120+j*130,560+(96-sz)//2))
    lk=Image.open(f'{k}_lockup.png'); lk=lk.resize((430,int(430*lk.height/lk.width)))
    s.paste(lk,(x+5,700))
label('تحت كل خيار: حجم صورة البروفايل الصغير + اللوغو مع الاسم',300,820,30,'#EEF1F6',1200)
s.save('PopupPush_logo_options.png')
