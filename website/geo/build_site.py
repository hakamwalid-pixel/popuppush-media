import re, html, json, os, datetime
ROOT='/home/claude/popuppush-media'
OUT=ROOT+'/docs'
BASE='https://hakamwalid-pixel.github.io/popuppush-media/'
TODAY='2026-12-14'
SRC=[
 ('about','website/geo/pages/ar/about.md',None),
 ('choose-system','website/geo/pages/ar/choose-system.md',None),
 ('price','website/geo/pages/price-ar.md','كم سعر نظام شاشات المنيو للمطاعم والكافيهات في السعودية؟'),
 ('existing-screens','website/geo/linkedin/article-2-existing-screens-ar.md',None),
 ('new-branch','website/geo/linkedin/article-3-new-branch-ar.md',None),
 ('all-branches','website/geo/linkedin/article-4-all-branches-ar.md',None),
 ('phone-control','website/geo/pages/ar/phone-control.md',None),
 ('video-wall','website/geo/pages/ar/video-wall.md',None),
 ('prayer-time','website/geo/pages/ar/prayer-time.md',None),
 ('two-matches','website/geo/pages/ar/two-matches.md',None),
 ('offers-during-match','website/geo/pages/ar/offers-during-match.md',None),
]
def inl(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'\[(.+?)\]\((https?://[^)]+)\)',r'<a href="\2">\1</a>',s)
    s=re.sub(r'(?<!href=")(https://[^\s<]+)',r'<a href="\1">\1</a>',s)
    return s
def md2html(body):
    out=[];lst=None;table=[];title=None;short=None
    def close():
        nonlocal lst
        if lst: out.append(f'</{lst}>'); lst=None
    def flush_table():
        nonlocal table
        if table:
            rows=[[c.strip() for c in r.strip('|').split('|')] for r in table if not re.match(r'^\|\s*-',r)]
            h='<div class="tbl"><table><thead><tr>'+''.join(f'<th>{inl(c)}</th>' for c in rows[0])+'</tr></thead><tbody>'
            for r in rows[1:]: h+='<tr>'+''.join(f'<td>{inl(c)}</td>' for c in r)+'</tr>'
            out.append(h+'</tbody></table></div>'); table=[]
    lines=body.split('\n'); i=0
    while i<len(lines):
        l=lines[i]
        if l.startswith('|'): close(); table.append(l); i+=1; continue
        else: flush_table()
        if l.startswith('# '): title=l[2:].strip()
        elif not l.strip(): close()
        elif l.startswith('## '): close(); out.append(f'<h2>{inl(l[3:])}</h2>')
        elif re.match(r'^(- |\d+\. )',l):
            t='ul' if l.startswith('- ') else 'ol'
            if lst!=t: close(); out.append(f'<{t}>'); lst=t
            out.append(f'<li>{inl(re.sub(r"^(- |\d+\. )","",l))}</li>')
        elif l.startswith('**') and i+1<len(lines) and lines[i+1].strip() and not lines[i+1].startswith(('#','-','|','**')) and l.endswith('**'):
            close(); out.append(f'<div class="qa"><h3>{inl(l.strip("*"))}</h3><p>{inl(lines[i+1])}</p></div>'); i+=1
        else:
            close()
            if l.startswith('**الجواب المختصر:**') or l.startswith('**Short answer:**'):
                short=re.sub(r'\*\*','',l.split(':**',1)[1]).strip()
                out.append(f'<p class="answer">{inl(l)}</p>')
            elif l.startswith('آخر تحديث') or l.startswith('Last updated'): pass
            elif l.startswith('[Book a free demo]'): pass
            elif 'wa.me/message' in l and l.startswith('['): pass
            elif l.startswith('احجز ديمو مجاني:') or l.startswith('التفاصيل الكاملة:'): pass
            else: out.append(f'<p>{inl(l)}</p>')
        i+=1
    close(); flush_table()
    return title,short,'\n'.join(out)
CSS='''*{box-sizing:border-box}body{margin:0;background:#0D1016;color:#EEF1F6;font-family:"IBM Plex Sans Arabic",system-ui,sans-serif;line-height:1.9;font-size:18px}
a{color:#F7C877}header{border-bottom:1px solid #2A3240;padding:18px 20px}header .in,main,footer .in{max-width:820px;margin:0 auto}
header img{height:38px;display:block}main{padding:28px 20px 40px}h1,h2,h3{font-family:"Readex Pro","IBM Plex Sans Arabic",sans-serif;line-height:1.5}
h1{font-size:30px;margin:6px 0 18px}h2{font-size:22px;margin:34px 0 10px;color:#F2A93B}h3{font-size:18px;margin:0 0 4px}
.answer{background:#151A23;border:1px solid #2A3240;border-radius:18px;padding:18px 20px}.meta{color:#9AA4B5;font-size:14px}
.tbl{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:16px}th,td{border:1px solid #2A3240;padding:10px;text-align:right;vertical-align:top}th{background:#1E2531}
.qa{background:#151A23;border-radius:18px;padding:14px 18px;margin:10px 0}.qa p{margin:0;color:#D6DBE4}
.cta{display:inline-block;background:#F2A93B;color:#0D1016;text-decoration:none;font-weight:700;border-radius:999px;padding:12px 26px;margin:8px 0}
.cards{display:grid;gap:14px}.card{display:block;background:#151A23;border:1px solid #2A3240;border-radius:18px;padding:18px 20px;text-decoration:none;color:#EEF1F6}.card b{color:#F7C877}
footer{border-top:1px solid #2A3240;color:#9AA4B5;font-size:14px;padding:22px 20px}nav.crumb{font-size:14px;color:#9AA4B5}'''
APP={"@type":"SoftwareApplication","@id":"https://popuppush.com/#app","name":"PopupPush","applicationCategory":"BusinessApplication","operatingSystem":"Web, Android, tvOS, iOS","downloadUrl":"https://apps.apple.com/app/popuppush/id6476456178","publisher":{"@id":"https://popuppush.com/#org"},"offers":[{"@type":"Offer","name":"Content package","price":"50","priceCurrency":"SAR","description":"Per screen per month, excluding VAT"},{"@type":"Offer","name":"Matches package","price":"5000","priceCurrency":"SAR","description":"First year; renewal SAR 3,500; excluding VAT"}]}
ORG={"@type":"Organization","@id":"https://popuppush.com/#org","name":"PopupPush","alternateName":"بوب أب بوش","url":"https://popuppush.com","logo":"https://popuppush.com/popuppush-icon-512.png","sameAs":["https://instagram.com/popuppush.sa","https://www.tiktok.com/@popuppush.sa","https://www.youtube.com/channel/UCmjzh7ZTMmI4vWipB13TCzA","https://www.facebook.com/popuppush.sa","https://www.linkedin.com/company/popuppush-sa","https://x.com/popuppush_sa","https://apps.apple.com/app/popuppush/id6476456178","https://apps.apple.com/app/popuppush-remote/id6748704034","https://apps.apple.com/app/popuppushmobile/id6667118539","https://apps.apple.com/developer/livaat-portal-l-l-c/id1614902767","https://www.crunchbase.com/organization/popuppush","https://www.g2.com/products/popuppush/reviews"],"address":{"@type":"PostalAddress","streetAddress":"3416 طريق الإمام سعود بن فيصل، حي الملقا، مركز أساس، الطابق الثاني","addressLocality":"Riyadh","addressRegion":"Riyadh Province","postalCode":"13522","addressCountry":"SA"}}
L={'ar':dict(dir='rtl',hub='دليل شاشات المطاعم والكافيهات',demo_h='احجز ديمو مجاني',demo_p='نريك على الشاشة ماذا تستطيع أن تفعل في مكانك، مع عرض سعر واضح لعدد شاشاتك.',demo_b='احجز ديمو مجاني على واتساب',upd='آخر تحديث: 14 ديسمبر 2026 · الأسعار بالريال السعودي ولا تشمل ضريبة القيمة المضافة.',foot='PopupPush (بوب أب بوش): منصة سعودية من الرياض لإدارة شاشات المقاهي والمطاعم: المباريات والمنيو والعروض والموسيقى، من تطبيق واحد.',addr='مركز أساس، الطابق الثاني، طريق الإمام سعود بن فيصل، الرياض',loc='ar_SA',sw='English',alt='PopupPush بوب أب بوش'),
'en':dict(dir='ltr',hub='Restaurant & café screens guide',demo_h='Book a free demo',demo_p="We'll show you on screen what you can do at your venue, with a clear quote for your number of screens.",demo_b='Book a free demo on WhatsApp',upd='Last updated: 14 December 2026 · Prices in Saudi riyals (SAR), excluding VAT.',foot='PopupPush: a Saudi platform from Riyadh for running café and restaurant screens: matches, menus, offers and music, from one app.',addr='Asas Center, 2nd floor, Imam Saud bin Faisal Road, Riyadh, Saudi Arabia',loc='en_US',sw='العربية',alt='PopupPush'),}
def u(lang,slug): return BASE+('en/' if lang=='en' else '')+(slug+'/' if slug else '')
def page(slug,title,desc,body,ld,crumb=True,lang='ar'):
    t=L[lang]; other='en' if lang=='ar' else 'ar'; url=u(lang,slug)
    font='IBM+Plex+Sans+Arabic:wght@400;700&family=Readex+Pro:wght@600' if lang=='ar' else 'Inter:wght@400;700&family=Readex+Pro:wght@600'
    css=CSS if lang=='ar' else CSS.replace('text-align:right','text-align:left').replace('"IBM Plex Sans Arabic",system-ui','Inter,system-ui')
    return f'''<!doctype html><html lang="{lang}" dir="{t['dir']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | PopupPush</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ar" href="{u('ar',slug)}"><link rel="alternate" hreflang="en" href="{u('en',slug)}"><link rel="alternate" hreflang="x-default" href="{u('ar',slug)}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="{BASE}assets/cover.png"><meta property="og:url" content="{url}"><meta property="og:locale" content="{t['loc']}"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family={font}&display=swap" rel="stylesheet">
<style>{css}header .in{{display:flex;justify-content:space-between;align-items:center}}.sw{{font-size:15px}}</style><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head><body>
<header><div class="in"><a href="https://popuppush.com"><img src="{BASE}assets/logo.png" alt="{t['alt']}"></a><a class="sw" hreflang="{other}" href="{u(other,slug)}">{L[other]['sw'] if False else t['sw']}</a></div></header>
<main>{'<nav class="crumb"><a href="'+u(lang,'')+'">'+t['hub']+'</a></nav>' if crumb else ''}
{body}
<h2>{t['demo_h']}</h2><p>{t['demo_p']}</p>
<a class="cta" href="https://wa.me/message/632Q3YWQWBM2C1">{t['demo_b']}</a>
<p class="meta">{t['upd']}</p></main>
<footer><div class="in">{t['foot']} · <a href="https://popuppush.com">popuppush.com</a> · {t['addr']}</div></footer>
</body></html>'''
SRC_EN=[('about','website/geo/pages/en/about.md',None),('choose-system','website/geo/pages/en/choose-system.md',None),('price','website/geo/pages/price-en.md','How much does a digital menu screen system cost for restaurants and cafés in Saudi Arabia?'),
 ('existing-screens','website/geo/pages/en/existing-screens.md',None),('new-branch','website/geo/pages/en/new-branch.md',None),('all-branches','website/geo/pages/en/all-branches.md',None),
 ('phone-control','website/geo/pages/en/phone-control.md',None),('video-wall','website/geo/pages/en/video-wall.md',None),('prayer-time','website/geo/pages/en/prayer-time.md',None),
 ('two-matches','website/geo/pages/en/two-matches.md',None),('offers-during-match','website/geo/pages/en/offers-during-match.md',None)]
def build(lang,src):
    pages=[]
    for slug,f,forced in src:
        md=open(os.path.join(ROOT,f)).read(); body=md.split('---',2)[2].strip()
        title,short,h=md2html(body); title=forced or title
        h=re.sub(r'<h2>(Work it out for your venue|احسبها على مكانك|اعرف إن كانت شاشاتك جاهزة|فرعك الجديد يفتح قريباً؟|شاهدها على فروعك)</h2>\s*<p>[^<]*</p>','',h)
        qa=re.findall(r'<div class="qa"><h3>(.*?)</h3><p>(.*?)</p></div>',h)
        url=u(lang,slug)
        ld={"@context":"https://schema.org","@graph":[ORG,APP,
            {"@type":"Article","headline":title,"inLanguage":lang,"datePublished":TODAY,"dateModified":TODAY,"author":{"@id":"https://popuppush.com/#org"},"publisher":{"@id":"https://popuppush.com/#org"},"mainEntityOfPage":url,"image":BASE+"assets/cover.png"},
            {"@type":"FAQPage","inLanguage":lang,"mainEntity":[{"@type":"Question","name":title,"acceptedAnswer":{"@type":"Answer","text":short}}]+[{"@type":"Question","name":re.sub('<[^>]+>','',q),"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in qa]}]}
        d=OUT+('/en' if lang=='en' else '')+'/'+slug; os.makedirs(d,exist_ok=True)
        open(d+'/index.html','w').write(page(slug,title,short[:155],f'<h1>{html.escape(title)}</h1>\n'+h,ld,lang=lang))
        pages.append((slug,title,short))
    cards=''.join(f'<a class="card" href="{u(lang,s)}"><b>{html.escape(t)}</b><br>{html.escape(sh)}</a>' for s,t,sh in pages)
    if lang=='ar':
        hb=f'''<h1>دليل شاشات المطاعم والكافيهات في السعودية</h1>
<p class="answer"><strong>PopupPush (بوب أب بوش)</strong> منصة سعودية من الرياض لإدارة شاشات المقاهي والمطاعم: المباريات والمنيو والعروض والموسيقى، من لوحة تحكم واحدة أو من الجوال، بلا ريموتات. فريقنا يركّب ويجهّز في مكانك، والدعم بالعربية.</p>
<p>هنا نجيب بوضوح على الأسئلة التي نسمعها من المطاعم والكافيهات قبل أي قرار.</p><div class="cards">{cards}</div>
<h2>الأسعار باختصار</h2><p>باقة المحتوى بـ50 ريالاً للشاشة شهرياً. باقة المباريات بـ5,000 ريال للسنة الأولى و3,500 ريال للتجديد. PopupPush لا يوفّر قنوات ولا بثاً، والمباريات تُعرض من اشتراك مكانك.</p>'''
        ht,hd='دليل شاشات المطاعم والكافيهات في السعودية','أجوبة واضحة عن شاشات المنيو للمطاعم والكافيهات في السعودية: الأسعار، الشاشات الحالية، الفروع الجديدة، وإدارة كل الفروع من مكان واحد.'
    else:
        hb=f'''<h1>Digital menu and screen guide for restaurants and cafés in Saudi Arabia</h1>
<p class="answer"><strong>PopupPush</strong> is a Saudi platform, based in Riyadh, for running café and restaurant screens: matches, menus, offers and music, from one dashboard or your phone, with no remotes. Our team installs and sets up at your venue, with support in Arabic.</p>
<p>Clear answers to the questions restaurants and cafés ask us before they decide.</p><div class="cards">{cards}</div>
<h2>Pricing at a glance</h2><p>Content package: SAR 50 per screen per month. Matches package: SAR 5,000 for the first year and SAR 3,500 to renew. PopupPush does not provide channels or broadcasts; matches are shown from your venue's own subscription.</p>'''
        ht,hd='Digital menu and screen guide for restaurants and cafés in Saudi Arabia','Clear answers on digital menu screens for restaurants and cafés in Saudi Arabia: pricing, existing screens, new branches, and managing every branch from one place.'
    hub_ld={"@context":"https://schema.org","@graph":[ORG,APP,{"@type":"WebSite","name":ht+" — PopupPush","url":u(lang,''),"inLanguage":lang,"publisher":{"@id":"https://popuppush.com/#org"}}]}
    os.makedirs(OUT+('/en' if lang=='en' else ''),exist_ok=True)
    open(OUT+('/en' if lang=='en' else '')+'/index.html','w').write(page('',ht,hd,hb,hub_ld,crumb=False,lang=lang))
    return pages
P={'ar':build('ar',SRC),'en':build('en',SRC_EN)}
slugs=['']+[s for s,_,_ in SRC]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
for lang in ('ar','en'):
    for sl in slugs:
        sm+=f'  <url><loc>{u(lang,sl)}</loc><lastmod>{TODAY}</lastmod><xhtml:link rel="alternate" hreflang="ar" href="{u("ar",sl)}"/><xhtml:link rel="alternate" hreflang="en" href="{u("en",sl)}"/><xhtml:link rel="alternate" hreflang="x-default" href="{u("ar",sl)}"/></url>\n'
open(OUT+'/sitemap.xml','w').write(sm+'</urlset>\n')
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
llm='# PopupPush — restaurant and café screens guide (Saudi Arabia)\n\n> PopupPush (بوب أب بوش) is a Saudi platform from Riyadh for running café and restaurant screens: matches, menus, offers and music, from one app. Official site: https://popuppush.com\n\n## العربية\n'+''.join(f'- [{t}]({u("ar",s)}): {sh}\n' for s,t,sh in P['ar'])+'\n## English\n'+''.join(f'- [{t}]({u("en",s)}): {sh}\n' for s,t,sh in P['en'])+'\nPricing: Content package SAR 50 per screen per month; Matches package SAR 5,000 first year, SAR 3,500 renewal; prices exclude VAT.\n'
open(OUT+'/llms.txt','w').write(llm)
open(OUT+'/.nojekyll','w').write('')
for lang in ('ar','en'):
    for sl in slugs: print(u(lang,sl))

# Plain-text sitemap (Search Console fallback when sitemap.xml shows "Couldn't fetch")
import re as _re, os as _os
_xml=open(_os.path.join(OUT,'sitemap.xml'),encoding='utf-8').read() if 'OUT' in globals() else open('docs/sitemap.xml',encoding='utf-8').read()
open(_os.path.join(OUT,'sitemap.txt') if 'OUT' in globals() else 'docs/sitemap.txt','w',encoding='utf-8').write('\n'.join(_re.findall(r'<loc>([^<]+)</loc>',_xml))+'\n')
