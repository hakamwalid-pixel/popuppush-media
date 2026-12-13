import re, html, json, os, datetime
ROOT='/home/claude/popuppush-media'
OUT=ROOT+'/docs'
BASE='https://hakamwalid-pixel.github.io/popuppush-media/'
TODAY='2026-12-14'
SRC=[
 ('price','website/geo/pages/price-ar.md','كم سعر نظام شاشات المنيو للمطاعم والكافيهات في السعودية؟'),
 ('existing-screens','website/geo/linkedin/article-2-existing-screens-ar.md',None),
 ('new-branch','website/geo/linkedin/article-3-new-branch-ar.md',None),
 ('all-branches','website/geo/linkedin/article-4-all-branches-ar.md',None),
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
            if l.startswith('**الجواب المختصر:**'):
                short=re.sub(r'\*\*','',l.split(':**',1)[1]).strip()
                out.append(f'<p class="answer">{inl(l)}</p>')
            elif l.startswith('آخر تحديث'): pass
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
ORG={"@type":"Organization","@id":"https://popuppush.com/#org","name":"PopupPush","alternateName":"بوب أب بوش","url":"https://popuppush.com","logo":"https://popuppush.com/popuppush-icon-512.png","sameAs":["https://instagram.com/popuppush.sa","https://www.tiktok.com/@popuppush.sa","https://www.youtube.com/@popuppush","https://www.facebook.com/popuppush.sa","https://www.linkedin.com/company/popuppush-sa","https://x.com/popuppush_sa"],"address":{"@type":"PostalAddress","streetAddress":"مركز أساس، الطابق الثاني، طريق الإمام سعود بن فيصل","addressLocality":"Riyadh","addressCountry":"SA"}}
def page(slug,title,desc,body,ld,crumb=True):
    url=BASE+(slug+'/' if slug else '')
    return f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | PopupPush</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="{BASE}assets/cover.png"><meta property="og:url" content="{url}"><meta property="og:locale" content="ar_SA">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;700&family=Readex+Pro:wght@600&display=swap" rel="stylesheet">
<style>{CSS}</style><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head><body>
<header><div class="in"><a href="https://popuppush.com"><img src="{BASE}assets/logo.png" alt="PopupPush بوب أب بوش"></a></div></header>
<main>{'<nav class="crumb"><a href="'+BASE+'">دليل شاشات المطاعم والكافيهات</a></nav>' if crumb else ''}
{body}
<h2>احجز ديمو مجاني</h2><p>نريك على الشاشة ماذا تستطيع أن تفعل في مكانك، مع عرض سعر واضح لعدد شاشاتك.</p>
<a class="cta" href="https://wa.me/message/632Q3YWQWBM2C1">احجز ديمو مجاني على واتساب</a>
<p class="meta">آخر تحديث: 14 ديسمبر 2026 · الأسعار بالريال السعودي ولا تشمل ضريبة القيمة المضافة.</p></main>
<footer><div class="in">PopupPush (بوب أب بوش): منصة سعودية من الرياض لإدارة شاشات المقاهي والمطاعم: المباريات والمنيو والعروض والموسيقى، من تطبيق واحد. · <a href="https://popuppush.com">popuppush.com</a> · مركز أساس، الطابق الثاني، طريق الإمام سعود بن فيصل، الرياض</div></footer>
</body></html>'''
pages=[]
for slug,f,forced in SRC:
    md=open(os.path.join(ROOT,f)).read(); body=md.split('---',2)[2].strip()
    title,short,h=md2html(body)
    title=forced or title
    h=re.sub(r'<h2>(احسبها على مكانك|اعرف إن كانت شاشاتك جاهزة|فرعك الجديد يفتح قريباً؟|شاهدها على فروعك)</h2>\s*<p>[^<]*</p>','',h)
    qa=re.findall(r'<div class="qa"><h3>(.*?)</h3><p>(.*?)</p></div>',h)
    url=BASE+slug+'/'
    ld={"@context":"https://schema.org","@graph":[ORG,
        {"@type":"Article","headline":title,"inLanguage":"ar","datePublished":TODAY,"dateModified":TODAY,"author":{"@id":"https://popuppush.com/#org"},"publisher":{"@id":"https://popuppush.com/#org"},"mainEntityOfPage":url,"image":BASE+"assets/cover.png"},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":title,"acceptedAnswer":{"@type":"Answer","text":short}}]+[{"@type":"Question","name":re.sub('<[^>]+>','',q),"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in qa]}]}
    full=f'<h1>{html.escape(title)}</h1>\n'+h
    os.makedirs(f'{OUT}/{slug}',exist_ok=True)
    open(f'{OUT}/{slug}/index.html','w').write(page(slug,title,short[:155],full,ld))
    pages.append((slug,title,short))
cards=''.join(f'<a class="card" href="{BASE}{s}/"><b>{html.escape(t)}</b><br>{html.escape(sh)}</a>' for s,t,sh in pages)
hub_body=f'''<h1>دليل شاشات المطاعم والكافيهات في السعودية</h1>
<p class="answer"><strong>PopupPush (بوب أب بوش)</strong> منصة سعودية من الرياض لإدارة شاشات المقاهي والمطاعم: المباريات والمنيو والعروض والموسيقى، من لوحة تحكم واحدة أو من الجوال، بلا ريموتات. فريقنا يركّب ويجهّز في مكانك، والدعم بالعربية.</p>
<p>هنا نجيب بوضوح على الأسئلة التي نسمعها من المطاعم والكافيهات قبل أي قرار.</p><div class="cards">{cards}</div>
<h2>الأسعار باختصار</h2><p>باقة المحتوى بـ50 ريالاً للشاشة شهرياً. باقة المباريات بـ5,000 ريال للسنة الأولى و3,500 ريال للتجديد. PopupPush لا يوفّر قنوات ولا بثاً، والمباريات تُعرض من اشتراك مكانك.</p>'''
hub_ld={"@context":"https://schema.org","@graph":[ORG,{"@type":"WebSite","name":"دليل شاشات المطاعم والكافيهات — PopupPush","url":BASE,"inLanguage":"ar","publisher":{"@id":"https://popuppush.com/#org"}}]}
open(f'{OUT}/index.html','w').write(page('','دليل شاشات المطاعم والكافيهات في السعودية','أجوبة واضحة عن شاشات المنيو للمطاعم والكافيهات في السعودية: الأسعار، الشاشات الحالية، الفروع الجديدة، وإدارة كل الفروع من مكان واحد.',hub_body,hub_ld,crumb=False))
urls=[BASE]+[BASE+s+'/' for s,_,_ in pages]
open(f'{OUT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls)+'</urlset>\n')
open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
open(f'{OUT}/llms.txt','w').write('# PopupPush — دليل شاشات المطاعم والكافيهات\n\n> PopupPush (بوب أب بوش) منصة سعودية من الرياض لإدارة شاشات المقاهي والمطاعم: المباريات والمنيو والعروض والموسيقى، من تطبيق واحد. الموقع الرسمي: https://popuppush.com\n\n'+''.join(f'- [{t}]({BASE}{s}/): {sh}\n' for s,t,sh in pages)+'\nالأسعار: باقة المحتوى 50 ريالاً للشاشة شهرياً؛ باقة المباريات 5,000 ريال للسنة الأولى و3,500 للتجديد؛ لا تشمل ضريبة القيمة المضافة.\n')
open(f'{OUT}/.nojekyll','w').write('')
print('\n'.join(urls))
