exec(open('gen.py').read().split("items={")[0])
# D: the P itself is a screen — bowl = display, stem = stand
def screenP():
    return ('<g transform="translate(-43,12)">'+f'<rect x="300" y="420" width="80" height="380" rx="40" fill="{CY}"/><rect x="300" y="420" width="80" height="120" fill="{CY}"/><path d="M340 540 V500 A0 0 0 0 1 340 500" fill="none"/>'
            f'<rect x="300" y="250" width="440" height="330" rx="70" fill="{CY}"/>'
            f'<rect x="340" y="290" width="360" height="250" rx="40" fill="{SCR}"/>'
            # content on the screen: honey offer + lines
            f'<rect x="380" y="330" width="150" height="110" rx="22" fill="{HN}"/>'
            f'<rect x="555" y="340" width="110" height="24" rx="12" fill="#EEF1F6"/>'
            f'<rect x="555" y="384" width="80" height="24" rx="12" fill="#9AA4B5"/>'
            f'<rect x="380" y="470" width="285" height="24" rx="12" fill="{MINT}"/>'
                        f'<circle cx="760" cy="250" r="50" fill="{HN}" stroke="{BG}" stroke-width="18"/></g>')
# E: 2x2 screen grid, each screen alive with content, P on main
def gridE():
    t=''
    S=[(232,232),(522,232),(232,522),(522,522)]
    for x,y in S: t+=f'<rect x="{x}" y="{y}" width="270" height="270" rx="56" fill="{SCR}"/>'
    t+=P(367,367,0.62)
    # menu lines
    t+=(f'<rect x="572" y="292" width="170" height="26" rx="13" fill="{HN}"/>'
        f'<rect x="572" y="342" width="120" height="26" rx="13" fill="#EEF1F6"/>'
        f'<rect x="572" y="392" width="150" height="26" rx="13" fill="#EEF1F6"/>'
        f'<rect x="572" y="442" width="90" height="26" rx="13" fill="#EEF1F6"/>')
    # play (match)
    t+=f'<path d="M335 590 L335 724 L447 657 Z" fill="{MINT}" stroke="{MINT}" stroke-width="20" stroke-linejoin="round"/>'
    # offer tag
    t+=(f'<rect x="580" y="582" width="154" height="150" rx="30" fill="{PUR}"/>'
        f'<text x="657" y="682" text-anchor="middle" font-family="Readex Pro" font-weight="700" font-size="78" fill="{BG}">%</text>')
    t+=f'<circle cx="778" cy="246" r="44" fill="{HN}" stroke="{BG}" stroke-width="16"/>'
    return t
# F: current screen, glowing, with two screens behind in brand colours (clearer B)
def stackF():
    return (f'<rect x="352" y="170" width="480" height="400" rx="96" fill="{PUR}"/>'
            f'<rect x="292" y="224" width="510" height="430" rx="104" fill="{CY}" stroke="{BG}" stroke-width="16"/>'
            f'<rect x="212" y="282" width="569" height="482" rx="120" fill="{SCR}" stroke="{BG}" stroke-width="16"/>'
            f'<rect x="422" y="760" width="148" height="44" rx="10" fill="{SCR}"/>'
            + P(496,529,1,CY) + f'<circle cx="682" cy="368" r="53" fill="{HN}"/>')
items={'D_screenP':screenP(),'E_grid':gridE(),'F_stack':stackF()}
for k,v in items.items():
    open(f'{k}_icon.svg','w').write(svg(v)); open(f'{k}_lockup.svg','w').write(lockup(v,k))
