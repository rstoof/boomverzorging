import json, subprocess, sys, html, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from services_content import SERVICES, PRIVACY

ROOT = os.path.dirname(HERE)
BASE = 'https://boomverzorging.green'
TEL, TELDISP = '+31626018928', '06 26 01 89 28'
WA = 'https://wa.me/31626018928?text=Hallo%2C%20ik%20heb%20een%20vraag%20over%20een%20boom.'
KVK = '30095021'
# Cookieless analytics: put your GoatCounter site code here (https://CODE.goatcounter.com). Empty = no tracking.
GOATCOUNTER = ''
MAIL = 'janstoof@live.nl'
NAME = 'Groene Boomverzorging'
e = html.escape

def dims(img):
    out = subprocess.check_output(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', f'{ROOT}/{img}']).decode()
    w = int(out.split('pixelWidth:')[1].split()[0]); h = int(out.split('pixelHeight:')[1].split()[0])
    return w, h

def img(src, alt, lazy=True, cls=''):
    if not src: return ''
    w, h = dims(src)
    return (f'<img src="{src}" alt="{e(alt)}" width="{w}" height="{h}"' + (' loading="lazy"' if lazy else '') +
            (f' class="{cls}"' if cls else '') + '>')

NAV = [('index.html', 'Home'), ('diensten.html', 'Diensten'), ('werkgebied.html', 'Werkgebied'),
       ('about.html', 'Over ons'), ('contact.html', 'Contact')]

BUSINESS = {
    "@context": "https://schema.org",
    "@type": "HomeAndConstructionBusiness",
    "@id": BASE + "/#business",
    "name": NAME,
    "description": "Bomen snoeien, bomen rooien, stobbenfrezen en boominspectie in Abcoude, Amsterdam en Utrecht. Werkt met elektrische kettingzagen.",
    "url": BASE + "/",
    "telephone": "+31626018928",
    "email": MAIL,
    "image": BASE + "/og-image.jpg",
    "logo": BASE + "/Groene_boomverzorging.png",
    "address": {"@type": "PostalAddress", "streetAddress": "Hollandse Kade 16", "postalCode": "1391 JD",
                "addressLocality": "Abcoude", "addressCountry": "NL"},
    "geo": {"@type": "GeoCoordinates", "latitude": 52.2789207, "longitude": 4.9733262},  # OpenStreetMap, house-level match
    "areaServed": [{"@type": "City", "name": "Abcoude"}, {"@type": "City", "name": "Amsterdam"}, {"@type": "City", "name": "Utrecht"}],
    "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s['nav'], "url": f"{BASE}/{s['slug']}.html"}} for s in SERVICES],
}

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + "/" + u} for i, (n, u) in enumerate(items)]}

ANALYTICS = (f'<script data-goatcounter="https://{GOATCOUNTER}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>\n' if GOATCOUNTER else '')

def page(path, title, desc, body, active=None, ld=(), og_image='og-image.jpg'):
    url = BASE + '/' + ('' if path == 'index.html' else path)
    nav = ''.join(f'<li class="nav-item"><a href="{h}" class="nav-link{" active" if h == active else ""}"' +
                  (' aria-current="page"' if h == active else '') + f'>{t}</a></li>' for h, t in NAV)
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    svc = ''.join(f'<li><a href="{s["slug"]}.html">{e(s["nav"])}</a></li>' for s in SERVICES)
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="icon" type="image/png" sizes="512x512" href="Groene_boomverzorging.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/{og_image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="fonts/prata-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/styles.css">
{lds}</head>
<body>
<header class="header">
<nav class="nav" aria-label="Hoofdmenu"><div class="nav-container">
<a href="index.html" class="nav-logo">{NAME}</a>
<ul class="nav-menu" id="nav-menu">{nav}</ul>
<a class="nav-call" href="tel:{TEL}">Bel {TELDISP}</a>
<button class="nav-toggle" id="nav-toggle" aria-label="Menu" aria-controls="nav-menu"><span class="nav-toggle-icon"></span></button>
</div></nav>
</header>
<main>
{body}
</main>
<footer class="footer"><div class="container">
<div class="footer-grid">
<div><h2>{NAME}</h2><p>Hollandse Kade 16<br>1391 JD Abcoude<br><a href="tel:{TEL}">{TELDISP}</a><br><a href="mailto:{MAIL}">{MAIL}</a></p></div>
<div><h2>Diensten</h2><ul>{svc}</ul></div>
<div><h2>Meer</h2><ul><li><a href="werkgebied.html">Werkgebied</a></li><li><a href="about.html">Over ons</a></li><li><a href="contact.html">Contact</a></li><li><a href="privacy.html">Privacy</a></li></ul></div>
</div>
<p class="footer-bottom">&copy; 2026 {NAME}. KvK {KVK}.<br>Bereikbaar ma t/m zo. Werken doen we niet bij regen.</p>
</div></footer>
<div class="callbar"><a href="tel:{TEL}">Bel {TELDISP}</a><a href="{WA}">WhatsApp</a></div>
<script src="js/main.js"></script>
{ANALYTICS}</body>
</html>
'''

import re
def typo(h):
    parts = re.split(r'(<script.*?</script>|<[^>]+>)', h, flags=re.S)
    return ''.join(x if x.startswith('<') else re.sub(r"(?<=\w)'(?=\w)", '\u2019', x) for x in parts)

def write(path, content):
    open(f'{ROOT}/{path}', 'w').write(typo(content))

def cta(text='Bel voor een vrijblijvende prijsindicatie'):
    return (f'<div class="cta-band"><h2>{text}</h2><p>Stuur eventueel eerst een paar foto\'s van de boom per e-mail of bel direct.</p>'
            f'<a class="btn btn-solid" href="tel:{TEL}">Bel {TELDISP}</a>'
            f'<p class="sub"><a href="{WA}">Stuur een WhatsApp</a> of mail naar <a href="mailto:{MAIL}">{MAIL}</a>. Wij zijn bereikbaar van maandag t/m zondag. Werken doen we niet bij regen.</p></div>')

def hero_small(h1, p):
    return f'<section class="hero hero-small"><div class="container"><h1>{e(h1)}</h1><p>{e(p)}</p></div></section>'

# ---------- index ----------
def index_rows(tag):
    return '<ul class="index">' + ''.join(
        f'<li><a class="row" href="{s["slug"]}.html">{img(s["img"], s["alt"], cls="row-thumb")}<div><{tag} class="row-title">{e(s["nav"])}</{tag}><p>{e(s["lead"])}</p></div></a></li>'
        for s in SERVICES) + '</ul>'
cards = index_rows('h3')
index_body = f'''<section class="hero"><div class="container hero-grid"><div class="hero-text">
<h1>Boomverzorging Abcoude: bomen snoeien en kappen</h1>
<p class="lead">Wij snoeien, kappen en frezen stobben in Abcoude, Amsterdam en Utrecht. Met elektrische kettingzagen: stiller dan benzinezagen.</p>
<div class="hero-buttons"><a class="btn btn-call" href="tel:{TEL}">Bel {TELDISP}</a><a class="btn btn-outline" href="{WA}">WhatsApp</a></div>
<p class="hero-note">Maandag t/m zondag bereikbaar. Werken doen we niet bij regen.</p>
</div><figure class="hero-photo photo">{img('lifting_treetop.jpeg', 'Een kraan tilt een boomtop weg tussen de woonhuizen', lazy=False)}<figcaption>Een boomtop wordt met een kraan weggetild tussen de woonhuizen.</figcaption></figure></div></section>
<section class="section"><div class="container"><h2>Wat kunnen wij voor u doen?</h2>{cards}</div></section>
<section class="section section-soft"><div class="container"><div class="split"><div>
<h2>Stil en schoon werken</h2>
<p>Wij werken met elektrische kettingzagen en rijden in een elektrische auto. Dat scheelt lawaai voor u en uw buren.</p>
<ul class="ticks"><li>Takken gaan door de hakselaar, het afval wordt afgevoerd</li><li>U belt rechtstreeks met ons</li><li>Ook voor een kleine klus</li></ul>
<a class="btn btn-solid" href="tel:{TEL}">Bel {TELDISP}</a></div>
<div>{img('electrische_zaag_op_stam.jpeg', 'Accu-kettingzaag op een zaagstuk van een boomstam', cls='photo')}</div></div></div></section>
<section class="section"><div class="container"><h2>Zo ziet het werk eruit</h2><div class="gallery">
{img('lifting_treetop.jpeg', 'Een kraan tilt een boomtop weg tussen de woonhuizen')}
{img('mini_hakselaar.jpeg', 'Hakselaar naast een berg houtsnippers')}
{img('verwerking_takken_resten.jpg', 'Geveld boom in een tuin naast een vrachtwagen met kraan')}
</div>{cta('Een boom die aandacht nodig heeft?')}</div></section>'''
write('index.html', page('index.html', 'Boomverzorging Abcoude | Bomen snoeien en kappen',
    'Boomverzorging in Abcoude, Amsterdam en Utrecht: bomen snoeien, kappen en stobbenfrezen. Elektrische zagen, stil werk. Bel 06 26 01 89 28.',
    index_body, 'index.html', [BUSINESS, {"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": BASE + "/"}]))

# ---------- diensten ----------
rows = index_rows('h2')
d_body = f'''{hero_small('Diensten', 'Snoeien, rooien, stobben frezen en bomen laten beoordelen')}
<section class="section"><div class="container">{rows}
<div class="gap-top"><h2>Boomverzorging in het algemeen</h2>
<p>Staat uw vraag er niet bij, bijvoorbeeld een boom die kwijnt of takken die over de schutting groeien? Bel ons, dan kijken we wat er nodig is.</p></div>
{cta()}</div></section>'''
write('diensten.html', page('diensten.html', 'Diensten: snoeien, rooien, stobben frezen | Abcoude',
    'Bomen snoeien, bomen rooien, stobbenfrezen en boominspectie in Abcoude en omgeving. Bel 06 26 01 89 28 voor een prijsindicatie.',
    d_body, 'diensten.html', [BUSINESS, crumbs_ld([('Home', ''), ('Diensten', 'diensten.html')])]))

# ---------- werkgebied ----------
w_body = f'''{hero_small('Werkgebied', 'Vanuit Abcoude naar Amsterdam, Utrecht en de omgeving')}
<section class="section"><div class="container narrow">
<h2>Waar wij werken</h2>
<p>Ons adres is Hollandse Kade 16 in Abcoude. Vanaf hier werken we in Abcoude zelf, in Amsterdam en in Utrecht, en in de dorpen en wijken ertussen.</p>
<p>Ligt uw tuin net buiten dit gebied? Bel gerust, dan kijken we of het past.</p>
<h2>Wat u vooraf kunt regelen</h2>
<p>Voor het kappen van bomen is soms een omgevingsvergunning nodig, en sommige bomen zijn beschermd. De regels verschillen per gemeente. Abcoude valt onder gemeente De Ronde Venen; in Amsterdam en Utrecht gelden andere regels. Kijk bij uw eigen gemeente of laat het ons weten, dan denken we mee.</p>
<p>In het broedseizoen, grofweg half maart tot half juli, kan het zijn dat er niet gesnoeid of gekapt mag worden vanwege nestelende vogels.</p>
<h2>Onze diensten</h2>
<ul class="ticks">{''.join(f'<li><a href="{s["slug"]}.html">{e(s["nav"])}</a></li>' for s in SERVICES)}</ul>
{cta()}</div></section>'''
write('werkgebied.html', page('werkgebied.html', 'Werkgebied: Abcoude, Amsterdam en Utrecht | Groene Boomverzorging',
    'Boomverzorging in Abcoude, Amsterdam en Utrecht. Bomen snoeien, rooien en stobbenfrezen. Bel 06 26 01 89 28.',
    w_body, 'werkgebied.html', [BUSINESS, crumbs_ld([('Home', ''), ('Werkgebied', 'werkgebied.html')])]))

# ---------- about ----------
a_body = f'''{hero_small('Over ons', 'Boomverzorging vanuit Abcoude, elektrisch')}
<section class="section"><div class="container"><div class="split"><div>
<h2>Elektrisch werken</h2>
<p>{NAME} is een boomverzorgingsbedrijf aan de Hollandse Kade in Abcoude. Wij werken met elektrische kettingzagen en rijden in een elektrische auto.</p>
<p>Daarom werken we met de zaag stiller dan met een benzinezaag en storen we de buren minder.</p>
<ul class="ticks"><li>Elektrische kettingzagen</li><li>Elektrische bedrijfsauto</li><li>Hakselaars voor groot en klein werk</li><li>Takken en snoeiafval worden afgevoerd</li></ul></div>
<div>{img('electrisch_gereedschap.jpeg', 'Elektrisch gereedschap voor boomverzorging', cls='photo')}</div></div>
{cta('Vragen of een klus in gedachten?')}</div></section>'''
write('about.html', page('about.html', 'Over ons | Groene Boomverzorging Abcoude',
    'Groene Boomverzorging uit Abcoude werkt met elektrische kettingzagen en een elektrische auto. Bel 06 26 01 89 28.',
    a_body, 'about.html', [BUSINESS, crumbs_ld([('Home', ''), ('Over ons', 'about.html')])]))

# ---------- contact ----------
c_body = f'''{hero_small('Contact', 'Bel ons voor een prijsindicatie of afspraak')}
<section class="section"><div class="container narrow">
<div class="contact-grid">
<div class="contact-card"><h2>Bel ons</h2><p class="big"><a href="tel:{TEL}">{TELDISP}</a></p><p>Maandag t/m zondag bereikbaar, ook bij regen</p></div>
<div class="contact-card"><h2>WhatsApp</h2><p class="big"><a href="{WA}">06 26 01 89 28</a></p><p>Stuur een bericht of foto's</p></div>
<div class="contact-card"><h2>Mail ons</h2><p class="big"><a href="mailto:{MAIL}">{MAIL}</a></p><p>Stuur gerust foto's van de boom mee</p></div>
<div class="contact-card"><h2>Adres</h2><p>Hollandse Kade 16<br>1391 JD Abcoude</p></div>
</div>
<h2>Wat helpt bij een prijsindicatie</h2>
<ul class="ticks"><li>Wat u met de boom wilt: snoeien, rooien of een stob frezen</li><li>Een of twee foto's van de hele boom</li><li>Uw adres of in elk geval de plaats</li><li>Of er een tuinpoort of smalle doorgang is</li></ul>
<p>Wij nemen daarna contact op en spreken zo nodig een moment af om ter plekke te kijken.</p>
<p><a class="btn btn-solid" href="tel:{TEL}">Bel {TELDISP}</a></p>
</div></section>'''
write('contact.html', page('contact.html', 'Contact en offerte | Groene Boomverzorging Abcoude',
    'Bel 06 26 01 89 28 of mail janstoof@live.nl voor een prijsindicatie voor bomen snoeien of rooien in Abcoude, Amsterdam of Utrecht.',
    c_body, 'contact.html', [BUSINESS, crumbs_ld([('Home', ''), ('Contact', 'contact.html')])]))

# ---------- privacy ----------
PRIV = [(h, ps) for h, ps in PRIVACY['sections']]
if GOATCOUNTER:
    PRIV[0] = ('Op deze website', ['Deze website heeft geen formulieren en gebruikt geen cookies. Wij meten bezoek met GoatCounter, een privacyvriendelijke dienst zonder cookies. Het telt bezoeken en klikken op de bel-, WhatsApp- en mailknoppen, zonder u te volgen over andere websites en zonder persoonlijk profiel.', 'Er worden geen andere lettertypen, scripts of afbeeldingen van derden geladen.'])
p_secs = ''.join(f'<h2>{e(h)}</h2>' + ''.join(f'<p>{e(t)}</p>' for t in ps) for h, ps in PRIV)
write('privacy.html', page('privacy.html', PRIVACY['title'], PRIVACY['desc'],
    hero_small('Privacy', '') .replace('<p></p>', '') + f'<section class="section"><div class="container narrow">{p_secs}</div></section>', None,
    [crumbs_ld([('Home', ''), ('Privacy', 'privacy.html')])]))

# ---------- service pages ----------
for s in SERVICES:
    secs = ''.join(f'<h2>{e(h)}</h2>' + ''.join(f'<p>{e(t)}</p>' for t in ps) for h, ps in s['sections'])
    bh, bl = s.get('bullets') or ('', [])
    bullets = (f'<h2>{e(bh)}</h2><ul class="ticks">' + ''.join(f'<li>{e(b)}</li>' for b in bl) + '</ul>') if bl else ''
    faq = '<h2>Veelgestelde vragen</h2><div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in s['faq']) + '</div>'
    body = f'''{hero_small(s['h1'], s['lead'])}
<section class="section"><div class="container narrow">
<p class="crumbs"><a href="index.html">Home</a> / <a href="diensten.html">Diensten</a> / {e(s['nav'])}</p>
{img(s['img'], s['alt'], lazy=False, cls='photo')}
{secs}{bullets}{faq}{cta()}
</div></section>'''
    service_ld = {"@context": "https://schema.org", "@type": "Service", "name": s['nav'], "serviceType": s['nav'],
                  "description": s['desc'], "url": f"{BASE}/{s['slug']}.html", "provider": {"@id": BASE + "/#business"},
                  "areaServed": [{"@type": "City", "name": c} for c in ('Abcoude', 'Amsterdam', 'Utrecht')]}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s['faq']]}
    write(f"{s['slug']}.html", page(f"{s['slug']}.html", s['title'], s['desc'], body, 'diensten.html',
        [BUSINESS, service_ld, faq_ld, crumbs_ld([('Home', ''), ('Diensten', 'diensten.html'), (s['nav'], s['slug'] + '.html')])]))
# ---------- 404 ----------
nf = page('404.html', 'Pagina niet gevonden | Groene Boomverzorging', 'Deze pagina bestaat niet. Bel 06 26 01 89 28 of ga naar de diensten.',
    hero_small('Pagina niet gevonden', 'Deze pagina bestaat niet (meer).') + f'<section class="section"><div class="container narrow"><p>Zoekt u boomverzorging in Abcoude? Bekijk onze <a href="diensten.html">diensten</a> of bel direct.</p><p><a class="btn btn-solid" href="tel:{TEL}">Bel {TELDISP}</a></p></div></section>')
nf = nf.replace('<link rel="canonical" href="https://boomverzorging.green/404.html">', '<base href="/">\n<meta name="robots" content="noindex">')
write('404.html', nf)
# ---------- redirects for old WordPress URLs (trailing-slash paths) ----------
for old, new in [('diensten', 'diensten.html'), ('contact', 'contact.html')]:
    os.makedirs(f'{ROOT}/{old}', exist_ok=True)
    open(f'{ROOT}/{old}/index.html', 'w').write(
        f'<!DOCTYPE html>\n<html lang="nl"><head><meta charset="UTF-8"><title>Doorverwijzing | {NAME}</title>\n'
        f'<link rel="canonical" href="{BASE}/{new}">\n<meta http-equiv="refresh" content="0; url=/{new}">\n'
        f'<meta name="robots" content="noindex"></head>\n<body><p>Deze pagina is verplaatst naar <a href="/{new}">{BASE}/{new}</a>.</p></body></html>\n')
print('ok')
