import math, random
MUD="#B8865B"; MUD2="#9C6E45"; MUDN="#5E4330"; MUDN2="#4A3426"; WIN="#FFD27A"
def najdi_house(x,w,h,base=452,col=MUDN,col2=MUDN2,lit=True,seed=0):
    random.seed(seed); top=base-h
    s=f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="{col}"/>'
    # crenellations (شرفات نجدية)
    n=max(3,int(w/18)); cw=w/n
    for i in range(n):
        cx=x+i*cw
        s+=f'<path d="M{cx+2:.1f} {top} L{cx+cw/2:.1f} {top-14} L{cx+cw-2:.1f} {top}Z" fill="{col}"/>'
    # band of triangle vents
    for i in range(int(w/22)):
        tx=x+11+i*22
        s+=f'<path d="M{tx-5} {top+22} L{tx} {top+14} L{tx+5} {top+22}Z" fill="{col2}"/>'
    s+=f'<rect x="{x}" y="{top+30}" width="{w}" height="5" fill="{col2}" opacity="0.7"/>'
    # windows
    for r in range(max(1,int((h-70)/55))):
        for c in range(max(1,int(w/45))):
            wx=x+14+c*45; wy=top+48+r*55
            if wx+16<x+w-6:
                lit_on = lit and random.random()<0.75
                s+=f'<rect x="{wx}" y="{wy}" width="16" height="22" rx="2" fill="{WIN if lit_on else col2}" opacity="{0.9 if lit_on else 1}"/>'
    return s
def najdi_door(x,base=452,col="#6B3E1F"):
    return f'<rect x="{x}" y="{base-48}" width="30" height="48" fill="{col}"/><path d="M{x} {base-48} h30" stroke="#F2A93B" stroke-width="3"/>' + ''.join(f'<circle cx="{x+8+k*7}" cy="{base-36}" r="2" fill="#F2A93B"/>' for k in range(3))
def najdi_minaret(cx,base,h,w=40,col=MUDN2):
    top=base-h
    s=f'<path d="M{cx-w/2} {base} L{cx-w/2+6} {top} H{cx+w/2-6} L{cx+w/2} {base}Z" fill="{col}"/>'
    for i in range(3):
        s+=f'<path d="M{cx-w/2+6+i*((w-12)/3)+1:.1f} {top} L{cx-w/2+6+(i+0.5)*((w-12)/3):.1f} {top-10} L{cx-w/2+6+(i+1)*((w-12)/3)-1:.1f} {top}Z" fill="{col}"/>'
    for k in range(4):
        y=top+20+k*28
        if y<base-20: s+=f'<path d="M{cx-5} {y+10} L{cx} {y} L{cx+5} {y+10}Z" fill="{WIN}" opacity="0.85"/>'
    return s
def sadu(y0,tag,c1="#B0413E",c2="#F6EEE2",c3="#F2A93B"):
    s=f'<rect x="0" y="{y0}" width="870" height="56" fill="#1A1410"/><rect x="0" y="{y0}" width="870" height="5" fill="{c3}"/><rect x="0" y="{y0+51}" width="870" height="5" fill="{c3}"/>'
    for i in range(0,870,58):
        s+=f'<path d="M{i} {y0+48} L{i+29} {y0+10} L{i+58} {y0+48}Z" fill="{c1}"/><path d="M{i+15} {y0+48} L{i+29} {y0+28} L{i+43} {y0+48}Z" fill="{c2}"/>'
        s+=f'<rect x="{i+26}" y="{y0+12}" width="6" height="6" fill="{c3}" transform="rotate(45 {i+29} {y0+15})"/>'
    return s
def dallah(x,y,sc,tag,ang=0):
    d=(f'<path d="M705 272 L718 205 L706 170 H764 L752 205 L765 272Z" fill="url(#{tag}gold)"/>'
       f'<path d="M700 300 Q650 280 630 232 Q620 205 598 182 L614 174 Q652 198 670 240 Q682 268 714 280 Z" fill="url(#{tag}gold)"/>'
       f'<path d="M650 400 Q640 300 700 268 L770 268 Q830 300 820 400 Q815 425 790 425 H680 Q655 425 650 400Z" fill="url(#{tag}gold)"/>'
       f'<path d="M662 330 H808" stroke="#B86E1A" stroke-width="6" opacity="0.7"/>'
       f'<path d="M706 172 Q735 128 764 172 Z" fill="url(#{tag}gold)"/><rect x="731" y="104" width="8" height="40" rx="4" fill="#F2A93B"/><circle cx="735" cy="102" r="10" fill="#FFE2A3"/>'
       f'<path d="M766 196 Q850 206 836 300 Q830 334 806 350" fill="none" stroke="url(#{tag}gold)" stroke-width="16" stroke-linecap="round"/>'
       f'<rect x="668" y="424" width="134" height="16" rx="8" fill="#B86E1A"/>')
    return f'<g transform="translate({x},{y}) scale({sc}) rotate({ang} 735 300) translate(-735,-300)">{d}</g>'
def finjan(cx,cy,sc=1):
    return (f'<g transform="translate({cx},{cy}) scale({sc})"><path d="M-40 0 H40 Q36 46 13 50 H-13 Q-36 46 -40 0Z" fill="#F6EEE2"/>'
            f'<ellipse cx="0" cy="0" rx="40" ry="8" fill="#C98A3A"/><path d="M-37 14 H37" stroke="#F2A93B" stroke-width="4"/></g>')
def dates_bowl(cx,cy,sc=1):
    s=f'<g transform="translate({cx},{cy}) scale({sc})"><path d="M-70 0 H70 Q60 40 0 44 Q-60 40 -70 0Z" fill="#C9A27A"/><path d="M-70 0 H70" stroke="#8A6440" stroke-width="4"/>'
    for k,(dx,dy) in enumerate([(-45,-8),(-20,-14),(5,-10),(30,-14),(52,-6),(-32,-24),(-6,-28),(20,-26)]):
        s+=f'<ellipse cx="{dx}" cy="{dy}" rx="13" ry="8" fill="#5A2A14" transform="rotate({(k*23)%40-20} {dx} {dy})"/>'
    return s+'</g>'
def bunting(ry,cols=("#F2A93B","#4FD1A5","#9C8CFF","#FF7A8A")):
    pts=' '.join(f'{x},{ry(x):.1f}' for x in range(0,871,10))
    s=f'<polyline points="{pts}" fill="none" stroke="#C98A3A" stroke-width="4"/>'
    for k,x in enumerate(range(12,860,36)):
        y=ry(x); y2=ry(x+30)
        s+=f'<path d="M{x} {y:.1f} L{x+30} {y2:.1f} L{x+15} {(y+y2)/2+30:.1f}Z" fill="{cols[k%4]}"/>'
    return s
def fairy(ry,phase=0):
    s=''
    for k,x in enumerate(range(20,860,30)):
        on=0.5+0.5*math.sin(phase*6.28+k)
        s+=f'<circle cx="{x}" cy="{ry(x)+6:.1f}" r="5" fill="#FFE2A3" opacity="{0.45+0.55*on:.2f}"/>'
    return s
def nightbg(tag,top="#141B3A",bot="#0B0F1C",nstars=50,seed=3,ymax=260):
    s=f'<defs><linearGradient id="{tag}bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs><rect width="870" height="508" fill="url(#{tag}bg)"/>'
    random.seed(seed)
    for _ in range(nstars):
        s+=f'<circle cx="{random.uniform(5,865):.0f}" cy="{random.uniform(5,ymax):.0f}" r="{random.choice([1.5,2,2.5])}" fill="#FFF" opacity="{random.uniform(0.3,0.9):.2f}"/>'
    return s

# ---- Saudi murals (override previous) ----
def lanterns_mural(tag="L", phase=0.0):
    s=defs(tag)+nightbg(tag)
    s+=crescent(170,120,70,tag)+f'<circle cx="170" cy="120" r="140" fill="url(#{tag}glow)" opacity="0.4"/>'
    # najdi alley: houses across all screens
    s+=najdi_house(0,150,250,seed=1)+najdi_house(150,130,200,seed=2)+najdi_house(280,170,270,seed=3)+najdi_house(450,120,215,seed=4)+najdi_house(570,160,260,seed=5)+najdi_house(730,140,210,seed=6)
    s+=najdi_door(200)+najdi_door(620)
    ry=lambda x: 150+55*(1-((x-435)/435)**2)
    s+=f'<g>{"".join([])}</g>'
    pts=' '.join(f'{x},{ry(x):.1f}' for x in range(0,871,10))
    s+=f'<polyline points="{pts}" fill="none" stroke="#C98A3A" stroke-width="3"/>'+fairy(ry,phase)
    for (x,L,sc,ph) in [(435,0,0.7,1.3),(727,40,0.75,2.4)]:
        y=ry(x); ang=6*math.sin(phase*2*math.pi+ph)
        s+=f'<g transform="rotate({ang:.2f} {x} {y:.1f})"><line x1="{x}" y1="{y:.1f}" x2="{x}" y2="{y+L:.1f}" stroke="#C98A3A" stroke-width="3"/>'+lantern(x,y+L+8,sc*0.8,tag)+'</g>'
    s+=sadu(452,tag)
    return s
def iftar_mural(tag="I"):
    s=defs(tag)
    s+=(f'<defs><linearGradient id="{tag}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B1E4A"/><stop offset="0.55" stop-color="#B0413E"/><stop offset="0.8" stop-color="#F2A93B"/><stop offset="1" stop-color="#FFE2A3"/></linearGradient></defs>')
    s+=f'<rect width="870" height="452" fill="url(#{tag}sky)"/>'
    s+=crescent(760,80,32,tag)
    s+=f'<circle cx="435" cy="360" r="110" fill="#FFE9B8"/><circle cx="435" cy="360" r="170" fill="url(#{tag}glow)"/>'
    # modern towers far (generic Riyadh skyline)
    for (x,w,h) in [(40,40,250),(90,30,200),(500,36,230),(545,26,280),(600,44,210),(800,34,240)]:
        s+=f'<rect x="{x}" y="{452-h}" width="{w}" height="{h}" fill="#2A1D2E" opacity="0.85"/>'
    # najdi old town front (silhouette-lit)
    s+=najdi_house(0,170,150,col="#3A2620",col2="#2A1A15",seed=7)+najdi_house(170,110,120,col="#3A2620",col2="#2A1A15",seed=8)
    s+=najdi_minaret(330,452,240,46,col="#2A1A15")
    s+=najdi_house(360,150,110,col="#3A2620",col2="#2A1A15",seed=9)+najdi_house(510,140,140,col="#3A2620",col2="#2A1A15",seed=10)+najdi_house(650,220,125,col="#3A2620",col2="#2A1A15",seed=11)
    s+=sadu(452,tag)
    return s
def suhoor_mural(tag="S"):
    s=defs(tag)+nightbg(tag,"#0B1636","#1E2A55",70,11,330)
    s+=crescent(700,120,72,tag)+f'<circle cx="700" cy="120" r="150" fill="url(#{tag}glow)" opacity="0.5"/>'
    s+=f'<path d="M0 360 C 150 300, 300 380, 450 330 S 750 300, 870 350 V452 H0Z" fill="#2B2A4A"/>'
    s+=f'<path d="M0 400 C 200 350, 350 420, 520 380 S 780 360, 870 395 V452 H0Z" fill="#6B4E33"/>'
    # camel silhouette (left)
    s+=('<g transform="translate(40,300) scale(1.1)" fill="#14121F"><path d="M20 80 Q30 40 60 45 Q75 20 95 40 Q110 30 125 45 Q140 50 150 30 Q158 18 170 22 L175 30 Q165 32 160 45 Q155 70 140 80 Z"/>'
        '<rect x="35" y="78" width="7" height="45"/><rect x="55" y="78" width="7" height="45"/><rect x="120" y="78" width="7" height="45"/><rect x="135" y="78" width="7" height="45"/></g>')
    # bayt al-sha'ar tent with sadu stripe + people warmth, dallah & finjan
    s+=f'<path d="M430 405 L500 330 L600 345 L700 325 L800 400Z" fill="#1A1410"/>'
    s+=f'<rect x="470" y="360" width="300" height="10" fill="#B0413E"/><rect x="520" y="372" width="200" height="33" fill="#F2A93B" opacity="0.85"/>'
    s+=dallah(560,392,0.22,tag)+finjan(640,398,0.45)+finjan(690,398,0.45)
    s+=sadu(452,tag)
    return s
def prayer_mural(tag="P"):
    s=defs(tag)
    s+=(f'<defs><linearGradient id="{tag}bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A1B3F"/><stop offset="0.6" stop-color="#3D4A6D"/><stop offset="1" stop-color="#C98A5A"/></linearGradient></defs>')
    s+=f'<rect width="870" height="452" fill="url(#{tag}bg)"/>'
    random.seed(4)
    for _ in range(40): s+=f'<circle cx="{random.uniform(5,865):.0f}" cy="{random.uniform(5,200):.0f}" r="2" fill="#FFF" opacity="{random.uniform(0.4,0.9):.2f}"/>'
    s+=crescent(130,95,40,tag)
    # najdi grand mosque: long mud wall with crenellations, two square minarets
    s+=najdi_house(150,570,150,col="#6B4A33",col2="#553A28",seed=12,lit=True)
    s+=najdi_minaret(205,452,300,56,col="#553A28")+najdi_minaret(665,452,300,56,col="#553A28")
    for x in range(300,580,46):
        s+=f'<path d="M{x} 452 V410 Q{x+14} 392 {x+28} 410 V452Z" fill="#F2A93B" opacity="0.8"/>'
    s+=najdi_house(0,150,120,col="#4A3426",col2="#3A281D",seed=13)+najdi_house(720,150,130,col="#4A3426",col2="#3A281D",seed=14)
    s+=sadu(452,tag,"#4FD1A5","#F6EEE2","#F2A93B")
    return s
def menu_mural(tag="N"):
    s=defs(tag)+nightbg(tag,"#1B1840","#0B0F1C",30,13,120)
    s+=bunting(lambda x: 20+50*(1-((x-435)/435)**2))
    s+=f'<circle cx="435" cy="260" r="130" fill="url(#{tag}glow)"/>'+dallah(435,270,0.62,tag)
    s+=sadu(452,tag)
    return s
def eid_mural(tag="E"):
    s=defs(tag)+nightbg(tag,"#120B2E","#2B1E4A",40,21,300)
    cols=["#F2A93B","#4FD1A5","#9C8CFF","#FF7A8A","#22D3EE"]
    for (cx,cy,r,c) in [(150,130,100,0),(435,100,120,3),(720,150,105,1),(300,250,60,2),(600,250,70,4)]:
        for k in range(20):
            a=2*math.pi*k/20; x2=cx+r*math.cos(a); y2=cy+r*math.sin(a)
            s+=f'<line x1="{cx+r*0.25*math.cos(a):.0f}" y1="{cy+r*0.25*math.sin(a):.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{cols[c]}" stroke-width="4" stroke-linecap="round" opacity="0.9"/><circle cx="{x2:.0f}" cy="{y2:.0f}" r="4" fill="#FFF6DD"/>'
    s+=najdi_house(0,200,140,seed=15)+najdi_minaret(260,452,210,44)+najdi_house(290,170,110,seed=16)+najdi_house(460,180,150,seed=17)+najdi_house(640,230,120,seed=18)
    s+=sadu(452,tag)
    return s
_old_mural = mural if 'mural' in globals() else None
def mural(tag="a"):
    # taraweeh coffee: keep dallah/finjan, add najdi rooftops behind
    base=_old_mural(tag)
    roofs=najdi_house(250,120,90,col="#2A2238",col2="#1E1A2A",seed=20)+najdi_house(370,90,70,col="#2A2238",col2="#1E1A2A",seed=21)+najdi_house(460,110,100,col="#2A2238",col2="#1E1A2A",seed=22)
    i=base.index('<g transform="translate(0,-40)')
    return base[:i]+roofs+base[i:]
