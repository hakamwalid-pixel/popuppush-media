exec(open('gen3.py').read())
import os
os.makedirs('out',exist_ok=True)
names={'popuppush-screens-logo-1-two-screens':G,'popuppush-screens-logo-2-wall':H,'popuppush-screens-logo-3-center':M}
for n,f in names.items():
    body=f()
    open(f'out/{n}-icon-dark.svg','w').write(svg(body))
    open(f'out/{n}-icon-transparent.svg','w').write(svg(body,bg=False))
    g=f'<g transform="scale(0.3125)">{body}</g>'
    for bgname,mode,col in [('dark','d','#EEF1F6'),('transparent','t','#EEF1F6'),('light','l','#0D1016')]:
        b='<rect width="1100" height="320" fill="#FFFFFF"/>' if mode=='l' else ''
        txt=f'<text x="330" y="196" font-family="Readex Pro" font-weight="700" font-size="120" fill="{col}">Popup<tspan fill="#F2A93B">Push</tspan></text>'
        open(f'out/{n}-lockup-{bgname}.svg','w').write(svg(b+g+txt,1100,320,bg=(mode=='d')))
