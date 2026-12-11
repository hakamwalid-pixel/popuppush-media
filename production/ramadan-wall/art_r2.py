import math, random
def stars(n,seed,ymax=300):
    random.seed(seed); s=''
    for _ in range(n):
        s+=f'<circle cx="{random.uniform(5,865):.0f}" cy="{random.uniform(5,ymax):.0f}" r="{random.choice([1.5,2,2.5])}" fill="#FFF" opacity="{random.uniform(0.3,0.9):.2f}"/>'
    return s
def crescent(cx,cy,r,tag,col="#FFE2A3"):
    return f'<mask id="{tag}cm{cx}"><rect width="870" height="508" fill="#fff"/><circle cx="{cx+r*0.38}" cy="{cy-r*0.25}" r="{r*0.9}" fill="#000"/></mask><circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" mask="url(#{tag}cm{cx})"/>'
def grad(tag,name,stops,v=True):
    st=''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)
    return f'<defs><linearGradient id="{tag}{name}" x1="0" y1="0" x2="{0 if v else 1}" y2="{1 if v else 0}">{st}</linearGradient></defs>'
def suhoor_mural(tag="S"):
    s=defs(tag)+grad(tag,'bg',[(0,'#0B1636'),(1,'#1E2A55')])
    s+=f'<rect width="870" height="508" fill="url(#{tag}bg)"/>'+stars(70,11,330)
    s+=crescent(700,130,80,tag)+f'<circle cx="700" cy="130" r="150" fill="url(#{tag}glow)" opacity="0.5"/>'
    # dunes continuous
    s+=f'<path d="M0 360 C 150 300, 300 380, 450 330 S 750 300, 870 350 V452 H0Z" fill="#2B2A4A"/>'
    s+=f'<path d="M0 400 C 200 350, 350 420, 520 380 S 780 360, 870 395 V452 H0Z" fill="#3A3229"/>'
    # palms on left
    for (x,h) in [(70,150),(140,115)]:
        s+=f'<path d="M{x} 400 Q{x+8} {400-h/2} {x+4} {400-h}" stroke="#14121F" stroke-width="9" fill="none"/>'
        for a in [-60,-25,10,45,80,125]:
            r=math.radians(a); ex=x+4+60*math.cos(r); ey=400-h+60*math.sin(r)*0.5-10
            s+=f'<path d="M{x+4} {400-h} Q{(x+4+ex)/2} {400-h-30} {ex:.0f} {ey:.0f}" stroke="#14121F" stroke-width="7" fill="none" stroke-linecap="round"/>'
    # tent (bayt al-sha'ar) spanning middle-right
    s+=f'<path d="M470 395 L540 330 L620 345 L700 325 L770 392Z" fill="#14121F"/><rect x="560" y="352" width="70" height="40" fill="#F2A93B" opacity="0.85"/>'
    s+=lantern(700,265,0.42,tag)+f"<circle cx=\"435\" cy=\"300\" r=\"140\" fill=\"url(#{tag}glow)\" opacity=\"0.35\"/>"
    s+=band(452,tag,"#F2A93B","#9C8CFF")
    return s
def prayer_mural(tag="P"):
    s=defs(tag)+grad(tag,'bg',[(0,'#1A1B3F'),(0.6,'#2E4C6D'),(1,'#4FD1A5')])
    s+=f'<rect width="870" height="452" fill="url(#{tag}bg)"/>'+stars(40,4,200)
    s+=crescent(130,95,42,tag)
    D="#0E1420"
    # grand mosque: dome centered, minarets both sides
    s+=(f'<rect x="250" y="330" width="370" height="122" fill="{D}"/>'
        f'<path d="M320 330 Q320 205 435 190 Q550 205 550 330Z" fill="{D}"/><rect x="431" y="150" width="8" height="42" fill="{D}"/>'
        f'<path d="M435 132 a10 10 0 1 0 8 14 a8 8 0 1 1 -8 -14z" fill="{D}"/>'
        f'<path d="M250 330 Q250 290 285 280 Q320 290 320 330Z" fill="{D}"/><path d="M550 330 Q550 290 585 280 Q620 290 620 330Z" fill="{D}"/>')
    for x in [140,730]:
        s+=(f'<rect x="{x-14}" y="190" width="28" height="262" fill="{D}"/><rect x="{x-22}" y="230" width="44" height="12" fill="{D}"/><rect x="{x-20}" y="320" width="40" height="10" fill="{D}"/>'
            f'<path d="M{x-14} 190 L{x} 150 L{x+14} 190Z" fill="{D}"/><rect x="{x-2}" y="134" width="4" height="18" fill="{D}"/>')
    for x in range(285,600,40):
        s+=f'<path d="M{x} 452 V405 Q{x+12} 385 {x+24} 405 V452Z" fill="#F2A93B" opacity="0.75"/>'
    s+=band(452,tag,"#4FD1A5","#F2A93B")
    return s
def matches_mural(tag="M"):
    s=defs(tag)+grad(tag,'bg',[(0,'#0B1636'),(1,'#0B2A22')])
    s+=f'<rect width="870" height="508" fill="url(#{tag}bg)"/>'+stars(30,8,120)
    # pitch in perspective across all screens
    s+=(f'<path d="M140 190 H730 L860 452 H10Z" fill="#14532D"/>'
        +''.join(f'<path d="M{140+i*59} 190 H{140+(i+1)*59} L{10+(i+1)*85} 452 H{10+i*85}Z" fill="#166534" opacity="{0.6 if i%2 else 0}"/>' for i in range(10))
        +f'<path d="M140 190 H730 L860 452 H10Z" fill="none" stroke="#E8F5E9" stroke-width="4"/>'
        f'<path d="M75 321 H795" stroke="#E8F5E9" stroke-width="4"/><ellipse cx="435" cy="321" rx="110" ry="40" fill="none" stroke="#E8F5E9" stroke-width="4"/>'
        f'<path d="M330 190 V215 H540 V190" fill="none" stroke="#E8F5E9" stroke-width="3"/>')
    # floodlight glows
    for x in [60,810]:
        s+=f'<circle cx="{x}" cy="70" r="120" fill="#FFF6DD" opacity="0.10"/><rect x="{x-24}" y="58" width="48" height="22" rx="4" fill="#FFF6DD"/>'
    # ball
    s+=f'<circle cx="470" cy="380" r="16" fill="#fff"/><path d="M470 370 l8 6 -3 9 h-10 l-3 -9z" fill="#111"/>'
    # lanterns hanging
    def ry(x): return 18+40*(1-((x-435)/435)**2)
    pts=' '.join(f'{x},{ry(x):.1f}' for x in range(0,871,10))
    s+=f'<polyline points="{pts}" fill="none" stroke="#C98A3A" stroke-width="3"/>'
    for x in [143,727]:
        s+=f'<line x1="{x}" y1="{ry(x):.0f}" x2="{x}" y2="{ry(x)+20:.0f}" stroke="#C98A3A" stroke-width="3"/>'+lantern(x,ry(x)+26,0.42,tag)
    s+=band(452,tag,"#F2A93B","#4FD1A5")
    return s
def eid_mural(tag="E"):
    s=defs(tag)+grad(tag,'bg',[(0,'#120B2E'),(1,'#2B1E4A')])
    s+=f'<rect width="870" height="508" fill="url(#{tag}bg)"/>'+stars(40,21,420)
    cols=["#F2A93B","#4FD1A5","#9C8CFF","#FF7A8A","#22D3EE"]
    random.seed(2)
    for (cx,cy,r,c) in [(150,150,110,0),(435,120,130,3),(720,170,115,1),(290,300,70,2),(610,330,80,4)]:
        for k in range(20):
            a=2*math.pi*k/20
            x2=cx+r*math.cos(a); y2=cy+r*math.sin(a)
            s+=f'<line x1="{cx+r*0.25*math.cos(a):.0f}" y1="{cy+r*0.25*math.sin(a):.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{cols[c]}" stroke-width="4" stroke-linecap="round" opacity="0.9"/>'
            s+=f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="4" fill="#FFF6DD"/>'
    s+=crescent(800,60,26,tag)
    s+=band(452,tag,"#F2A93B","#FF7A8A")
    return s
def menu_mural(tag="N"):
    s=defs(tag)+grad(tag,'bg',[(0,'#1B1840'),(1,'#0B0F1C')])
    s+=f'<rect width="870" height="508" fill="url(#{tag}bg)"/>'+stars(30,13,120)
    def ry(x): return 20+50*(1-((x-435)/435)**2)
    pts=' '.join(f'{x},{ry(x):.1f}' for x in range(0,871,10))
    s+=f'<polyline points="{pts}" fill="none" stroke="#C98A3A" stroke-width="4"/>'
    cols=["#F2A93B","#4FD1A5","#9C8CFF","#FF7A8A"]
    for k,x in enumerate(range(12,860,36)):
        y=ry(x); y2=ry(x+30)
        s+=f'<path d="M{x} {y:.1f} L{x+30} {y2:.1f} L{x+15} {(y+y2)/2+30:.1f}Z" fill="{cols[k%4]}"/>'
    s+=f'<circle cx="435" cy="250" r="120" fill="url(#{tag}glow)"/>'+lantern(435,140,0.85,tag)
    s+=band(452,tag,"#F2A93B","#4FD1A5")
    return s
