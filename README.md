# africanfashionmob.com

Website of **AFMOB — African Fashion Mob**, a Paris-based association (loi 1901) that promotes African and Afro-diasporic fashion.

It's a static site: plain HTML, CSS and JavaScript, with no framework. The pages are written by one small Python script, `tools/build.py`, in **French** (`/`) and **English** (`/en/`). It's hosted on **GitHub Pages** from the `main` branch. The `CNAME` file points it to `africanfashionmob.com`.

## Pages

Each page is a folder with an `index.html`, so the URLs look clean (`/pop-up/`, `/contact/`…).

| URL | File | Content |
|---|---|---|
| `/` | `index.html` | Home: video hero, manifesto, moments, Experience, Pop-Up, figures, gallery preview |
| `/about/` | `about/index.html` | L'AFMOB: who we are, formats, mission, programmes, use of funds |
| `/experience/` | `experience/index.html` | AFMOB Experience: MOB + Runway Night, creators, next edition, partners |
| `/pop-up/` | `pop-up/index.html` | Pop-Up Store: next pop-up, what makes it unique, testimonials |
| `/galerie/` | `galerie/index.html` | Gallery: a selection per edition (photos open full screen) |
| `/contact/` | `contact/index.html` | Ways to take part + one email address per topic |
| `/official/` | `official/index.html` | Legal identity + mentions légales. **Google for Nonprofits checks this page: keep the URL.** |

Each page also exists in English under `/en/` (`/en/about/`, `/en/pop-up/`…). The **FR | EN** switch in the header goes to the same page in the other language.

## Editing text (French and English)

**Don't edit the `index.html` files by hand.** They're generated, and the next build would overwrite your change. Instead:

1. Open `tools/build.py`. Every piece of text is written as `L('French', 'English')`. Search for the sentence and change both sides.
2. Run `python3 tools/build.py` from the repo folder. It rewrites all 14 pages (7 French + 7 English).
3. Commit and push.

Links (emails, Instagram, Pic-Time…) are at the top of `build.py`. The header and footer are written once in it, so a menu change applies to every page.

**Language choice:** on a visitor's first visit, a small script in each page's `<head>` picks the language from their browser: a French browser gets French, any other gets English. Once they click FR or EN, that choice is remembered in their browser and wins. Search engines are never redirected, and `/official/` is never redirected. Each page also tells Google which page translates it (`hreflang` tags).

## Folder structure

```
tools/
  build.py                ← writes every page (FR + EN): all the text lives here
en/                       ← English pages (generated, same structure as the French ones)
assets/
  css/
    main.css              ← the only file the pages link; it imports the others in order
    base/
      variables.css       ← brand colours, fonts, spacing  (start here to change the look)
      reset.css           ← default styles for every element
      typography.css      ← titles, labels, quotes
      utilities.css       ← small helpers used in the HTML (mb-3, c-bur, center…)
    layout/
      header.css          ← logo, menu, phone menu, white bar on scroll
      footer.css
      sections.css        ← page bands (.sec, .sec--dark…), section headings, grids, split blocks
    components/
      buttons.css         ← [ BRACKET ] buttons
      hero.css            ← top banners (photo or video)
      photos.css          ← photo frames, black & white effect, parallax
      moments.css         ← home photo panels
      stats.css           ← yellow figures + editions list
      cards.css           ← format cards, contact cards, creators, testimonials, lists
      gallery.css         ← gallery grids
      lightbox.css        ← full-screen photo viewer
      reveal.css          ← fade-in on scroll
  js/
    main.js               ← loads every module below
    modules/
      prefs.js            ← device checks shared by modules (touch, reduced motion, phone size)
      header.js           ← white header bar after the hero
      mobile-menu.js      ← burger menu
      hero-video.js       ← plays only the visible hero video
      reveal.js           ← fade-in + colour-on-scroll for touch screens
      parallax.js         ← image movement on large screens
      lightbox.js         ← full-screen gallery viewer
      lang.js             ← remembers the FR | EN choice
  img/
    brand/                ← AFMOB logos (light = for dark backgrounds, dark = for white)
    brands/               ← logos of brands quoted in testimonials
    editions/
      2026-tissages-d-afrique/   ← Pic-Time photos (mob-xxx, runway-xxx, soiree-xxx)
      2025-archives/             ← photos from the 2025 editions
    popup/2026-lounge-edition/   ← Pop-Up "The Lounge Edition" photos
  video/                  ← hero videos (wide + vertical) and their poster images
```

Every photo exists in two sizes, `-800.jpg` and `-1600.jpg`. The browser picks the right one through `srcset`.

## Common changes

**Colours or fonts** → `assets/css/base/variables.css`.

**Title font (IvyPresto)** is self-hosted in `assets/fonts/`:
`ivypresto-light.woff2` (upright, from IvyPresto Text Light) and `ivypresto-light-italic.woff2`
(italic, from IvyPresto Display Light Italic). They're declared at the top of `variables.css`.
To swap in the purchased files, keep the same names and convert .otf → .woff2:
`python3 -c "from fontTools.ttLib import TTFont; f=TTFont('in.otf'); f.flavor='woff2'; f.save('out.woff2')"`
(needs `pip3 install fonttools brotli`).

**Ticket link (Billetterie)** → in `tools/build.py`, the `tickets()` function points to `experience/#prochaine`. Make it return the ticketing URL, replace the "Billetterie bientôt disponible" button in `experience()`, then rebuild.

**2027 Tally forms** (constants at the top of `tools/build.py`; change the link there and rebuild). All forms use the dark AFMOB branding in Tally (logo + banner served from `assets/img/forms/`).

| Form | Constant | Tally link | Used on |
|---|---|---|---|
| Créateurs 2027 (Pop-Up + Runway Night) | `DESIGNER_FORM` | `https://tally.so/r/VpZRxg` | Contact card, Pop-Up page, yellow CTA bands, footer |
| Artistes 2027 (performers + exhibiting artists) | `ARTIST_FORM` | `https://tally.so/r/xVQdvr` | Contact card, Pop-Up page, CTA bands (home, Experience, Pop-Up), footer |
| Casting Mannequins & Modèles 2027 | `CASTING_FORM` | `https://tally.so/r/5XzMVM` | Contact card "Mannequin", footer |
| Équipe défilé 2027 | `RUNWAY_FORM` | `https://tally.so/r/1WlZzg` | Contact card, footer |
| Bénévoles 2027 | `VOLUNTEER_FORM` | `https://tally.so/r/8NKVyk` | Contact card, footer |
| Devenir partenaire 2027 | `PARTNER_FORM` | `https://tally.so/r/0VxzdQ` | Home hero, Experience, footer |
| Médias & Créateurs 2027 | `MEDIA_FORM` | `https://tally.so/r/EqXVMB` | Contact card, footer |

**Newsletter:** Brevo sign-up form (French only), constant `NEWSLETTER_FORM`. Used under the 2027 calendar on the home page and in the footer.

The `MAIL_EXPO()` / `MAIL_DEFILE()` mailto helpers are no longer used but kept as a fallback.

**2027 season calendar**: `SEASON()` in `tools/build.py` (shown on the home page at `#saison`, styles in `components/season.css`). Edit the list and rebuild; the third value is the event label, the last one `True` = gold tile.

**Add a photo to a gallery**: in `tools/build.py`, function `galerie()`, add `(path, L('French caption', 'English caption'))` to the edition's list, then rebuild. The first photo of each grid is shown big.

**Black & white photos**: any `.ph` with the class `bw` is black and white until hovered. Remove `bw` to keep a photo in colour.

## Testing locally

```
python3 -m http.server 8000
```
Then open http://localhost:8000. The JavaScript uses ES modules, so the site has to be served by a server like this one. Opening the file directly won't run the scripts.
