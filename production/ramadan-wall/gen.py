BG="#0D1016"; SCR="#3A3229"; SCR2="#2C261F"; SCR3="#221E19"; CY="#22D3EE"; HN="#F2A93B"; MINT="#4FD1A5"; PUR="#9C8CFF"
def P(cx, cy, s=1.0, color=CY):
    # P centred at (cx,cy); local box 212x298 centred
    return (f'<g transform="translate({cx},{cy}) scale({s}) translate(-78,-121)" fill="none" stroke="{color}" '
            f'stroke-width="56" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M0 0 V242"/><path d="M0 0 H96 A59 59 0 0 1 96 118 H0"/></g>')
def svg(body, w=1024, h=1024, bg=True):
    b = f'<rect width="{w}" height="{h}" fill="{BG}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}{body}</svg>'

# Current (reference)
def cur():
    return (f'<rect x="228" y="262" width="569" height="482" rx="120" fill="{SCR}"/>'
            f'<rect x="438" y="736" width="148" height="46" rx="10" fill="{SCR}"/>'
            + P(512,509) + f'<circle cx="698" cy="348" r="53" fill="{HN}"/>')

# A: 2x2 video wall, P spans the wall
def wallA():
    x0,y0,W,H,g = 212,262,600,470,14
    tw,th=(W-g)/2,(H-g)/2
    r=110; ri=22
    tiles=''
    corners=[(r,ri,ri,ri),(ri,r,ri,ri),(ri,ri,ri,r),(ri,ri,r,ri)]  # tl,tr,br,bl radii per tile
    pos=[(x0,y0),(x0+tw+g,y0),(x0+tw+g,y0+th+g),(x0,y0+th+g)]
    for (x,y),(a,b,c,d) in zip(pos,[(r,ri,ri,ri),(ri,r,ri,ri),(ri,ri,ri,ri),(ri,ri,ri,ri)]):
        pass
    def rr(x,y,w,h,tl,tr,br,bl):
        return (f'<path fill="{SCR}" d="M{x+tl} {y} H{x+w-tr} A{tr} {tr} 0 0 1 {x+w} {y+tr} V{y+h-br} A{br} {br} 0 0 1 {x+w-br} {y+h} '
                f'H{x+bl} A{bl} {bl} 0 0 1 {x} {y+h-bl} V{y+tl} A{tl} {tl} 0 0 1 {x+tl} {y} Z"/>')
    tiles += rr(x0,y0,tw,th,r,ri,ri,ri)
    tiles += rr(x0+tw+g,y0,tw,th,ri,r,ri,ri)
    tiles += rr(x0+tw+g,y0+th+g,tw,th,ri,ri,r,ri)
    tiles += rr(x0,y0+th+g,tw,th,ri,ri,ri,r)
    # P drawn, then gaps cut through it (BG strokes) so it reads as one image across screens
    gaps=(f'<rect x="{x0+tw}" y="{y0}" width="{g}" height="{H}" fill="{BG}"/>'
          f'<rect x="{x0}" y="{y0+th}" width="{W}" height="{g}" fill="{BG}"/>')
    stand=f'<rect x="438" y="{y0+H+10}" width="148" height="40" rx="10" fill="{SCR}"/>'
    return tiles+P(518,531)+gaps+stand+f'<circle cx="708" cy="352" r="48" fill="{HN}"/>'

# B: stacked screens (depth)
def stackB():
    back2=f'<rect x="330" y="186" width="500" height="420" rx="104" fill="{SCR3}" stroke="{BG}" stroke-width="14"/>'
    back1=f'<rect x="272" y="234" width="534" height="452" rx="112" fill="{SCR2}" stroke="{BG}" stroke-width="14"/>'
    front=(f'<rect x="212" y="282" width="569" height="482" rx="120" fill="{SCR}" stroke="{BG}" stroke-width="14"/>'
           f'<rect x="422" y="757" width="148" height="44" rx="10" fill="{SCR}"/>')
    return back2+back1+front+P(496,529)+f'<circle cx="682" cy="368" r="53" fill="{HN}"/>'

# C: triptych — central screen + two side portrait screens with content bars
def tripC():
    L=(f'<rect x="70" y="380" width="210" height="300" rx="48" fill="{SCR2}"/>'
       f'<rect x="106" y="430" width="110" height="22" rx="11" fill="{MINT}"/>'
       f'<rect x="106" y="472" width="80" height="22" rx="11" fill="#5A5045"/>'
       f'<rect x="106" y="514" width="96" height="22" rx="11" fill="#5A5045"/>')
    R=(f'<rect x="744" y="380" width="210" height="300" rx="48" fill="{SCR2}"/>'
       f'<rect x="808" y="430" width="112" height="112" rx="26" fill="{PUR}"/>'
       f'<rect x="828" y="566" width="92" height="22" rx="11" fill="#5A5045"/>')
    C=(f'<rect x="262" y="272" width="500" height="430" rx="108" fill="{SCR}" stroke="{BG}" stroke-width="16"/>'
       f'<rect x="438" y="698" width="148" height="44" rx="10" fill="{SCR}"/>')
    return L+R+C+P(512,490,0.85)+f'<circle cx="672" cy="350" r="46" fill="{HN}"/>'

def lockup(icon_body, name):
    # icon scaled into 300px box + wordmark
    g=f'<g transform="translate(0,0) scale(0.3125)">{icon_body}</g>'
    txt=(f'<text x="330" y="196" font-family="Readex Pro" font-weight="700" font-size="120" fill="#EEF1F6">Popup'
         f'<tspan fill="{HN}">Push</tspan></text>')
    return svg(g+txt, 1000, 320)

items={'current':cur(),'A_wall':wallA(),'B_stack':stackB(),'C_triptych':tripC()}
for k,v in items.items():
    open(f'{k}_icon.svg','w').write(svg(v))
    open(f'{k}_lockup.svg','w').write(lockup(v,k))
