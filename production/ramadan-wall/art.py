import math
def mural(tag="a"):
    # local canvas 870 x 508
    def rot(px,py,ang,cx=735,cy=300):
        a=math.radians(ang); dx,dy=px-cx,py-cy
        return cx+dx*math.cos(a)-dy*math.sin(a), cy+dx*math.sin(a)+dy*math.cos(a)
    ANG=-24
    tx,ty=rot(598,182,ANG); ty-=40
    s=(f'<defs><linearGradient id="{tag}bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16324F"/><stop offset="1" stop-color="#0B111A"/></linearGradient>'
       f'<radialGradient id="{tag}glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#F2A93B" stop-opacity="0.55"/><stop offset="1" stop-color="#F2A93B" stop-opacity="0"/></radialGradient>'
       f'<linearGradient id="{tag}gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE2A3"/><stop offset="0.45" stop-color="#F2A93B"/><stop offset="1" stop-color="#B86E1A"/></linearGradient>'
       f'<linearGradient id="{tag}str" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7C877"/><stop offset="1" stop-color="#C98A3A"/></linearGradient></defs>')
    s+=f'<rect width="870" height="508" fill="url(#{tag}bg)"/>'
    s+=f'<circle cx="700" cy="290" r="250" fill="url(#{tag}glow)"/><circle cx="170" cy="360" r="170" fill="url(#{tag}glow)" opacity="0.7"/>'
    import random; random.seed(7)
    for _ in range(46):
        x=random.uniform(10,860); y=random.uniform(10,250); r=random.choice([1.5,2,2.5,3])
        s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#FFFFFF" opacity="{random.uniform(0.35,0.9):.2f}"/>'
    # crescent
    s+=f'<circle cx="120" cy="95" r="44" fill="#FFE2A3"/><circle cx="140" cy="82" r="40" fill="#16324F"/>'
    # dallah (rotated to pour)
    d=(f'<path d="M705 272 L718 205 L706 170 H764 L752 205 L765 272Z" fill="url(#{tag}gold)"/>'
       f'<path d="M700 300 Q650 280 630 232 Q620 205 598 182 L614 174 Q652 198 670 240 Q682 268 714 280 Z" fill="url(#{tag}gold)"/>'
       f'<path d="M650 400 Q640 300 700 268 L770 268 Q830 300 820 400 Q815 425 790 425 H680 Q655 425 650 400Z" fill="url(#{tag}gold)"/>'
       f'<path d="M662 330 H808" stroke="#B86E1A" stroke-width="6" opacity="0.7"/><path d="M668 360 H802" stroke="#FFE2A3" stroke-width="3" opacity="0.6"/>'
       f'<path d="M706 172 Q735 128 764 172 Z" fill="url(#{tag}gold)"/><rect x="731" y="104" width="8" height="40" rx="4" fill="#F2A93B"/><circle cx="735" cy="102" r="10" fill="#FFE2A3"/>'
       f'<path d="M766 196 Q850 206 836 300 Q830 334 806 350" fill="none" stroke="url(#{tag}gold)" stroke-width="16" stroke-linecap="round"/>'
       f'<rect x="668" y="424" width="134" height="16" rx="8" fill="#B86E1A"/>')
    s+=f'<g transform="translate(0,-40) rotate({ANG} 735 300)">{d}</g>'
    # stream: tip -> cup (crosses the screens)
    cupx,cupy=160,330
    s+=(f'<path d="M{tx:.0f} {ty:.0f} C {tx-170:.0f} {ty-55:.0f}, {cupx+120} {cupy-150}, {cupx+6} {cupy-6}" fill="none" stroke="url(#{tag}str)" stroke-width="11" stroke-linecap="round"/>'
        f'<path d="M{tx:.0f} {ty:.0f} C {tx-170:.0f} {ty-55:.0f}, {cupx+120} {cupy-150}, {cupx+6} {cupy-6}" fill="none" stroke="#FFF3D6" stroke-width="3" stroke-linecap="round" opacity="0.6"/>')
    for (x,y,r) in [(cupx+40,cupy-30,4),(cupx-18,cupy-20,3),(cupx+60,cupy-12,3)]:
        s+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F7C877"/>'
    # fenjan
    s+=(f'<path d="M{cupx-62} {cupy} H{cupx+62} Q{cupx+56} {cupy+72} {cupx+20} {cupy+78} H{cupx-20} Q{cupx-56} {cupy+72} {cupx-62} {cupy}Z" fill="#F6EEE2"/>'
        f'<ellipse cx="{cupx}" cy="{cupy}" rx="62" ry="12" fill="#C98A3A"/><ellipse cx="{cupx}" cy="{cupy}" rx="62" ry="12" fill="none" stroke="#F2A93B" stroke-width="4"/>'
        f'<path d="M{cupx-58} {cupy+22} H{cupx+58}" stroke="#F2A93B" stroke-width="5"/>'
        f'<ellipse cx="{cupx}" cy="{cupy+86}" rx="78" ry="10" fill="#000" opacity="0.35"/>')
    # sadu band
    y0=452
    s+=f'<rect x="0" y="{y0}" width="870" height="56" fill="#1A1410"/>'
    s+=f'<rect x="0" y="{y0}" width="870" height="5" fill="#F2A93B"/><rect x="0" y="503" width="870" height="5" fill="#F2A93B"/>'
    for i in range(0,870,58):
        s+=f'<path d="M{i} {y0+48} L{i+29} {y0+10} L{i+58} {y0+48}Z" fill="#B0413E"/><path d="M{i+15} {y0+48} L{i+29} {y0+28} L{i+43} {y0+48}Z" fill="#F6EEE2"/>'
        s+=f'<rect x="{i+26}" y="{y0+12}" width="6" height="6" fill="#F2A93B" transform="rotate(45 {i+29} {y0+15})"/>'
    return s
