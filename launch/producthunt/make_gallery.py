from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
W,H=1270,760; BG=(13,16,22); WHITE=(240,243,247); ORANGE=(241,168,58); GREY=(150,160,175)
F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'; FR='/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf'
logo=Image.open('brand/newid/popuppush-profile-1024.png').convert('RGBA').resize((56,56))
def wrap(d,text,font,maxw):
    out=[];line=''
    for w in text.split():
        t=(line+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: line=t
        else: out.append(line); line=w
    out.append(line); return out
def make(out,h1,h2,sub,img):
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    c.paste(logo,(70,60),logo); d.text((140,68),'Popup',font=ImageFont.truetype(F,30),fill=WHITE)
    d.text((140+d.textlength('Popup',font=ImageFont.truetype(F,30)),68),'Push',font=ImageFont.truetype(F,30),fill=ORANGE)
    f1=ImageFont.truetype(F,54); y=220
    for l in wrap(d,h1,f1,560): d.text((70,y),l,font=f1,fill=WHITE); y+=70
    for l in wrap(d,h2,f1,560): d.text((70,y),l,font=f1,fill=ORANGE); y+=70
    y+=20; fs=ImageFont.truetype(FR,24)
    for l in wrap(d,sub,fs,540): d.text((70,y),l,font=fs,fill=GREY); y+=36
    p=Image.open(img).convert('RGB'); th=640; p=p.resize((int(p.width*th/p.height),th))
    x=W-70-p.width; yy=(H-th)//2
    sh=Image.new('RGBA',(p.width+40,th+40),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((20,20,p.width+20,th+20),24,fill=(0,0,0,170))
    sh=sh.filter(ImageFilter.GaussianBlur(14)); c.paste(sh,(x-20,yy-12),sh)
    m=Image.new('L',p.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,p.width,p.height),22,fill=255); c.paste(p,(x,yy),m)
    c.save(out)
make('launch/producthunt/ph-2-schedule.png','Menus that change','by themselves.','Breakfast, lunch and dinner switch on schedule across every screen. Run it from one dashboard or the PopupPush app.','reels/2026-12/autoschedule_cover.jpg')
make('launch/producthunt/ph-3-videowall.png','Up to 6 screens,','one video wall.','Turn the screens you already have into one wall. No extra hardware. Each screen returns to its own content in one tap.','posts/videowall/PopupPush_videowall_post_4x5.png')
make('launch/producthunt/ph-4-saudi.png','Built for Saudi','cafés & restaurants.','Arabic-first, seasonal menus like Ramadan, and screens that pause at prayer time. SAR 50 per screen per month (excl. VAT).','posts/ramadan-wall/menu.png')
