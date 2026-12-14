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
    ('ZZPersHub',('Gratis voor zzp’ers','Free for freelancers'),
     ('Voor wie na een werkdag nog een factuur moet versturen. Maak je factuur, houd je uitgaven bij en zie welke betalingen nog openstaan.',
      'For anyone who still has an invoice to send after work. Create it, track your expenses and see what you’re still owed.'),
     'https://zzpershub.nl/',('Naar ZZPersHub ↗','Open ZZPersHub ↗')),
    ('DutchFlow',('Gratis · in ontwikkeling','Free · in development'),
     ('Nederlands voor gewone situaties: een afspraak verzetten, een brief van de gemeente lezen of iets uitleggen op je werk. Je oefent op je eigen niveau, met uitleg in het Arabisch.',
      'Dutch for everyday situations: rescheduling an appointment, reading a council letter or explaining something at work. Practise at your level, with explanations in Arabic.'),
     None,('Publicatie volgt','Link not available yet')),
)
SHOP = (
    ('BerlaRose',('Winkel in voorbereiding','Shop in preparation'),
     ('Onze aparte webwinkel voor sieraden en accessoires. We bereiden de eerste collectie en de lancering in Nederland voor.',
      'Our separate jewellery and accessories shop. We’re preparing the first collection and launch in the Netherlands.'),
     'https://berlarose.com/',('Bekijk BerlaRose ↗','View BerlaRose ↗')),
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

def studio(l):
    head = tr(l,'Waarom we onze tools gratis maken','Why we make our tools free')
    copy = tr(l,
        'Wie net voor zichzelf begint of Nederlands leert, heeft al genoeg uit te zoeken. Daarom bouwen we software die je meteen kunt proberen. Voor een losse factuur, offerte of btw-berekening heb je zelfs geen account nodig. Wat we verder bouwen, begint bij wat gebruikers in hun werk of lessen tegenkomen.',
        'Starting out as a freelancer or learning Dutch already takes enough work. We build software you can try straight away. You don’t even need an account to make a one-off invoice or quote, or to calculate VAT. What we build next starts with the problems people run into at work or in class.')
    return f'<section class="shell note" aria-label="{head}"><div><p class="label">MHM IT</p><h2>{head}</h2><p>{copy}</p></div>{link(pth("about",l),NAMES["about"][l]+" ↗","under")}</section>'

def home(l):
    h = tr(l,'Iets opbouwen <em>in Nederland.</em>','Building something <em>in the Netherlands.</em>')
    lead = tr(l,'MHM IT is een softwarestudio in Alkmaar. We bouwen onze eigen producten: gratis boekhoudsoftware voor zelfstandigen en een gratis leerplatform voor mensen die Nederlands willen leren.','MHM IT is a software studio in Alkmaar. We build our own products: free bookkeeping software for freelancers and a free platform for people learning Dutch.')
    thumb=THUMB.replace('Berekenen · organiseren · oefenen',tr(l,'Vanuit Alkmaar, voor Nederland','Built in Alkmaar, for the Netherlands'))
    out=f'<section class="shell hero-mhm"><div><p class="label">{tr(l,"Softwarestudio · Alkmaar","Software studio · Alkmaar")}</p><h1>{h}</h1><p class="lede">{lead}</p><div class="actions">{link("#projecten",tr(l,"Bekijk wat we bouwen","See what we build"),"cta")}{link(pth("about",l),NAMES["about"][l]+" ↗","under")}</div></div>{thumb}</section>'
    out+=f'<section class="shell section-mhm" id="projecten">{section_heading(l,"01 / MHM IT",tr(l,"Onze software","Our software"))}{rows(l,PROJECTS)}</section>'
    out+=studio(l)
    out+=f'<section class="shell section-mhm">{section_heading(l,"02 / MHM IT",tr(l,"Een klus snel regelen","Take care of a quick task"),tr(l,"De losse tools kun je ook zonder account gebruiken.","These standalone tools work without an account."))}{tool_rows(l)}</section>'
    out+=f'<section class="shell section-mhm">{section_heading(l,"03 / MHM IT",tr(l,"Ook van MHM IT","Also from MHM IT"))}{rows(l,SHOP)}</section>'
    return 'MHM IT',lead,out+contact_note(l)

ABOUT = (
    '<p>MHM IT is een softwarestudio in Alkmaar die eigen digitale producten bouwt. Met ZZPersHub helpen we zelfstandigen hun administratie bij te houden. Met DutchFlow oefenen nieuwkomers Nederlands aan de hand van situaties die ze buiten de les tegenkomen.</p><h2>Waarom deze twee projecten?</h2><p>We richten ons op mensen die iets nieuws opbouwen in Nederland. Voor de één begint dat met de eerste factuur. Voor de ander met een gesprek op het werk of een brief die thuis op de mat valt.</p><h2>Hoe we verder bouwen</h2><p>De software en lessen houden we gratis toegankelijk. We willen van gebruikers horen waar ze vastlopen, bijvoorbeeld wanneer een instelling onduidelijk is of wanneer een les nog niet helpt bij een echt gesprek. Die feedback bepaalt wat we als volgende verbeteren.</p>',
    '<p>MHM IT is a software studio in Alkmaar that builds its own digital products. ZZPersHub helps freelancers keep track of their accounts. DutchFlow helps newcomers practise Dutch through situations they meet outside the classroom.</p><h2>Why these two projects?</h2><p>We work for people building something new in the Netherlands. For some it starts with their first invoice. For others it starts with a conversation at work or a letter that lands on the doormat.</p><h2>How we decide what to build next</h2><p>We keep the software and lessons free to use. We want to know when a setting is unclear or a lesson hasn’t prepared someone for a real conversation. That feedback tells us what to improve next.</p>',
)
COPY = {
'about': (('Over de studio achter de software.','Meet the studio behind the software.'),('Een softwarestudio in Alkmaar, met eigen producten voor ondernemers en taalleerders.','A software studio in Alkmaar building its own products for entrepreneurs and language learners.'), ABOUT),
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
        detail=rows(l,PROJECTS)+section_heading(l,'02 / MHM IT',tr(l,'In voorbereiding','In the works'))+rows(l,ROADMAP)+section_heading(l,'03 / MHM IT',tr(l,'Ook van MHM IT','Also from MHM IT'))+rows(l,SHOP)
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
