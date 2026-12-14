"""Generate the public brochure pages; tools are standalone HTML."""
from html import escape
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    'home': ('/', '/index-en.html'), 'products': ('/products-nl.html','/products.html'),
    'about': ('/about-nl.html','/about.html'), 'services': ('/services-nl.html','/services.html'),
    'contact': ('/contact-nl.html','/contact.html'), 'portfolio': ('/portfolio.html','/portfolio-en.html'),
    'pricing': ('/pricing.html','/pricing-en.html'), 'tools': ('/free-tools/','/free-tools/en.html'),
    'privacy': ('/privacy-nl.html','/privacy-policy.html'), 'cookies': ('/cookies-nl.html','/cookie-policy.html'),
    'tech': ('/about-the-tech/','/about-the-tech/en.html'),
}
NAMES = {
    'home': ('Home','Home'), 'products': ('Projecten','Projects'), 'about': ('Over MHM IT','About MHM IT'),
    'services': ('Diensten','Services'), 'contact': ('Contact','Contact'), 'portfolio': ('Portfolio','Portfolio'),
    'pricing': ('Samenwerken','Working together'), 'tools': ('Gratis tools','Free tools'),
    'privacy': ('Privacy','Privacy'), 'cookies': ('Cookies','Cookies'), 'tech': ('Techniek','Technology'),
}
M = '<svg aria-hidden="true" viewBox="0 0 40 40"><path d="M3 32V8l10 12 7-9 7 9L37 8v24M13 32v-7m14 7v-7" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="square" stroke-linejoin="round"/></svg>'

def tr(l, nl, en):
    return (nl, en)[l]

def pth(key, l):
    return PAGES[key][l]

def link(href, label, cls='', extra=''):
    arrow = ''
    if label.endswith(' ↗'):
        label = label[:-2]
        arrow = '<svg class="link-arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M5 4h7v7" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
    return f'<a href="{escape(href, quote=True)}" class="{cls}"{extra}>{escape(label)}{arrow}</a>'

def header(l, key, swap=None):
    nav = ''.join(link(pth(k,l), NAMES[k][l], extra=' aria-current="page"' if k == key else '') for k in ('products','tools','contact'))
    return f'''<a href="#main" class="skip">{tr(l,"Naar inhoud","Skip to content")}</a><header class="mhm-head">
    <div class="shell head-row"><a href="{pth('home',l)}" class="mhm-brand"><span class="mhm-mark">{M}</span>MHM IT</a>
    <nav class="mhm-nav" aria-label="{tr(l,'Hoofdnavigatie','Main navigation')}">{nav}{link(swap or pth(key,1-l),tr(l,"EN","NL"),"lang",tr(l,' lang="en" aria-label="English"',' lang="nl" aria-label="Nederlands"'))}</nav></div></header>'''

def footer(l):
    return f'''<footer class="mhm-foot"><div class="shell foot-row"><p>MHM IT · Alkmaar</p><nav class="foot-links" aria-label="{tr(l,'Voettekst','Footer')}">
    {''.join(link(pth(k,l),NAMES[k][l]) for k in ('about','services','privacy','cookies'))}</nav></div></footer>'''

def document(l,key,title,desc,body, legacy=False, route=None, scripts='',swap=None,head_extra=''):
    route=route or pth(key,l)
    alt=swap or pth(key,1-l)
    legacy_head='<link rel="stylesheet" href="/assets/css/styles.css">' if legacy else ''
    legacy_tail='<link rel="stylesheet" href="/assets/css/tool-light.css">' if legacy else ''
    if swap==route:
        langs=f'<link rel="alternate" hreflang="nl" href="https://mhmit.nl{route}">'
    else:
        langs=f'<link rel="alternate" hreflang="{tr(l,"nl","en")}" href="https://mhmit.nl{route}"><link rel="alternate" hreflang="{tr(l,"en","nl")}" href="https://mhmit.nl{alt}">'
    title = escape(title)
    desc = escape(desc, quote=True)
    return f'''<!doctype html>
<html lang="{tr(l,'nl','en')}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · MHM IT</title><meta name="description" content="{desc}"><meta name="theme-color" content="#f8f7f3">
<link rel="canonical" href="https://mhmit.nl{route}">{langs}
<meta property="og:type" content="website"><meta property="og:title" content="{title} · MHM IT"><meta property="og:description" content="{desc}">
<link rel="icon" href="/assets/images/mhm-mark.svg" type="image/svg+xml">
{legacy_head}<link rel="stylesheet" href="/assets/css/mhm.css">{legacy_tail}{head_extra}
</head><body class="mhm{' mhm-tool' if legacy else ''}">{header(l,key,None if swap==route else swap)}
<main id="main">{body}</main>{footer(l)}{scripts}</body></html>
'''

PROJECTS = (
    ('ZZPersHub',('Gratis','Free'),('Facturen maken en je administratie bijhouden als zelfstandig ondernemer.','Create invoices and keep track of your books as a freelancer.'),'https://zzpershub.nl/',('Naar ZZPersHub ↗','Open ZZPersHub ↗')),
    ('DutchFlow',('Gratis leerplatform','Free learning platform'),('Nederlands oefenen met lessen, oefeningen en een toets om je niveau te bepalen.','Practise Dutch with lessons, exercises and a placement test.'),None,('In ontwikkeling','In development')),
    ('BerlaRose',('Winkel in voorbereiding','Shop in preparation'),('Een aparte webwinkel voor sieraden en accessoires, met Nederland als eerste markt.','A separate jewellery and accessories shop, starting in the Netherlands.'),'https://berlarose.com/',('Bekijk BerlaRose ↗','View BerlaRose ↗')),
)
TOOLS = (
    ('Factuur maken','Create an invoice','Maak en print een factuur, zonder account.','Create and print an invoice without an account.','/free-tools/factuur-generator/'),
    ('Offerte maken','Create a quote','Maak een offerte en voeg eenvoudig regels toe.','Create a quote and add line items as needed.','/free-tools/offerte-generator/'),
    ('Btw berekenen','Calculate VAT','Zie het bedrag inclusief en exclusief btw naast elkaar.','See the amount with and without VAT side by side.','/free-tools/btw-calculator/'),
)
ROADMAP = (
    ('ZZP Business Toolkit',('In voorbereiding','In preparation'),('Nederlandse sjablonen voor offertes, facturen en administratie.','Dutch templates for quotes, invoices and bookkeeping.'),None,('Nog niet gepubliceerd','Not yet published')),
    ('Smart Rooster',('Prototype','Prototype'),('Een weekrooster maken op basis van de beschikbaarheid van een klein team.','Build a weekly rota around the availability of a small team.'),None,('Geen publieke versie','No public release')),
)
THUMB = '''<figure class="edition" aria-hidden="true">
<svg viewBox="0 0 420 258" fill="none" xmlns="http://www.w3.org/2000/svg">
<defs><pattern id="grid" width="21" height="21" patternUnits="userSpaceOnUse"><path d="M21 0H0V21" stroke="#c6d0f0" stroke-width="1"/></pattern></defs>
<path fill="url(#grid)" d="M0 0H420V252H0z"/>
<path stroke="#233fbc" stroke-width="3" d="M190 125h61m-61 0h28V61h33m-61 64h28v64h33"/>
<rect x="22" y="71" width="169" height="108" rx="1" fill="#fafbff" stroke="#233fbc" stroke-width="2"/>
<path d="M22 100h169M40 118h43m-43 15h83m-83 15h60" stroke="#233fbc" stroke-width="2"/>
<path d="M38 85h4m6 0h4m6 0h4" stroke="#233fbc" stroke-width="3"/>
<path d="M133 146h40v15h-40z" fill="#233fbc"/>
<path d="M251 44h135v35H251zm0 64h135v35H251zm0 64h135v35H251z" fill="#f7f8ff" stroke="#233fbc" stroke-width="2"/>
<g fill="#233fbc"><path d="M266 54h14v14h-14zm0 64h14v14h-14zm0 64h14v14h-14z"/></g>
<path d="M294 61h75m-75 64h61m-61 64h67" stroke="#233fbc" stroke-width="2"/>
</svg><figcaption><span>Berekenen · organiseren · oefenen</span><span>MHM IT / 01</span></figcaption></figure>'''

def section_heading(l,label,h,desc=''):
    return f'<div class="sect-head"><div><p class="label">{label}</p><h2>{h}</h2></div>{f"<p>{desc}</p>" if desc else ""}</div>'

def rows(l,data):
    entries=[]
    for i,(name,status,desc,url,cta) in enumerate(data,1):
        action=link(url,cta[l]) if url else f'<span>{cta[l]}</span>'
        entries.append(f'<article class="mhm-item"><span class="seq" aria-hidden="true">{i:02}.</span><h3>{name}</h3><p>{desc[l]}</p><div class="item-tail"><span class="state">{status[l]}</span>{action}</div></article>')
    return '<div class="item-list">'+''.join(entries)+'</div>'

def tool_rows(l):
    return rows(l, [(tr(l,n,e),('Geen account','No account'),(dn,de),url,('Open tool ↗','Open tool (NL) ↗')) for n,e,dn,de,url in TOOLS])

def intro(l, k, title, lead):
    return f'<div class="shell intro"><p class="label">{NAMES[k][l]}</p><h1>{title}</h1><p class="lede">{lead}</p></div>'

def contact_note(l):
    return f'<div class="shell note"><div><h2>{tr(l,"Wat zou jou tijd besparen?","What would save you time?")}</h2><p>{tr(l,"Gebruik je een van onze tools? Vertel ons wat je mist of waar je vastloopt.","Using one of our tools? Tell us what is missing or where you get stuck.")}</p></div>{link(pth("contact",l),tr(l,"Schrijf ons ↗","Get in touch ↗"),"under")}</div>'

def home(l):
    h = tr(l,'Een factuur maken. <em>Nederlands leren.</em>','Make an invoice. <em>Learn Dutch.</em>')
    lead = tr(l,'Maak een factuur, oefen je Nederlands of regel iets voor je bedrijf. MHM IT bouwt praktische producten voor ondernemers en lerenden in Nederland.','Make an invoice, practise Dutch or handle a task for your business. MHM IT builds practical products for entrepreneurs and learners in the Netherlands.')
    thumb=THUMB if l==0 else THUMB.replace('Berekenen · organiseren · oefenen','Calculate · organise · practise')
    out=f'<section class="shell hero-mhm"><div><p class="label">MHM IT / Alkmaar</p><h1>{h}</h1><p class="lede">{lead}</p><div class="actions">{link("#projecten",tr(l,"Bekijk de projecten","Explore the projects"),"cta")}{link(pth("tools",l),NAMES["tools"][l]+" ↗","under")}</div></div>{thumb}</section>'
    out+=f'<section class="shell section-mhm" id="projecten">{section_heading(l,"01 / MHM IT",tr(l,"Onze projecten","Our projects"),tr(l,"Van dagelijkse administratie tot leren en winkelen.","From everyday admin to learning and shopping."))}{rows(l,PROJECTS)}</section>'
    out+=f'<section class="shell section-mhm">{section_heading(l,"02 / MHM IT",tr(l,"Direct aan de slag","Use a free tool now"))}{tool_rows(l)}</section>'
    return 'MHM IT',lead,out+contact_note(l)

ABOUT = (
    '<p>MHM IT bouwt en beheert digitale producten vanuit Alkmaar. Onze eerste gebruikers zijn zelfstandigen, kleine bedrijven en mensen die Nederlands leren.</p><h2>Hoe we werken</h2><p>We beginnen met één taak die tot nu toe te veel tijd kost. Daarna kijken we waar mensen terugkomen, wat onduidelijk blijft en wat we kunnen schrappen.</p>',
    '<p>MHM IT builds and maintains digital products from Alkmaar. We start with freelancers, small businesses and people learning Dutch.</p><h2>How we work</h2><p>We start with one task that takes too much time. Then we look at where people come back, what still confuses them and what we can remove.</p>',
)
COPY = {
'about': (('Een kleine studio met eigen producten.','A small studio with its own products.'),('Software voor werk en leren in Nederland.','Software for working and learning in the Netherlands.'), ABOUT),
'services': (('Software voor terugkerend werk.','Software for recurring work.'),('We bouwen vooral eigen producten. Voor een concrete vraag werken we ook samen.','We focus on our own products and also collaborate on well-defined problems.'),(
    '<h2>Websites en tools</h2><p>Van een openbare rekentool tot een webwinkel. We spreken vooraf af voor wie het is en wat de eerste versie moet kunnen.</p><h2>Administratie en processen</h2><p>We helpen om handmatige stappen terug te brengen, bijvoorbeeld bij offertes, bestellingen of planningen.</p>',
    '<h2>Websites and tools</h2><p>From a public calculator to an online shop. We agree up front who it serves and what the first version must do.</p><h2>Admin and workflows</h2><p>We help reduce manual steps, for example when preparing quotes, handling orders or planning shifts.</p>')),
'contact': (('Vertel ons wat je nodig hebt.','Tell us what you need.'),('Een vraag over een product, een fout gevonden of een idee voor samenwerking?','A product question, a bug or an idea for working together?'),(
    '<p>Mail naar <a href="mailto:info@mhmit.nl">info@mhmit.nl</a>. Vermeld de naam van het project en wat je probeerde te doen. Stuur geen wachtwoorden of gevoelige documenten mee.</p>',
    '<p>Email <a href="mailto:info@mhmit.nl">info@mhmit.nl</a>. Include the project name and what you were trying to do. Please do not send passwords or sensitive documents.</p>')),
'pricing': (('Gratis waar het kan.','Free where it can be.'),('De openbare tools zijn gratis te gebruiken. Voor maatwerk maken we vooraf een afspraak.','Our public tools are free to use. We agree the scope and price of bespoke work up front.'),(
    '<h2>Gratis tools</h2><p>Open een tool en ga aan de slag. Daar heb je geen account voor nodig.</p><h2>Maatwerk</h2><p>Heb je een concrete vraag voor je organisatie? Vertel wat er nu gebeurt en wat er moet veranderen. Dan bespreken we of we kunnen helpen.</p>',
    '<h2>Free tools</h2><p>Open a tool and get started. No account is needed.</p><h2>Bespoke work</h2><p>Have a specific task for your organisation? Tell us how it works now and what needs to change. Then we can discuss whether we can help.</p>')),
'privacy': (('Privacy op mhmit.nl','Privacy on mhmit.nl'),('Deze pagina gaat over de website van MHM IT.','This page concerns the MHM IT website.'),(
    '<h2>Contact</h2><p>Als je ons mailt, gebruiken we je bericht, afzender en contactgegevens om te reageren. Stuur geen gegevens mee die we niet nodig hebben.</p><h2>Tools en externe websites</h2><p>Onze factuur-, offerte- en btw-tools werken in de browser. Enkele functies bewaren invoer in je browser. Websites waarnaar we linken kunnen een eigen privacybeleid hebben.</p><h2>Vragen over je gegevens</h2><p>Voor vragen of verzoeken over inzage, correctie of verwijdering kun je mailen naar <a href="mailto:info@mhmit.nl">info@mhmit.nl</a>.</p>',
    '<h2>Contact</h2><p>If you email us, we use the message, sender and contact information to respond. Please leave out information we do not need.</p><h2>Tools and external websites</h2><p>Our invoice, quote and VAT tools work in your browser. Some features store entries in your browser. Linked websites may have their own privacy policies.</p><h2>Questions about your data</h2><p>For questions or requests about access, correction or deletion, email <a href="mailto:info@mhmit.nl">info@mhmit.nl</a>.</p>')),
'cookies': (('Cookies en lokale opslag','Cookies and local storage'),('Wat de website in je browser bewaart.','What the website stores in your browser.'),(
    '<p>Deze website plaatst zelf geen advertentie- of analysecookies. De tools kunnen invoer lokaal bewaren zodat je verder kunt waar je gebleven was. Wis de sitegegevens in je browser als je die invoer wilt verwijderen.</p><p>De factuur- en offertemaker laden bibliotheken voor PDF-export via een externe server. Andere sites en producten kunnen eigen instellingen en voorwaarden hebben.</p>',
    '<p>This website does not set advertising or analytics cookies itself. The tools can store entries locally so you can pick up where you left off. Clear site data in your browser if you want to delete that information.</p><p>The invoice and quote tools load PDF export libraries from an external server. Other sites and products may have separate settings and terms.</p>')),
'tech': (('Eenvoudig waar het kan.','Keep it simple where possible.'),('Deze site is statisch. De tools draaien in je browser.','This site is static. Its tools run in your browser.'),(
    '<p>De website heeft geen account of centrale database nodig. De reken- en documenttools worden los van de producten onderhouden. Zo blijft de site bruikbaar als een afzonderlijk product wijzigt.</p>',
    '<p>This website does not need an account or a central database. Its calculators and document tools are maintained separately from the other products, so a change in one product does not take this site with it.</p>')),
}

def listing(l,k):
    if k=='tools':
        h,desc=tr(l,('Drie gratis tools.','Maak een factuur of offerte, of reken btw uit. Geen account nodig.'),('Three free tools.','Make an invoice or a quote, or calculate VAT. No account needed. The tools themselves are in Dutch.'))
        detail=tool_rows(l)
    else:
        h,desc=tr(l,('Wat we bouwen.','Producten voor werk, leren en winkelen. We geven aan wat al beschikbaar is en wat nog wordt getest.'),('What we build.','Products for work, learning and shopping. See what is available and what is still being tested.'))
        detail=rows(l,PROJECTS)+section_heading(l,'02 / MHM IT',tr(l,'In voorbereiding','In the works'))+rows(l,ROADMAP)
        detail=detail.replace('</div><div class="sect-head">','</div><div class="sect-head" style="margin-top:3rem">')
    return h,desc,intro(l,k,h,desc)+f'<section class="shell section-mhm" aria-label="{NAMES[k][l]}">{detail}</section>'

def gather(l,k):
    if k=='home':return home(l)
    if k in ('products','portfolio','tools'):return listing(l,k)
    titles,descs,paragraphs=COPY[k]
    return titles[l],descs[l],intro(l,k,titles[l],descs[l])+'<div class="shell"><div class="copy">'+paragraphs[l]+'</div></div>'

def file_for(route):
    return ROOT / (route.lstrip('/') + ('index.html' if route.endswith('/') else ''))

def build():
    for k in PAGES:
        for l in (0,1):
            title,desc,body=gather(l,k)
            f=file_for(pth(k,l))
            f.parent.mkdir(parents=True,exist_ok=True)
            f.write_text(document(l,k,NAMES[k][l] if k=='home' else title,desc,body),encoding='utf-8')
    ns='http://www.sitemaps.org/schemas/sitemap/0.9'
    em=ET.Element('urlset',xmlns=ns)
    routes={p for pp in PAGES.values() for p in pp}
    routes.update(t[-1] for t in TOOLS)
    for route in sorted(routes):
        ET.SubElement(ET.SubElement(em,'url'),'loc').text='https://mhmit.nl'+route
    ET.indent(em, space='  ')
    ET.ElementTree(em).write(ROOT/'sitemap.xml',encoding='utf-8',xml_declaration=True)

if __name__=='__main__':build()
