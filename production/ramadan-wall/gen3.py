exec(open('gen.py').read().split("items={")[0])
BEZ="#1A1F28"; EDGE="#3A4252"; WH="#FFFFFF"
DEFS=(f'<defs><linearGradient id="scr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#14324A"/><stop offset="1" stop-color="#0E1B2E"/></linearGradient>'
      f'<linearGradient id="scr2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3A3229"/><stop offset="1" stop-color="#241F1A"/></linearGradient></defs>')
def tv(x,y,w,h,content,fill="url(#scr)",stand=True,glare=True):
    b=max(10,w*0.03)
    s=''
    if stand:
        cx=x+w/2
        s+=(f'<rect x="{cx-w*0.04}" y="{y+h-4}" width="{w*0.08}" height="{h*0.16}" fill="{EDGE}"/>'
            f'<rect x="{cx-w*0.22}" y="{y+h+h*0.14}" width="{w*0.44}" height="{h*0.06}" rx="{h*0.03}" fill="{EDGE}"/>')
    s+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{b*1.2}" fill="{BEZ}" stroke="{EDGE}" stroke-width="{b*0.5}"/>'
    s+=f'<rect x="{x+b}" y="{y+b}" width="{w-2*b}" height="{h-2*b}" rx="{b*0.5}" fill="{fill}"/>'
    s+=content
    if glare:
        s+=(f'<clipPath id="c{int(x)}{int(y)}"><rect x="{x+b}" y="{y+b}" width="{w-2*b}" height="{h-2*b}"/></clipPath>'
            f'<polygon clip-path="url(#c{int(x)}{int(y)})" points="{x+w*0.55},{y} {x+w*0.75},{y} {x+w*0.45},{y+h} {x+w*0.25},{y+h}" fill="#FFFFFF" opacity="0.06"/>')
    return s
def menu(x,y,s=1):
    return (f'<rect x="{x}" y="{y}" width="{120*s}" height="{18*s}" rx="{9*s}" fill="{HN}"/>'
            f'<rect x="{x}" y="{y+34*s}" width="{90*s}" height="{14*s}" rx="{7*s}" fill="#EEF1F6"/>'
            f'<rect x="{x}" y="{y+62*s}" width="{105*s}" height="{14*s}" rx="{7*s}" fill="#EEF1F6"/>'
            f'<rect x="{x}" y="{y+90*s}" width="{75*s}" height="{14*s}" rx="{7*s}" fill="#EEF1F6"/>')
# G: big TV on stand with P + second TV behind
def G():
    back=tv(452,206,470,264,menu(612,261,1.2),fill="url(#scr2)",stand=False)
    front=tv(102,366,620,349,P(412,541,0.78,CY)+f'<circle cx="548" cy="456" r="38" fill="{HN}"/>')
    return DEFS+back+front
# H: three TVs, video-wall style row over a counter (menu wall) + P centre
def H():
    w,h=316,178; y=450; g=12
    xs=[512-1.5*w-g, 512-w/2, 512+w/2+g]
    L=tv(xs[0],y,w,h,menu(xs[0]+40,y+35,0.95),stand=False)
    C=tv(xs[1],y,w,h,P(512,y+h/2+2,0.42,CY)+f'<circle cx="{512+62}" cy="{y+46}" r="20" fill="{HN}"/>',stand=False)
    R=tv(xs[2],y,w,h,f'<path d="M{xs[2]+125} {y+50} V{y+120} L{xs[2]+185} {y+85} Z" fill="{MINT}" stroke="{MINT}" stroke-width="12" stroke-linejoin="round"/>',stand=False)
    mounts=f'<rect x="{xs[0]}" y="{y-70}" width="{xs[2]+w-xs[0]}" height="16" rx="8" fill="{EDGE}"/>'+''.join(f'<rect x="{x+w/2-14}" y="{y-60}" width="28" height="62" fill="{EDGE}"/>' for x in xs)
    return DEFS+mounts+L+C+R
# K: one big classic TV with P on screen + small "x3" screens icon? -> single TV, clear
def K():
    return DEFS+tv(162,300,700,394,P(500,497,0.9,CY)+f'<circle cx="660" cy="380" r="44" fill="{HN}"/>')
def M():
    l=tv(70,300,400,225,menu(150,350,1.0),fill="url(#scr2)",stand=False)
    r=tv(554,300,400,225,f'<path d="M{554+180} {360} V{460} L{554+262} {410} Z" fill="{MINT}" stroke="{MINT}" stroke-width="14" stroke-linejoin="round"/>',stand=False)
    c=tv(222,360,580,326,P(492,523,0.74,CY)+f'<circle cx="618" cy="442" r="36" fill="{HN}"/>')
    return DEFS+l+r+c
items={'G_tv2':G(),'H_wall3':H(),'M_fan':M()}
for k,v in items.items():
    open(f'{k}_icon.svg','w').write(svg(v)); open(f'{k}_lockup.svg','w').write(lockup(v,k))
