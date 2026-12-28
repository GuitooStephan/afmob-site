#!/usr/bin/env python3
"""AFMOB site builder — writes every page in French (/) and English (/en/).

HOW TO USE
  python3 tools/build.py            → rebuilds the pages in this repo
  PREVIEW=1 python3 tools/build.py /some/folder
                                    → preview copy (links point to .../index.html)

HOW TO EDIT TEXT
  Every piece of text is written as L('French', 'English').
  Change both sides, run the script, commit. Never edit the generated
  index.html files by hand: the next build would overwrite them.
"""
import os, sys, html, re
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else ROOT
PREVIEW = os.environ.get('PREVIEW') == '1'
SITE = 'https://africanfashionmob.com'
E = html.escape

LANG = 'fr'                       # set by the build loop at the bottom
def L(fr, en):                    # pick the text for the language being built
    return fr if LANG == 'fr' else en
def q(text):                      # quotation marks: « … » in French, “…” in English
    return L(f'« {text} »', f'“{text}”')

# ---------------------------------------------------------------- links
# mailto helpers (kept as fallback; all 2027 applications now go through the Tally forms below)
def mail(address, subject_fr, subject_en):
    return f'mailto:{address}?subject={quote(L(subject_fr, subject_en))}'
def MAIL_EXPO():     return mail('mode@africanfashionmob.com', 'Exposer au Pop-Up AFMOB', 'Exhibit at the AFMOB Pop-Up')
def MAIL_DEFILE():   return mail('mode@africanfashionmob.com', 'Candidature Runway Night', 'Runway Night application')
VOLUNTEER_FORM = 'https://tally.so/r/8NKVyk'  # Tally « Bénévoles 2027 » (opened 9 Dec 2026)
def MAIL_BENEVOLE(): return VOLUNTEER_FORM
MEDIA_FORM = 'https://tally.so/r/EqXVMB'  # Tally « Médias & Créateurs 2027 » (opened 10 Dec 2026)
RUNWAY_FORM = 'https://tally.so/r/1WlZzg'  # Tally « Équipe défilé 2027 » (opened 10 Dec 2026)
PARTNER_FORM = 'https://tally.so/r/0VxzdQ'   # Tally « Devenir partenaire 2027 » (opened 9 Dec 2026)
DESIGNER_FORM = 'https://tally.so/r/VpZRxg'  # Tally « Créateurs 2027 » (Pop-Up + Runway Night, opened 18 Dec 2026)
ARTIST_FORM = 'https://tally.so/r/xVQdvr'    # Tally « Artistes 2027 » (performers + exhibiting artists, opened 18 Dec 2026)
CASTING_FORM = 'https://tally.so/r/5XzMVM'   # Tally « Casting Mannequins & Modèles 2027 » (opened 18 Dec 2026)
NEWSLETTER_FORM = 'https://509df1a6.sibforms.com/serve/MUIFAAVsTYvmPYgLJPaN4QXuqVG3jEkPSlis9R-DJ7xsonorl9TqHTiU4CdlVuFy-fYMjP7zpjIfkH-UpqtA0U3I2-JKDX2lFnbVxCzZ0r6MSsjaqUGA73kZamBdEyMWmRaIYmYY5jhrq5fvApEWCULFZMX4HFqmDpv10tIl28OxcSKMuctXrfh3Xk8x2IQDmlcpdSFWFb5AneoWaA=='  # Brevo sign-up form « Actualites AFMOB » (French only, double opt-in, opened 28 Dec 2026)
def MAIL_PARTNER():  return PARTNER_FORM
IG = 'https://www.instagram.com/african.fashion.mob'
TT = 'https://www.tiktok.com/@african.fashion.m'
WA = 'https://wa.me/33605594956'
PICTIME = 'https://afmob.pic-time.com/client/afmob-tissage-dafrique/gallery'

PAGES = [('home', ''), ('about', 'about'), ('experience', 'experience'), ('popup', 'pop-up'),
         ('galerie', 'galerie'), ('contact', 'contact'), ('official', 'official')]
FOLDER = dict(PAGES)
LABEL = {'home': ('Accueil', 'Home'), 'about': ("L'AFMOB", "L'AFMOB"), 'experience': ('Experience', 'Experience'),
         'popup': ('Pop-Up', 'Pop-Up'), 'galerie': ('Galerie', 'Galerie'), 'contact': ('Contact', 'Contact'),
         'official': ('Infos officielles', 'Official info')}
NAV = ['about', 'experience', 'popup', 'galerie', 'contact']

TISSAGES = 'img/editions/2026-tissages-d-afrique/'
ARCHIVE = 'img/editions/2025-archives/'
POPUP = 'img/popup/2026-lounge-edition/'

# ---------------------------------------------------------------- paths
# French pages live at /about/, English pages at /en/about/.
# Page links stay inside the current language; assets are shared at /assets/.
def page_up(cur): return '../' if FOLDER[cur] else ''                     # up to the language's home
def root_up(cur): return page_up(cur) + ('../' if LANG == 'en' else '')   # up to the site root

def finish(u):
    if PREVIEW: return u + 'index.html'
    return u or './'

def url(cur, key, anchor=''):
    f = FOLDER[key]
    return finish(page_up(cur) + (f + '/' if f else '')) + anchor

def other_lang_url(cur):          # same page in the other language
    f = FOLDER[cur]
    return finish(root_up(cur) + ('en/' if LANG == 'fr' else '') + (f + '/' if f else ''))

def canonical(cur, lang):
    f = FOLDER[cur]
    return SITE + ('/en' if lang == 'en' else '') + '/' + (f + '/' if f else '')

def asset(cur, p): return root_up(cur) + 'assets/' + p

def ext(href):  # external link attributes (not for mailto)
    return '' if href.startswith('mailto:') else ' target="_blank" rel="noopener"'

def img(cur, src, alt, eager=False, sizes='(max-width: 820px) 100vw, 50vw'):
    """Responsive <img>: src is the base path without -800/-1600.jpg"""
    a = asset(cur, src)
    lazy = '' if eager else ' loading="lazy" decoding="async"'
    return (f'<img src="{a}-1600.jpg" srcset="{a}-800.jpg 800w, {a}-1600.jpg 1600w" '
            f'sizes="{sizes}" alt="{E(alt)}"{lazy}>')

def photo(cur, src, alt, cls='', sizes='(max-width: 820px) 100vw, 50vw'):
    classes = ' '.join(['ph', 'bw'] + cls.split())
    return f'<div class="{classes}">{img(cur, src, alt, sizes=sizes)}</div>'

def video(cur, name, cls='', eager=False):
    return (f'<video class="{cls}" data-auto muted loop playsinline preload="{"auto" if eager else "none"}" '
            f'poster="{asset(cur, f"video/{name}-poster.jpg")}" aria-hidden="true">'
            f'<source src="{asset(cur, f"video/{name}.mp4")}" type="video/mp4"></video>')

def tickets(cur):  # billetterie not open yet → next-edition block
    return url(cur, 'experience', '#prochaine')

def indent(text, n):
    pad = ' ' * n
    return '\n'.join(pad + l if l.strip() else l for l in text.strip('\n').split('\n'))

# ---------------------------------------------------------------- shared parts
def lang_switch(cur):
    """FR | EN switch: the current language is plain text, the other one a link."""
    other = 'en' if LANG == 'fr' else 'fr'
    cur_html = f'<span aria-current="true">{LANG.upper()}</span>'
    link = (f'<a href="{other_lang_url(cur)}" hreflang="{other}" lang="{other}" data-lang="{other}" '
            f'aria-label="{"English version" if other == "en" else "Version française"}">{other.upper()}</a>')
    parts = [cur_html, link] if LANG == 'fr' else [link, cur_html]
    return f'<div class="lang cap">{parts[0]}<span class="lang__sep" aria-hidden="true">|</span>{parts[1]}</div>'

def header(cur):
    def links(keys):
        return '\n'.join(f'<a href="{url(cur, k)}"{" aria-current=\"page\"" if k == cur else ""}>{L(*LABEL[k])}</a>' for k in keys)
    return f'''<a class="skip" href="#main">{L('Aller au contenu', 'Skip to content')}</a>

<!-- ===== HEADER (same on every page) ===== -->
<header class="site-header">
  <a class="logo" href="{url(cur, 'home')}" aria-label="{L('AFMOB — accueil', 'AFMOB — home')}">
    <img class="light" src="{asset(cur, 'img/brand/afmob-logo-light.png')}" alt="African Fashion Mob" width="150" height="82">
    <img class="dark" src="{asset(cur, 'img/brand/afmob-logo-dark.png')}" alt="" width="150" height="82">
  </a>
  <nav class="site-nav cap" aria-label="{L('Navigation principale', 'Main navigation')}">
{indent(links(NAV), 4)}
  </nav>
  <div class="header-end">
    {lang_switch(cur)}
    <a class="br br--gold" href="{tickets(cur)}">{L('Billetterie', 'Tickets')}</a>
    <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mobile-menu">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>

<!-- Phone menu (opened by the burger button) -->
<div class="mobile-menu" id="mobile-menu">
{indent(links(['home'] + NAV), 2)}
  <a class="br br--gold" href="{tickets(cur)}">{L('Billetterie', 'Tickets')}</a>
  {lang_switch(cur)}
</div>'''

def footer(cur):
    cols = [
        (L('Navigation', 'Navigation'), [(url(cur, 'home'), L('Accueil', 'Home')), (url(cur, 'about'), "L'AFMOB & mission"),
                        (url(cur, 'experience'), 'AFMOB Experience'), (url(cur, 'popup'), 'Pop-Up Store'),
                        (url(cur, 'galerie'), 'Galerie'), (url(cur, 'home', '#saison'), L('Saison 2027', '2027 Season'))]),
        (L('Participer', 'Get involved'), [(DESIGNER_FORM, L('Créateurs', 'Designers')), (ARTIST_FORM, L('Artistes', 'Artists')),
                        (CASTING_FORM, L('Casting mannequins', 'Model casting')),
                        (MAIL_BENEVOLE(), 'Bénévoles'), (MAIL_PARTNER(), L('Partenaires & sponsors', 'Partners & sponsors')),
                        (RUNWAY_FORM, L('Équipe défilé', 'Runway team')),
                        (MEDIA_FORM, L('Presse & créateurs', 'Press & creators'))]),
        (L('Infos', 'Info'), [(url(cur, 'official'), L('Informations officielles', 'Official information')),
                   (url(cur, 'official', '#mentions-legales'), L('Mentions légales', 'Legal notice')),
                   (url(cur, 'contact'), 'Contact'),
                   (NEWSLETTER_FORM, 'Newsletter')])]
    col_html = '\n'.join(
        f'<div>\n  <h4 class="cap">{h}</h4>\n  <ul>\n'
        + '\n'.join(f'    <li><a href="{href}"{ext(href) if href.startswith(("http", "mailto")) else ""}>{E(t)}</a></li>' for href, t in items)
        + '\n  </ul>\n</div>' for h, items in cols)
    return f'''<!-- ===== FOOTER (same on every page) ===== -->
<footer class="site-footer">
  <div class="top">
    <div>
      <a class="logo" href="{url(cur, 'home')}"><img src="{asset(cur, 'img/brand/afmob-logo-light.png')}" alt="African Fashion Mob" width="200" height="110" loading="lazy"></a>
      <p class="tag">{L('La mode africaine à la rencontre du monde.', 'African fashion meets the world.')}</p>
      <div class="social cap">
        <a href="{IG}" target="_blank" rel="noopener">Instagram</a>
        <a href="{TT}" target="_blank" rel="noopener">TikTok</a>
        <a href="{WA}" target="_blank" rel="noopener">WhatsApp</a>
      </div>
    </div>
{indent(col_html, 4)}
  </div>
  <div class="bottom cap">
    <p>© 2026 AFMOB — African Fashion Mob · {L('Association loi 1901', 'Non-profit association (loi 1901)')}</p>
    <p>RNA W921011593 · SIREN 100 414 127 · 10 Cour du Sud, 92140 Clamart</p>
  </div>
</footer>'''

def lang_redirect(cur):
    """Small script at the top of each page: sends visitors to the language of
    their browser (French browser → French site, any other → English site),
    unless they already picked one with the FR | EN switch (remembered in the
    browser). Search engine robots are never redirected, so Google indexes both
    versions. Not used on /official/, which must stay reachable as is."""
    if cur == 'official': return ''
    return f'''
  <!-- Language: follow the browser's language unless the visitor chose with the FR | EN switch -->
  <script>(function(){{try{{if(/bot|crawl|spider|slurp|facebookexternalhit|lighthouse/i.test(navigator.userAgent))return;var c=localStorage.getItem('afmob-lang'),b=((navigator.languages&&navigator.languages[0])||navigator.language||'').slice(0,2).toLowerCase(),w=c||(b==='fr'?'fr':'en');if(w!=='{LANG}')location.replace('{other_lang_url(cur)}'+location.hash);}}catch(e){{}}}})();</script>
'''

def page(cur, title, desc, body, og):
    canon = canonical(cur, LANG)
    full = title if cur == 'home' else f'{title} — AFMOB'
    return f'''<!doctype html>
<html lang="{LANG}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{E(full)}</title>
  <meta name="description" content="{E(desc)}">
  <link rel="canonical" href="{canon}">
  <!-- Same page in the other language (tells Google which page translates which) -->
  <link rel="alternate" hreflang="fr" href="{canonical(cur, 'fr')}">
  <link rel="alternate" hreflang="en" href="{canonical(cur, 'en')}">
  <link rel="alternate" hreflang="x-default" href="{canonical(cur, 'fr')}">
{lang_redirect(cur)}
  <!-- Sharing preview (WhatsApp, Instagram, LinkedIn…) -->
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="AFMOB — African Fashion Mob">
  <meta property="og:locale" content="{L('fr_FR', 'en_GB')}">
  <meta property="og:locale:alternate" content="{L('en_GB', 'fr_FR')}">
  <meta property="og:url" content="{canon}">
  <meta property="og:title" content="{E(full)}">
  <meta property="og:description" content="{E(desc)}">
  <meta property="og:image" content="{SITE}/assets/{og}-1600.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#211A1D">
  <link rel="icon" type="image/png" href="{asset(cur, 'img/brand/afmob-logo-dark.png')}">

  <!-- Fonts: IvyPresto (titles, self-hosted in /assets/fonts) + League Spartan (text, Google Fonts) -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=League+Spartan:wght@300;400;500;600&display=swap">
  <link rel="preload" href="{asset(cur, 'fonts/ivypresto-light.woff2')}" as="font" type="font/woff2" crossorigin>

  <link rel="stylesheet" href="{asset(cur, 'css/main.css')}">
  <script type="module" src="{asset(cur, 'js/main.js')}"></script>
</head>
<body>

{header(cur)}

<main id="main">

{body.strip()}

</main>

{footer(cur)}

</body>
</html>
'''

def hero(eyebrow, title, lede, media, side='', kind='hero--inner', extra=''):
    side_html = f'\n    <div class="hero__side">\n{indent(side, 6)}\n    </div>' if side else ''
    return f'''<!-- ===== HERO ===== -->
<section class="{' '.join(['hero'] + kind.split())}">
  <div class="hero__media">
{indent(media, 4)}
  </div>
  <div class="hero__shade"></div>
  <div class="hero__body">
    <div class="hero__main">
      <p class="cap c-gold">{eyebrow}</p>
      <h1 class="h1">{title}</h1>
      <p class="lede">{lede}</p>
    </div>{side_html}
  </div>{extra}
</section>'''

def section_head(label, title, label_cls='c-bur', right=''):
    r = f'\n  {right}' if right else ''
    return f'''<div class="head">
  <div>
    <p class="cap {label_cls}">{label}</p>
    <h2 class="h2">{title}</h2>
  </div>{r}
</div>'''

def cta_band(t1, t2, label, href, label2=None, href2=None):
    second = f'\n      <a class="br" href="{href2}"{ext(href2)}>{label2}</a>' if label2 else ''
    return f'''<!-- ===== CALL TO ACTION (yellow band) ===== -->
<section class="sec sec--gold">
  <div class="head head--flat">
    <h2 class="h1 cta-title">{t1} <span class="it">{t2}</span></h2>
    <div class="btns">
      <a class="br" href="{href}"{ext(href)}>{label}</a>{second}
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- content
def STATS():
    return [('3', L('Éditions', 'Editions')), ('10+', L('Marques & créateurs', 'Brands & designers')),
            ('5+', L('Partenaires', 'Partners')), (L('5 600+', '5,600+'), L('Communauté Instagram & TikTok', 'Instagram & TikTok community'))]
def EDITIONS():
    return [(L('Juin 2025', 'June 2025'), 'Royauté Africaine', True), ('Oct. 2025', 'Cold & Bold', True),
            ('2026', "Tissages d'Afrique", True), (L('Mai 2027', 'May 2027'), L('À venir', 'Coming soon'), False)]
def TESTIMONIALS():  # Tally "Bilan post-événement – Pop-Up AFMOB" — consent: brand name only
    return [
        ('takkay', 'TAKKAY', L("Mes appréhensions se sont vite dissipées. Belle expérience, du beau monde, avec une très belle sororité qui fait chaud au cœur.",
                               "My worries quickly faded. A lovely experience, wonderful people, and a beautiful sisterhood that warms the heart.")),
        ('aye', 'AYÉ Style', L("Une très bonne expérience. C'était ma première fois et je suis très satisfaite : j'ai réalisé des ventes et gagné en visibilité sur mes réseaux sociaux.",
                               "A really good experience. It was my first time and I'm very happy: I made sales and gained visibility on my social media.")),
        ('hora', 'HORA DESIGN', L("Très belle expérience, et surtout une première pour moi.",
                                  "A really lovely experience, and above all a first for me.")),
        ('elvi', 'ELVI CREATION', L("C'était une bonne expérience et une très belle initiative, je ne regrette pas notre participation.",
                                    "It was a good experience and a lovely initiative. I don't regret taking part.")),
    ]
CREATORS = ['LPOB', 'Libali', 'Maison Kabia', 'Kiaz Africa']
def SEASON():  # 2027 calendar (same as the Instagram carousel « La Saison 2027 »)
    return [(L('Mars', 'March'), '06', L('Meetup · Fashion Week femme', "Meetup · Women's Fashion Week"), False),
            (L('Avril', 'April'), '03', L('Casting mannequins', 'Model casting'), False),
            (L('Mai', 'May'), '29', L('AFMOB Experience · Le MOB + Runway Night', 'AFMOB Experience · Le MOB + Runway Night'), True),
            (L('Juin', 'June'), '12–13', L('Pop-Up Store printemps-été', 'Spring-summer Pop-Up Store'), False),
            (L('Juillet', 'July'), '24', 'Summer Meetup', False),
            (L('Octobre', 'October'), '02', L('Dîner Fashion Week', 'Fashion Week dinner'), False),
            (L('Octobre', 'October'), '31', L('Lagos Fashion Week · Watch party', 'Lagos Fashion Week · Watch party'), False),
            (L('Novembre', 'November'), '27–28', L('Pop-Up Store automne-hiver', 'Autumn-winter Pop-Up Store'), False),
            (L('Décembre', 'December'), '11', L("Dakar Fashion Week · Watch party & dîner de fin d'année", 'Dakar Fashion Week · Watch party & end-of-year dinner'), False)]

def season():
    tiles = '\n'.join(
        f'<div class="season__tile{" season__tile--key" if key else ""} rv">\n  <p class="cap">{m}</p>\n  <p class="season__d">{d}</p>\n  <p class="cap season__e">{E(e)}</p>\n</div>'
        for m, d, e, key in SEASON())
    return f'''<!-- ===== 2027 SEASON (calendar, same as the Instagram carousel) ===== -->
<section class="sec" id="saison">
{indent(section_head(L('Calendrier officiel · Paris', 'Official calendar · Paris'), L('La Saison <span class="it">2027</span>', 'The 2027 <span class="it">Season</span>'), 'c-bur', f'<p class="cap c-muted">{L("9 rendez-vous · mode africaine · afro-diaspora", "9 events · African fashion · Afro-diaspora")}</p>'), 2)}
  <div class="season">
{indent(tiles, 4)}
  </div>
  <div class="season__news">
    <div>
      <p class="cap c-muted">{L('Lieux et billetterie à venir', 'Venues and tickets coming soon')}</p>
      <p class="season__pitch">{L("Soyez prévenu·e par e-mail dès l'ouverture de la billetterie.", 'Get an email as soon as tickets go on sale (newsletter in French).')}</p>
    </div>
    <a class="br br--bur" href="{NEWSLETTER_FORM}"{ext(NEWSLETTER_FORM)}>{L('Être prévenu·e', 'Get notified')}</a>
  </div>
</section>'''

def stats_editions(cur):
    stats = '\n'.join(f'<div class="stat rv">\n  <div class="n">{n}</div>\n  <p class="cap">{E(l)}</p>\n</div>' for n, l in STATS())
    eds = '\n'.join(
        f'<div class="edition">\n  <span class="d cap">{d}</span>\n  <span class="t{"" if ok else " soon"}">{E(t)}</span>\n  '
        + (f'<a class="br br--sm" href="{url(cur, "galerie")}">{L("Voir", "View")}</a>' if ok else f'<span class="br br--sm" aria-disabled="true">{L("Bientôt", "Soon")}</span>')
        + '\n</div>' for d, t, ok in EDITIONS())
    return f'''<!-- ===== FIGURES + EDITIONS (dark band) ===== -->
<section class="sec--dark">
  <div class="stats">
{indent(stats, 4)}
  </div>
  <div class="editions">
    <p class="cap">{L('Éditions', 'Editions')}</p>
{indent(eds, 4)}
  </div>
</section>'''

def gallery_buttons(cur, items, sizes):
    return '\n'.join(
        f'<div class="ph bw">\n  <button type="button" data-full="{asset(cur, src)}-1600.jpg" aria-label="{L("Agrandir : ", "Enlarge: ")}{E(alt)}">\n    {img(cur, src, alt, sizes=sizes)}\n  </button>\n</div>'
        for src, alt in items)

# ---------------------------------------------------------------- pages
def home():
    c = 'home'
    media = video(c, 'hero-wide', 'wide', eager=True) + '\n' + video(c, 'hero-tall', 'tall', eager=True)
    side = f'''<p class="cap">{L('Prochain événement', 'Next event')}</p>
<p class="when">AFMOB Experience · {L('29 mai 2027', '29 May 2027')}</p>
<div class="btns btns--end">
  <a class="br br--gold" href="{tickets(c)}">{L('Réserver ma place', 'Book my spot')}</a>
  <a class="br" href="{MAIL_PARTNER()}"{ext(MAIL_PARTNER())}>{L('Devenir partenaire', 'Become a partner')}</a>
</div>'''
    legal = f'\n  <p class="hero__legal cap">{L("Association loi 1901", "Non-profit association")} · RNA W921011593 · SIREN 100 414 127 · Clamart</p>'
    moments = [(TISSAGES + 'mob-006', L('Le MOB · quais de Seine', 'Le MOB · Seine riverbanks')), (TISSAGES + 'mob-039', "Tissages d'Afrique"),
               (None, L('Place Vendôme · en vidéo', 'Place Vendôme · on video')),
               (TISSAGES + 'soiree-094', L('La soirée', 'The evening party')), (TISSAGES + 'runway-065', 'Runway Night')]
    mom = '\n'.join(
        (f'<div class="panel big ph bw on">\n  {video(c, "hero-tall")}\n  <p class="cap lbl">{l}</p>\n</div>' if s is None else
         f'<div class="panel ph bw">\n  {img(c, s, l, sizes="(max-width: 820px) 72vw, 20vw")}\n  <p class="cap lbl">{l}</p>\n</div>') for s, l in moments)
    preview = [(TISSAGES + 'soiree-016', L('Robe wax et coiffure afro au bord de la Seine', 'Wax-print dress and afro hairstyle by the Seine')),
               (TISSAGES + 'runway-044', L('Tailleur beige, Runway Night', 'Beige suit, Runway Night')),
               (TISSAGES + 'mob-012', L('Tresses et ensemble violet, quais de Seine', 'Braids and purple outfit, Seine riverbanks')),
               (TISSAGES + 'soiree-028', L('Tunique rayée, quais de Seine', 'Striped tunic, Seine riverbanks'))]
    t = TESTIMONIALS()[1]
    body = f'''{hero(L('Paris · Depuis 2025', 'Paris · Since 2025'), 'African Fashion <span class="it">is Fashion.</span>',
     L('Défilés urbains, pop-up stores et rendez-vous qui font dialoguer les créateurs et tous les publics.',
       'Street fashion shows, pop-up stores and gatherings that bring designers and every audience together.'),
     media, side, kind='', extra=legal)}

<!-- ===== MANIFESTO ===== -->
<section class="sec center">
  <p class="cap c-bur mb-4">{L('Manifeste', 'Manifesto')}</p>
  <p class="manifesto rv">{L('Une mode qui a toute sa place, <span class="it c-bur">partout.</span> Portée, reconnue et célébrée par tous les publics.',
                             'Fashion that belongs <span class="it c-bur">everywhere.</span> Worn, recognised and celebrated by everyone.')}</p>
</section>

<!-- ===== MOMENTS (photo panels + vertical video) ===== -->
<section class="sec--dark sec--flush">
  <div class="wrap">
{indent(section_head('Moments (05)', L('Une journée, une soirée, <span class="it">une communauté.</span>', 'One day, one night, <span class="it">one community.</span>'), 'c-gold', f'<a class="br" href="{url(c, "galerie")}">{L("Voir la galerie", "View the gallery")}</a>'), 4)}
  </div>
  <div class="moments">
{indent(mom, 4)}
  </div>
</section>

<!-- ===== AFMOB EXPERIENCE (burgundy split) ===== -->
<section class="split sec--bur">
  <div class="parallax">{img(c, TISSAGES + 'runway-032', L('Défilé Runway Night, robe à rayures vertes', 'Runway Night show, green striped dress'))}</div>
  <div class="split__text">
    <p class="cap c-gold">{L('Format signature · une journée · chaque année', 'Signature format · one day · every year')}</p>
    <h2 class="split__title">AFMOB<br><span class="it">Experience</span></h2>
    <div class="parts">
      <div><p class="cap">{L('Après-midi', 'Afternoon')}</p><p class="serif">Le MOB</p></div>
      <div><p class="cap">{L('Soirée', 'Evening')}</p><p class="serif">Runway Night</p></div>
    </div>
    <p class="mb-4">{L('Prochaine édition', 'Next edition')} · <b class="strong">{L('29 mai 2027', '29 May 2027')} · Paris</b></p>
    <div><a class="br" href="{url(c, 'experience')}">{L('Découvrir', 'Discover')}</a></div>
  </div>
</section>

<!-- ===== POP-UP STORE (white split) ===== -->
<section class="split">
  <div class="split__text">
    <p class="cap c-bur">{L('Pop-up récurrent · créateurs · vente directe', 'Recurring pop-up · designers · direct sales')}</p>
    <h2 class="split__title">Pop-Up<br><span class="it">Store</span></h2>
    <p class="quote mb-2">{q(E(t[2]))}</p>
    <p class="cap c-muted mb-5">{E(t[1])} · Pop-Up The Lounge Edition</p>
    <p class="mb-4">{L('Prochain pop-up', 'Next pop-up')} · <b class="strong">{L('12 &amp; 13 juin 2027', '12 &amp; 13 June 2027')}</b></p>
    <div><a class="br br--bur" href="{url(c, 'popup')}">{L('Découvrir', 'Discover')}</a></div>
  </div>
  <div class="duo">
    {photo(c, POPUP + '08263', L('Visiteurs autour du stand bijoux', 'Visitors around the jewellery stand'), 'ph--fill')}
    {photo(c, POPUP + '08283', L('Une cliente et son sac cadeau entre les portants', 'A shopper with her gift bag between the clothing rails'), 'ph--fill')}
  </div>
</section>

{season()}

{stats_editions(c)}

<!-- ===== GALLERY PREVIEW (photos open full screen) ===== -->
<section class="sec">
  <div class="head">
    <h2 class="h2">{L('En images', 'In pictures')}</h2>
    <p class="cap c-bur">Galerie</p>
  </div>
  <div class="preview" data-gallery="home" data-title="Tissages d'Afrique" data-more="{PICTIME}">
{indent(gallery_buttons(c, preview, '(max-width: 820px) 50vw, 25vw'), 4)}
  </div>
  <p class="center mt-6"><a class="br br--bur" href="{url(c, 'galerie')}">{L('Voir toute la galerie', 'View the full gallery')}</a></p>
</section>

{cta_band(L('Créateur, marque', 'Designer, brand'), L('ou artiste ?', 'or artist?'), L('Créateurs', 'Designers'), DESIGNER_FORM, L('Artistes', 'Artists'), ARTIST_FORM)}'''
    return page(c, L('AFMOB — African Fashion Mob · La mode africaine à la rencontre du monde', 'AFMOB — African Fashion Mob · African fashion meets the world'),
                L("African Fashion Mob (AFMOB) : association parisienne qui célèbre la mode africaine. AFMOB Experience (MOB + Runway Night), Pop-Up Store et rendez-vous communautaires.",
                  "African Fashion Mob (AFMOB) is a Paris-based non-profit celebrating African fashion: AFMOB Experience (MOB + Runway Night), Pop-Up Store and community gatherings."),
                body, TISSAGES + 'mob-217')

def experience():
    c = 'experience'
    side = (f'<p class="cap">{L("Prochaine édition", "Next edition")}</p>\n<p class="when">{L("29 mai 2027", "29 May 2027")} · Paris</p>\n'
            f'<a class="br br--gold" href="#prochaine">{L("Réserver ma place", "Book my spot")}</a>')
    creators = '\n'.join(f'<div class="creator-name rv">\n  <span class="cap c-bur">{i + 1:02d}</span>\n  <p class="serif">{E(n)}</p>\n</div>' for i, n in enumerate(CREATORS))
    body = f'''{hero(L('Événement signature · une journée · chaque année', 'Signature event · one day · every year'), 'AFMOB <span class="it">Experience</span>',
     L("La journée phare de l'AFMOB : un moment premium, convivial et festif, où le public devient acteur de la mode africaine.",
       "AFMOB's flagship day: a premium, friendly and festive moment where the audience takes part in African fashion."),
     img(c, TISSAGES + 'runway-229', L('Les créateurs de la Runway Night', 'The Runway Night designers'), eager=True, sizes='100vw'), side)}

<!-- ===== CONCEPT: one day, two parts ===== -->
<section class="sec">
{indent(section_head(L('Le concept', 'The concept'), L('Une journée, <span class="it">deux temps.</span>', 'One day, <span class="it">two parts.</span>')), 2)}
  <div class="grid-2">
    <div class="rv">
      {photo(c, TISSAGES + 'mob-006', L('Le MOB sur les quais de Seine', 'Le MOB on the Seine riverbanks'), 'on ph--tall')}
      <p class="cap c-bur mt-5 mb-1">{L("L'après-midi", 'The afternoon')}</p>
      <h3 class="h3 mb-2">Le MOB</h3>
      <p class="t-body w-text">{L('Un défilé urbain spontané : participants et créateurs investissent la ville, le challenge mode est lancé.',
                                  'A spontaneous street fashion show: participants and designers take over the city, and the fashion challenge begins.')}</p>
    </div>
    <div class="rv">
      <div class="ph ph--tall">{video(c, 'hero-tall')}</div>
      <p class="cap c-bur mt-5 mb-1">{L('Le soir', 'The evening')}</p>
      <h3 class="h3 mb-2">Runway Night</h3>
      <p class="t-body w-text">{L("Le défilé des créateurs africains et afro-diasporiques, suivi d'une soirée festive.",
                                  'The runway show for African and Afro-diaspora designers, followed by a party.')}</p>
    </div>
  </div>
</section>

{stats_editions(c)}

<!-- ===== CREATORS ===== -->
<section class="sec">
{indent(section_head(L('Les créateurs', 'The designers'), L('Ils ont défilé <span class="it">avec nous.</span>', 'They showed <span class="it">with us.</span>')), 2)}
  <div class="creators">
{indent(creators, 4)}
  </div>
</section>

<!-- ===== VIDEO + PHOTOS (burgundy) ===== -->
<section class="sec sec--bur">
{indent(section_head(L('Temps forts', 'Highlights'), L('En <span class="it">vidéo</span>', 'On <span class="it">video</span>'), 'c-gold'), 2)}
  <div class="grid-2 grid-2--2-1">
    <div class="ph ph--video">{video(c, 'hero-wide')}</div>
    <div class="stack-2">
      {photo(c, TISSAGES + 'runway-032', 'Runway Night')}
      {photo(c, TISSAGES + 'runway-044', 'Runway Night')}
    </div>
  </div>
</section>

<!-- ===== NEXT EDITION (ticket link goes here when ticketing opens) ===== -->
<section class="sec center" id="prochaine">
  <p class="cap c-bur mb-3">{L('Prochaine édition', 'Next edition')}</p>
  <h2 class="h1 mb-2">{L('29 mai 2027', '29 May 2027')}</h2>
  <p class="serif it c-muted quote mb-5">{L('Paris · Thème à annoncer', 'Paris · Theme to be announced')}</p>
  <span class="br br--bur" aria-disabled="true">{L('Billetterie bientôt disponible', 'Tickets available soon')}</span>
</section>

<!-- ===== PARTNERS ===== -->
<section class="sec sec--grey">
  <div class="head head--flat">
    <div>
      <p class="cap c-bur">{L('Partenaires', 'Partners')}</p>
      <h2 class="h2">{L('Devenez notre <span class="it">premier partenaire officiel.</span>', 'Become our <span class="it">first official partner.</span>')}</h2>
    </div>
    <div class="right">
      <a class="br br--bur" href="{MAIL_PARTNER()}"{ext(MAIL_PARTNER())}>{L('Devenir partenaire', 'Become a partner')}</a>
      <p class="address">pro@africanfashionmob.com</p>
    </div>
  </div>
</section>

{cta_band(L('Créateur ou artiste', 'Designer or artist'), L('sur scène le 29 mai ?', 'on stage on 29 May?'), L('Créateurs', 'Designers'), DESIGNER_FORM, L('Artistes', 'Artists'), ARTIST_FORM)}'''
    return page(c, 'AFMOB Experience',
                L("AFMOB Experience : l'événement signature de l'AFMOB, une journée chaque année. Le MOB l'après-midi, la Runway Night le soir. Prochaine édition le 29 mai 2027 à Paris.",
                  "AFMOB Experience: AFMOB's signature event, one day every year. Le MOB in the afternoon, Runway Night in the evening. Next edition on 29 May 2027 in Paris."),
                body, TISSAGES + 'runway-229')

def popup():
    c = 'popup'
    side = (f'<p class="cap">{L("Prochain pop-up", "Next pop-up")}</p>\n<p class="when">{L("12 &amp; 13 juin 2027", "12 &amp; 13 June 2027")}</p>\n'
            f'<a class="br br--gold" href="#prochain">{L("En savoir plus", "Learn more")}</a>')
    unique = [('01', L('Pièces vivantes', 'Living pieces'), L('Des mannequins portent les créations des créateurs et évoluent parmi les visiteurs.', "Models wear the designers' creations and move among the visitors.")),
              ('02', L('Une sélection exigeante', 'A careful selection'), L('Créateurs sélectionnés sur dossier : un seul univers par catégorie.', 'Designers selected by application: one style per category.')),
              ('03', L('Une communauté déjà là', 'A community already here'), L("Un public fidèle, qui revient d'une édition à l'autre.", 'A loyal crowd that comes back edition after edition.')),
              ('04', L("L'expérience VIP", 'The VIP experience'), L('Une preview exclusive : accès limité et échanges directs avec les créateurs.', 'An exclusive preview: limited access and direct conversations with the designers.')),
              ('05', L('Une programmation qui fait rester', 'A programme that makes people stay'), L("DJ sets et free drinks : bien plus qu'une vente.", 'DJ sets and free drinks: much more than a sale.'))]
    rows = '\n'.join(f'<div class="row rv">\n  <span class="n">{n}</span>\n  <span class="t">{E(t)}</span>\n  <span class="d">{E(d)}</span>\n</div>' for n, t, d in unique)
    T = TESTIMONIALS()
    testis = '\n'.join(
        f'<figure class="testi rv">\n  <div class="testi__logo"><img src="{asset(c, f"img/brands/{k}.png")}" alt="{E(b)}" loading="lazy"></div>\n'
        f'  <blockquote>{q(E(qt))}</blockquote>\n  <figcaption class="cap">{E(b)} · Pop-Up The Lounge Edition</figcaption>\n</figure>'
        for k, b, qt in (T[0], T[2], T[3]))
    body = f'''{hero(L('Pop-up récurrent · créateurs · vente directe', 'Recurring pop-up · designers · direct sales'), 'Pop-Up <span class="it">Store</span>',
     L('Des créateurs afro et afro-diasporiques installent leurs univers : vente directe, expositions, DJ sets et rencontres.',
       'African and Afro-diaspora designers bring their worlds to life: direct sales, exhibitions, DJ sets and meetups.'),
     img(c, POPUP + '08186', L('Visiteurs et créateurs au Pop-Up AFMOB The Lounge Edition', 'Visitors and designers at the AFMOB Pop-Up The Lounge Edition'), eager=True, sizes='100vw'), side)}

<!-- ===== NEXT POP-UP (place & programme to be announced) ===== -->
<section class="sec" id="prochain">
  <div class="grid-2 grid-2--wide-gap">
    <div>
      <p class="cap c-bur mb-2">{L('Prochain pop-up', 'Next pop-up')}</p>
      <h2 class="h2 mb-4">{L('12 &amp; 13 juin <span class="it">2027</span>', '12 &amp; 13 June <span class="it">2027</span>')}</h2>
      <p class="lede c-soft">{L('Lieu et programme bientôt annoncés. Suivez-nous sur Instagram pour être prévenu en premier.',
                                'Venue and programme coming soon. Follow us on Instagram to be the first to know.')}</p>
      <div class="btns mt-5">
        <a class="br br--bur" href="{IG}" target="_blank" rel="noopener">{L('Être prévenu', 'Get notified')}</a>
        <a class="br" href="{DESIGNER_FORM}"{ext(DESIGNER_FORM)}>{L('Exposer en tant que marque', 'Exhibit as a brand')}</a>
        <a class="br" href="{ARTIST_FORM}"{ext(ARTIST_FORM)}>{L("Exposer en tant qu'artiste", 'Exhibit as an artist')}</a>
      </div>
    </div>
    <div class="duo duo--fixed">
      {photo(c, POPUP + '08335', L('Une cliente repart avec ses achats', 'A shopper leaves with her purchases'), 'ph--fill')}
      {photo(c, POPUP + '07922', L('Une créatrice présente un sac à une cliente', 'A designer shows a bag to a shopper'), 'ph--fill')}
    </div>
  </div>
</section>

<!-- ===== WHAT MAKES IT UNIQUE (dark) ===== -->
<section class="sec sec--dark row-list">
{indent(section_head(L('Ce qui rend ce pop-up unique', 'What makes this pop-up unique'), L('Bien plus <span class="it">qu&#x27;une vente.</span>', 'Much more <span class="it">than a sale.</span>'), 'c-gold'), 2)}
{indent(rows, 2)}
</section>

<!-- ===== TESTIMONIALS (from the Tally post-event survey) ===== -->
<section class="sec">
{indent(section_head(L('Témoignages', 'Testimonials'), L('Ce qu&#x27;en disent <span class="it">les créateurs.</span>', 'What <span class="it">the designers say.</span>')), 2)}
  <div class="grid-3">
{indent(testis, 4)}
  </div>
</section>

{cta_band(L('Exposer', 'Exhibit'), L('au prochain pop-up ?', 'at the next pop-up?'), L('Créateurs', 'Designers'), DESIGNER_FORM, L('Artistes', 'Artists'), ARTIST_FORM)}'''
    return page(c, 'Pop-Up Store',
                L("AFMOB Pop-Up Store : des créateurs afro et afro-diasporiques en vente directe, expositions, DJ sets et rencontres. Prochain pop-up les 12 & 13 juin 2027.",
                  "AFMOB Pop-Up Store: African and Afro-diaspora designers, direct sales, exhibitions, DJ sets and meetups. Next pop-up on 12 & 13 June 2027."),
                body, POPUP + '08186')

def about():
    c = 'about'
    cards = [('experience', TISSAGES + 'runway-032', 'AFMOB Experience', 'MOB + Runway Night'),
             ('popup', POPUP + '08334', 'Pop-Up Store', L('Vente directe & découverte', 'Direct sales & discovery')),
             (None, TISSAGES + 'soiree-060', L('Meetups & dîners', 'Meetups & dinners'), L('Rencontres communautaires', 'Community gatherings'))]
    card_html = '\n'.join(
        (f'<a class="card" href="{url(c, k)}">' if k else '<div class="card">')
        + f'\n  {photo(c, s, t, "ph--card", "(max-width: 820px) 100vw, 33vw")}\n  <h3 class="h3">{E(t)}</h3>\n  <p class="cap">{E(d)}</p>\n'
        + (f'  <span class="br br--sm">{L("Découvrir", "Discover")}</span>\n</a>' if k else '</div>') for k, s, t, d in cards)
    programmes = '\n'.join(f'<p class="li">{x}</p>' for x in [
        L('Défilés et Runway Nights', 'Fashion shows and Runway Nights'), 'Pop-Up Stores',
        L('MOB : défilés urbains spontanés', 'MOB: spontaneous street fashion shows'),
        L('Expositions, ateliers &amp; rencontres', 'Exhibitions, workshops &amp; talks')])
    body = f'''{hero(L("L'association", 'The association'), "L'AF<span class='it'>MOB</span>",
     L('Association loi 1901 basée en Île-de-France, dédiée à la mode africaine et afro-diasporique.',
       'A non-profit association based in the Paris region, dedicated to African and Afro-diaspora fashion.'),
     img(c, TISSAGES + 'mob-217', L('La communauté AFMOB réunie sur les quais de Seine', 'The AFMOB community gathered on the Seine riverbanks'), eager=True, sizes='100vw'))}

<!-- ===== WHO WE ARE ===== -->
<section class="sec">
  <div class="grid-2 grid-2--wide-gap">
    <div>
      <p class="cap c-bur mb-2">{L('Qui sommes-nous', 'Who we are')}</p>
      <h2 class="h2 mb-4">{L('Née à Paris <span class="it">en 2025.</span>', 'Born in Paris <span class="it">in 2025.</span>')}</h2>
      <p class="lede c-soft mb-3">{L("L'AFMOB promeut les créateurs afro et afro-diasporiques à l'échelle internationale, et fait de la mode africaine un choix de style accessible à chacun : une invitation ouverte plutôt qu'un signe d'appartenance.",
                                     'AFMOB promotes African and Afro-diaspora designers internationally, and makes African fashion a style choice open to everyone: an open invitation rather than a sign of belonging.')}</p>
      <p class="lede c-soft">{L('Nous créons des espaces de rencontre entre les créateurs et le grand public, entre la mode et la culture.',
                                'We create spaces where designers meet the public, and where fashion meets culture.')}</p>
    </div>
    {photo(c, TISSAGES + 'mob-033', L('Tenue violette sur les quais de Seine', 'Purple outfit on the Seine riverbanks'), 'on ph--tall')}
  </div>
</section>

<!-- ===== OUR FORMATS (dark) ===== -->
<section class="sec sec--dark">
{indent(section_head(L('Ce que nous faisons', 'What we do'), L('Nos <span class="it">formats.</span>', 'Our <span class="it">formats.</span>'), 'c-gold'), 2)}
  <div class="grid-3">
{indent(card_html, 4)}
  </div>
</section>

<!-- ===== MISSION / PROGRAMMES / FUNDS (burgundy) ===== -->
<section class="sec sec--bur" id="mission">
  <div class="cols-3">
    <div>
      <p class="cap">{L('Notre mission', 'Our mission')}</p>
      <p>{L('Organiser et participer à des évènements culturels, artistiques et festifs : défilés, expositions, spectacles, ateliers, conférences et mobs. Promouvoir les créateurs afro et afro-diasporiques et rendre la mode africaine accessible à tous.',
            'Organising and taking part in cultural, artistic and festive events: fashion shows, exhibitions, performances, workshops, talks and mobs. Promoting African and Afro-diaspora designers and making African fashion accessible to all.')}</p>
    </div>
    <div>
      <p class="cap">{L('Nos programmes', 'Our programmes')}</p>
{indent(programmes, 6)}
    </div>
    <div>
      <p class="cap">{L('Utilisation des fonds', 'Use of funds')}</p>
      <p>{L("Les recettes (billetterie, stands, cotisations) financent exclusivement nos évènements et la promotion des créateurs. L'association ne distribue aucun bénéfice.",
            'Income (tickets, stands, membership fees) funds only our events and the promotion of designers. The association distributes no profits.')}</p>
    </div>
  </div>
</section>

{cta_band(L('Rejoindre', 'Join'), L('le mouvement.', 'the movement.'), L('Participer', 'Get involved'), MAIL_BENEVOLE())}'''
    return page(c, L("L'AFMOB — qui sommes-nous", "L'AFMOB — who we are"),
                L("African Fashion Mob : association loi 1901 basée en Île-de-France. Mission, programmes et utilisation des fonds.",
                  "African Fashion Mob: a non-profit association (loi 1901) based in the Paris region. Mission, programmes and use of funds."),
                body, TISSAGES + 'mob-217')

def galerie():
    c = 'galerie'
    G = [('tissages', '2026', "Tissages d'Afrique", [(TISSAGES + 'mob-006', L('Le MOB, quais de Seine', 'Le MOB, Seine riverbanks')), (TISSAGES + 'runway-032', 'Runway Night'),
                                                    (TISSAGES + 'soiree-094', L('La soirée', 'The evening party')), (TISSAGES + 'mob-039', 'Le MOB'), (TISSAGES + 'runway-030', 'Runway Night')], PICTIME),
         ('coldbold', 'Oct. 2025', 'Cold & Bold', [(ARCHIVE + f'galerie-{n}', 'Cold & Bold') for n in ['11', '12', '10', '07', '02']], None),
         ('royaute', L('Juin 2025', 'June 2025'), 'Royauté Africaine', [(ARCHIVE + f'galerie-{n}', 'Royauté Africaine') for n in ['04', '05', '01', '03', '08']], None),
         ('popup', 'Pop-Up', 'The Lounge Edition', [(POPUP + '08000', L('Clientes devant les portants', 'Shoppers at the clothing rails')),
                                                    (POPUP + '07887', L('Essayage entre les portants', 'Trying on between the rails')),
                                                    (POPUP + '07999', L('Échanges au stand', 'Chatting at a stand')),
                                                    (POPUP + '08021', L('Une cliente et son sac rouge', 'A shopper with her red bag')),
                                                    (POPUP + '08335', L('Une cliente repart avec ses achats', 'A shopper leaves with her purchases'))], None)]
    blocks = []
    for i, (key, date, title, items, more) in enumerate(G):
        dark = i % 2 == 1
        btn = f'<a class="br {"br--gold" if dark else "br--bur"}" href="{more}" target="_blank" rel="noopener">{L("Toutes les photos sur Pic-Time ↗", "All photos on Pic-Time ↗")}</a>' if more else ''
        more_attr = f' data-more="{more}"' if more else ''
        blocks.append(f'''<!-- ===== {E(title).upper()} ===== -->
<section class="sec{" sec--dark" if dark else ""}" id="{key}">
{indent(section_head(date, E(title), "c-gold" if dark else "c-bur", btn), 2)}
  <div class="gal" data-gallery="{key}" data-title="{E(title)}"{more_attr}>
{indent(gallery_buttons(c, items, '(max-width: 820px) 50vw, 33vw'), 4)}
  </div>
</section>''')
    body = hero(L('En images', 'In pictures'), "Gale<span class='it'>rie</span>", L('Une sélection par édition.', 'A selection from each edition.'),
                img(c, TISSAGES + 'soiree-092', L('Tenue kente, soirée AFMOB', 'Kente outfit, AFMOB evening party'), eager=True, sizes='100vw')) + '\n\n' + '\n\n'.join(blocks)
    return page(c, 'Galerie',
                L("Photos des éditions AFMOB : Tissages d'Afrique, Cold & Bold, Royauté Africaine et Pop-Up Store.",
                  "Photos from AFMOB editions: Tissages d'Afrique, Cold & Bold, Royauté Africaine and the Pop-Up Store."),
                body, TISSAGES + 'soiree-092')

def contact():
    c = 'contact'
    profiles = [(L('Créateur · Marque', 'Designer · Brand'), L("Exposez au Pop-Up ou présentez votre collection à la Runway Night.", 'Exhibit at the Pop-Up or show your collection at the Runway Night.'), L('Candidater', 'Apply'), DESIGNER_FORM),
                (L('Artiste', 'Artist'), L("Performez à l'AFMOB Experience ou exposez vos œuvres au Pop-Up.", 'Perform at AFMOB Experience or exhibit your work at the Pop-Up.'), L('Candidater', 'Apply'), ARTIST_FORM),
                (L('Mannequin', 'Model'), L('Défilez pour les créateurs africains et afro-diasporiques.', 'Walk for African and Afro-diaspora designers.'), L('Postuler', 'Apply'), CASTING_FORM),
                (L('Équipe défilé', 'Runway team'), L('Maquillage, coiffure, stylisme, habillage, backstage : rejoignez l\'équipe du défilé.', 'Makeup, hair, styling, dressing, backstage: join the show team.'), L('Postuler', 'Apply'), RUNWAY_FORM),
                (L('Bénévole', 'Volunteer'), L("Organisation, logistique ou défilé : rejoignez l'équipe.", 'Volunteer for organisation, logistics or the show: join the team.'), L('Nous aider', 'Help us'), MAIL_BENEVOLE()),
                (L('Presse · Créateurs de contenu', 'Press · Content creators'), L("Journalistes, photographes, vidéastes, créateurs : demandez votre accréditation.", 'Journalists, photographers, videographers, creators: request your accreditation.'), L('Demander', 'Request'), MEDIA_FORM)]
    cards = '\n'.join(
        f'<div class="line-card">\n  <div>\n    <p class="t">{E(t)}</p>\n    <p>{E(d)}</p>\n  </div>\n  <div class="btns">\n    '
        + (f'<a class="br br--bur br--sm" href="{u}"{ext(u)}>{b}</a>' if u else f'<span class="br br--sm" aria-disabled="true">{b}</span>')
        + '\n  </div>\n</div>' for t, d, b, u in profiles)
    mails = [(L('Général', 'General'), 'contact@africanfashionmob.com'), (L('Partenariats, presse, lieux', 'Partnerships, press, venues'), 'pro@africanfashionmob.com'),
             (L('Créateurs', 'Designers'), 'mode@africanfashionmob.com')]
    mail_rows = '\n'.join(f'<div class="mail-row">\n  <p class="cap">{a}</p>\n  <a href="mailto:{m}">{m}</a>\n</div>' for a, m in mails)
    body = f'''{hero('Contact', L('Travaillons <span class="it">ensemble.</span>', 'Let&#x27;s work <span class="it">together.</span>'),
     L('Créateurs, partenaires, bénévoles ou public : il y a une place pour vous.', 'Designers, partners, volunteers or visitors: there is a place for you.'),
     img(c, TISSAGES + 'mob-020', L('Deux tenues traditionnelles sur les quais', 'Two traditional outfits on the riverbanks'), eager=True, sizes='100vw'))}

<!-- ===== WAYS TO TAKE PART (Tally forms + emails) ===== -->
<section class="sec">
{indent(section_head(L('Participer', 'Get involved'), L('Rejoignez <span class="it">le mouvement.</span>', 'Join <span class="it">the movement.</span>')), 2)}
  <div class="grid-3">
{indent(cards, 4)}
  </div>
</section>

<!-- ===== ONE ADDRESS PER TOPIC (dark) ===== -->
<section class="sec sec--dark">
  <div class="grid-2 grid-2--wide-gap">
    <div>
      <p class="cap c-gold mb-2">{L('Coordonnées', 'Contact details')}</p>
      <h2 class="h2">{L('Une adresse <span class="it">par sujet.</span>', 'One address <span class="it">per topic.</span>')}</h2>
    </div>
    <div>
{indent(mail_rows, 6)}
      <div class="mail-row mail-row--social cap">
        <a href="{IG}" target="_blank" rel="noopener">Instagram</a>
        <a href="{TT}" target="_blank" rel="noopener">TikTok</a>
        <a href="{WA}" target="_blank" rel="noopener">WhatsApp</a>
      </div>
    </div>
  </div>
</section>'''
    return page(c, 'Contact',
                L('Contacter AFMOB : créateurs, mannequins, bénévoles, partenaires. contact@, pro@ et mode@africanfashionmob.com.',
                  'Contact AFMOB: designers, models, volunteers, partners. contact@, pro@ and mode@africanfashionmob.com.'),
                body, TISSAGES + 'mob-020')

def official():
    c = 'official'
    rows = [(L('Dénomination', 'Name'), 'AFRICAN FASHION MOB (AFMOB)'),
            (L('Forme juridique', 'Legal form'), L('Association loi 1901, à but non lucratif', 'Non-profit association (French law of 1901)')),
            ('Charity ID (RNA)', 'W921011593'), ('SIREN', '100 414 127'), ('SIRET', '100 414 127 00017'),
            (L('Siège social', 'Registered office'), '10 Cour du Sud, 92140 Clamart, France'),
            ('Contact', 'gestion@africanfashionmob.com · +33 (0)7 44 79 30 70')]
    dl = '\n'.join(f'<div class="dl-row">\n  <dt class="cap">{a}</dt>\n  <dd>{E(b)}</dd>\n</div>' for a, b in rows)
    body = f'''<!-- ===== TITLE (no photo on this page) =====
     This page is checked by Google for Nonprofits: keep the URL /official/
     and the identity details below. -->
<section class="hero hero--short">
  <div class="hero__body">
    <div class="hero__main">
      <p class="cap c-gold">{L('Transparence', 'Transparency')}</p>
      <h1 class="h1 hero__title--small">{L('Informations <span class="it">officielles</span>', 'Official <span class="it">information</span>')}</h1>
      <p class="lede">{L("Identité légale de l'association, numéro RNA (Charity ID), siège social et mentions légales.",
                         "The association's legal identity, RNA number (Charity ID), registered office and legal notice.")}</p>
    </div>
  </div>
</section>

<section class="sec">
  <div class="grid-2 grid-2--3-2">

    <!-- Identity -->
    <div>
      <p class="cap c-bur mb-4">{L("Fiche d'identité", 'Identity')}</p>
      <dl>
{indent(dl, 8)}
      </dl>
    </div>

    <!-- Legal notice (required by French law) -->
    <div id="mentions-legales">
      <p class="cap c-bur mb-4">{L('Mentions légales', 'Legal notice')}</p>
      <p class="t-small mb-3">{L('Éditeur : African Fashion Mob, association loi 1901, 10 Cour du Sud, 92140 Clamart, France. RNA W921011593 · SIREN 100 414 127.',
                                 'Publisher: African Fashion Mob, non-profit association (loi 1901), 10 Cour du Sud, 92140 Clamart, France. RNA W921011593 · SIREN 100 414 127.')}</p>
      <p class="t-small mb-3">{L('Directeur de la publication : Guy Stéphane Tanoh, Président.', 'Publication director: Guy Stéphane Tanoh, President.')}</p>
      <p class="t-small mb-3">{L('Hébergement : GitHub Pages — GitHub, Inc., 88 Colin P. Kelly Jr. St, San Francisco, CA 94107, États-Unis.',
                                 'Hosting: GitHub Pages — GitHub, Inc., 88 Colin P. Kelly Jr. St, San Francisco, CA 94107, United States.')}</p>
      <p class="t-small">{L('Contact : ', 'Contact: ')}<a class="c-bur" href="mailto:gestion@africanfashionmob.com">gestion@africanfashionmob.com</a></p>
    </div>

  </div>
</section>'''
    return page(c, L('Informations officielles', 'Official information'),
                L("Informations officielles d'African Fashion Mob : association loi 1901, RNA (Charity ID) W921011593, SIREN 100 414 127, siège à Clamart. Mentions légales.",
                  "Official information for African Fashion Mob: non-profit association (loi 1901), RNA (Charity ID) W921011593, SIREN 100 414 127, registered office in Clamart. Legal notice."),
                body, TISSAGES + 'mob-217')

# ---------------------------------------------------------------- build
BUILD = {'home': home, 'about': about, 'experience': experience, 'popup': popup, 'galerie': galerie, 'contact': contact, 'official': official}
for LANG in ('fr', 'en'):
    base = OUT if LANG == 'fr' else os.path.join(OUT, 'en')
    for key, folder in PAGES:
        d = os.path.join(base, folder)
        os.makedirs(d, exist_ok=True)
        out = BUILD[key]()
        out = re.sub(r'class="([^"]*?)\s+"', r'class="\1"', out)    # tidy trailing spaces in class lists
        out = re.sub(r'class="\s+', 'class="', out)
        open(os.path.join(d, 'index.html'), 'w').write(out)
print('built FR + EN in', OUT, '(preview)' if PREVIEW else '')
