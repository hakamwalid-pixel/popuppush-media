exec(open('content.py').read())
TX="#EEF1F6"; T2="#9AA4B5"
def setup(sw,sh,gap,x0=None):
    global SW,SH,GAP,X0,B
    SW,SH,GAP=sw,sh,gap; X0=(1080-(3*SW+2*GAP))/2 if x0 is None else x0; B=7
def scr_rect(i,y): return X0+i*(SW+GAP)+B, y+B, SW-2*B, SH-2*B
def frame_wall(y, uid):
    Wt=3*SW+2*GAP
    s=(f'<rect x="{X0-14}" y="{y-14}" width="{Wt+28}" height="{SH+28}" rx="16" fill="#0A0D12" stroke="{EDGE}" stroke-width="3"/>'  # one shared frame = one unit
       f'<rect x="{X0+Wt*0.2}" y="{y+SH+14}" width="{Wt*0.6}" height="10" rx="5" fill="{EDGE}" opacity="0.7"/>')
    for i in range(3):
        x=X0+i*(SW+GAP)
        s+=f'<rect x="{x}" y="{y}" width="{SW}" height="{SH}" rx="4" fill="{BEZ}"/>'
    s+='<defs>'+''.join(f'<clipPath id="{uid}{i}"><rect x="{scr_rect(i,y)[0]}" y="{y+B}" width="{SW-2*B}" height="{SH-2*B}" rx="2"/></clipPath>' for i in range(3))+'</defs>'
    return s
def separate(y):
    s=''
    # left = menu (i=0), middle = offer, right = match
    x,yy,w,h=scr_rect(0,y); s+=f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="url(#scr)"/>'
    s+=t(x+w-26,yy+70,'المنيو',40,HN,700,"start")
    for k,a in enumerate(['قهوة اليوم','لاتيه','موكا','كرواسون','كيكة']):
        s+=t(x+w-26,yy+140+k*58,a,28,TX,400,"start")+f'<rect x="{x+26}" y="{yy+128+k*58}" width="56" height="10" rx="5" fill="{T2}" opacity="0.6"/>'
    x,yy,w,h=scr_rect(1,y); s+=f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="url(#scr2)"/>'
    s+=t(x+w/2,yy+h*0.42,'عرض',52,HN)+t(x+w/2,yy+h*0.42+66,'الصباح',52,HN)+t(x+w/2,yy+h*0.42+130,'قهوة + كرواسون',26,TX,400)
    x,yy,w,h=scr_rect(2,y); s+=f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" fill="#0F2A22"/>'
    s+=(f'<rect x="{x+30}" y="{yy+40}" width="{w-60}" height="{h-120}" rx="10" fill="none" stroke="{MINT}" stroke-width="4"/>'
        f'<line x1="{x+30}" y1="{yy+40+(h-120)/2}" x2="{x+w-30}" y2="{yy+40+(h-120)/2}" stroke="{MINT}" stroke-width="4"/>'
        f'<circle cx="{x+w/2}" cy="{yy+40+(h-120)/2}" r="38" fill="none" stroke="{MINT}" stroke-width="4"/>')
    s+=t(x+w/2,yy+h-36,'المباراة',30,TX,500)
    return s
exec(open('art.py').read())
def merged(y,uid,text=True):
    Wt=3*SW+2*GAP; sc=Wt/870
    big=f'<g transform="translate({X0},{y}) scale({sc},{SH/508})">{mural(uid)}</g>'
    s=''
    for i in range(3): s+=f'<g clip-path="url(#{uid}{i})">{big}</g>'
    if text:
        x,yy,w,h=scr_rect(1,y)
        s+=t(x+w/2,yy+62,'قهوة المساء',38,"#FFE2A3",800)
    return s
def chip(cx,y,num,txt,wd=520):
    return (f'<rect x="{cx-wd/2}" y="{y-38}" width="{wd}" height="54" rx="27" fill="#1E2531" stroke="#2A3240" stroke-width="2"/>'
            f'<circle cx="{cx+wd/2-30}" cy="{y-11}" r="19" fill="{HN}"/>'+t(cx+wd/2-30,y-3,num,22,BG,800)+t(cx-15,y-2,txt,26,TX,500))
