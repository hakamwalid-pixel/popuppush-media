import math, random
def lantern(x,y,sc,tag,glass="#F7C877"):
    g=f'<g transform="translate({x},{y}) scale({sc})">'
    g+=(f'<circle cx="0" cy="-8" r="9" fill="none" stroke="url(#{tag}gold)" stroke-width="4"/>'
        f'<path d="M-34 40 L0 0 L34 40Z" fill="url(#{tag}gold)"/>'
        f'<rect x="-44" y="40" width="88" height="12" rx="4" fill="url(#{tag}gold)"/>'
        f'<path d="M-40 52 H40 L48 150 H-48Z" fill="{glass}" opacity="0.9"/>'
        f'<path d="M-40 52 H40 L48 150 H-48Z" fill="url(#{tag}lglow)"/>'
        f'<path d="M-14 52 L-17 150 M14 52 L17 150" stroke="url(#{tag}gold)" stroke-width="5"/>'
        f'<path d="M-40 52 H40 L48 150 H-48Z" fill="none" stroke="url(#{tag}gold)" stroke-width="6"/>'
        f'<path d="M-48 150 H48 L26 186 H-26Z" fill="url(#{tag}gold)"/>'
        f'<circle cx="0" cy="196" r="9" fill="url(#{tag}gold)"/>'
        f'<circle cx="0" cy="100" r="62" fill="#FFD27A" opacity="0.12"/></g>')
    return g
def defs(tag):
    return (f'<defs><linearGradient id="{tag}gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE2A3"/><stop offset="0.45" stop-color="#F2A93B"/><stop offset="1" stop-color="#B86E1A"/></linearGradient>'
            f'<radialGradient id="{tag}lglow" cx="0.5" cy="0.5" r="0.6"><stop offset="0" stop-color="#FFF6DD" stop-opacity="0.9"/><stop offset="1" stop-color="#FFF6DD" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="{tag}glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#F2A93B" stop-opacity="0.5"/><stop offset="1" stop-color="#F2A93B" stop-opacity="0"/></radialGradient></defs>')
def band(y0,tag,c1="#F2A93B",c2="#4FD1A5"):
    s=f'<rect x="0" y="{y0}" width="870" height="56" fill="#121A26"/><rect x="0" y="{y0}" width="870" height="4" fill="{c1}"/><rect x="0" y="{y0+52}" width="870" height="4" fill="{c1}"/>'
    for i in range(0,870,48):
        cx=i+24; cy=y0+28
        s+=f'<path d="M{cx} {cy-16} L{cx+16} {cy} L{cx} {cy+16} L{cx-16} {cy}Z" fill="none" stroke="{c1}" stroke-width="3"/>'
        s+=f'<circle cx="{cx}" cy="{cy}" r="4" fill="{c2}"/>'
    return s
def lanterns_mural(tag="L", phase=0.0):
    s=defs(tag)
    s+=f'<defs><linearGradient id="{tag}bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B1840"/><stop offset="1" stop-color="#0B0F1C"/></linearGradient></defs>'
    s+=f'<rect width="870" height="508" fill="url(#{tag}bg)"/>'
    random.seed(3)
    for _ in range(50):
        x=random.uniform(5,865); y=random.uniform(5,300)
        s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([1.5,2,2.5])}" fill="#FFF" opacity="{random.uniform(0.3,0.9):.2f}"/>'
    # big crescent spanning left+middle
    s+=f'<mask id="{tag}cm"><rect width="870" height="508" fill="#fff"/><circle cx="232" cy="232" r="122" fill="#000"/></mask><circle cx="180" cy="268" r="136" fill="#FFE2A3" mask="url(#{tag}cm)"/>'
    # rope + bunting (crosses all screens)
    def ry(x): return 30+80*(1-((x-435)/435)**2)
    pts=' '.join(f'{x},{ry(x):.1f}' for x in range(0,871,10))
    s+=f'<polyline points="{pts}" fill="none" stroke="#C98A3A" stroke-width="4"/>'
    cols=["#F2A93B","#4FD1A5","#9C8CFF","#FF7A8A"]
    for k,x in enumerate(range(12,860,36)):
        y=ry(x); y2=ry(x+30)
        s+=f'<path d="M{x} {y:.1f} L{x+30} {y2:.1f} L{x+15} {(y+y2)/2+34:.1f}Z" fill="{cols[k%4]}" opacity="0.95"/>'
    # three lanterns, one per screen, swinging
    for (x,L,sc,ph,gl) in [(470,24,1.1,1.3,"#F7C877"),(727,110,1.0,2.4,"#FFB98A")]:
        y=ry(x); ang=6*math.sin(phase*2*math.pi+ph)
        s+=f'<g transform="rotate({ang:.2f} {x} {y:.1f})"><line x1="{x}" y1="{y:.1f}" x2="{x}" y2="{y+L:.1f}" stroke="#C98A3A" stroke-width="3"/>'+lantern(x,y+L+8,sc*0.9,tag,gl)+'</g>'
    s+=band(452,tag)
    return s
def iftar_mural(tag="I"):
    s=defs(tag)
    s+=(f'<defs><linearGradient id="{tag}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B1E4A"/><stop offset="0.55" stop-color="#B0413E"/><stop offset="0.8" stop-color="#F2A93B"/><stop offset="1" stop-color="#FFE2A3"/></linearGradient></defs>')
    s+=f'<rect width="870" height="452" fill="url(#{tag}sky)"/>'
    random.seed(5)
    for _ in range(25):
        s+=f'<circle cx="{random.uniform(5,865):.0f}" cy="{random.uniform(5,140):.0f}" r="2" fill="#FFF" opacity="{random.uniform(0.4,0.9):.2f}"/>'
    s+=f'<circle cx="760" cy="80" r="34" fill="#FFE2A3"/><circle cx="776" cy="70" r="31" fill="#2B1E4A"/>'
    s+=f'<circle cx="435" cy="380" r="120" fill="#FFE9B8"/><circle cx="435" cy="380" r="170" fill="url(#{tag}glow)"/>'
    D="#120E1C"
    sky=''
    # skyline silhouette continuous across
    for (x,w,h) in [(0,70,120),(66,50,170),(112,80,95),(330,46,150),(372,60,110),(470,54,140),(520,70,90),(640,40,210),(676,70,130),(742,60,175),(798,72,115)]:
        sky+=f'<rect x="{x}" y="{452-h}" width="{w}" height="{h}" fill="{D}"/>'
    # mosque on left screen
    sky+=(f'<rect x="170" y="352" width="150" height="100" fill="{D}"/><path d="M180 352 Q245 250 310 352Z" fill="{D}"/>'
          f'<rect x="241" y="262" width="8" height="30" fill="{D}"/><circle cx="245" cy="258" r="7" fill="{D}"/>'
          f'')
    # minaret on right screen
    sky+=(f'<rect x="596" y="232" width="26" height="220" fill="{D}"/><rect x="588" y="262" width="42" height="12" fill="{D}"/><rect x="590" y="330" width="38" height="10" fill="{D}"/>'
          f'<path d="M596 232 L609 198 L622 232Z" fill="{D}"/><rect x="607" y="182" width="4" height="18" fill="{D}"/>')
    s+=sky
    # lit windows scattered
    random.seed(9)
    for _ in range(30):
        x=random.choice([20,80,90,130,345,385,400,485,535,555,650,690,710,755,770,815,840]); y=random.uniform(330,440)
        s+=f'<rect x="{x}" y="{y:.0f}" width="7" height="9" fill="#FFD27A" opacity="0.8"/>'
    s+=band(452,tag,"#F2A93B","#FF7A8A")
    return s
