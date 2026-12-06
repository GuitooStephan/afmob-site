# africanfashionmob.com

Website of **AFMOB — African Fashion Mob**, a Paris-based association (loi 1901) that promotes African and Afro-diasporic fashion.

It's a static site: plain HTML, CSS and JavaScript, with no framework and no build step. It's hosted on **GitHub Pages** from the `main` branch. The `CNAME` file points it to `africanfashionmob.com`.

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

The **header** and **footer** are copied into every page. If you change a menu link, change it in all 7 files. Each block starts with a comment such as `<!-- ===== HEADER … ===== -->`, so they're easy to find.

## Folder structure

```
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

**Ticket link (Billetterie)** → the header button and "Réserver ma place" currently point to `experience/#prochaine`. Replace those `href`s with the ticketing URL. Also replace the "Billetterie bientôt disponible" button in `experience/index.html`.

**Reopening a Tally form**: the Participer buttons send an email while the forms are closed. Swap the `mailto:` link back to the form:

| Button | Email now | Tally form |
|---|---|---|
| Exposer sa marque / Candidater (Pop-Up) | mode@ | `https://tally.so/r/b519je` |
| Créateurs défilé (Runway Night) | mode@ | `https://tally.so/r/Zj6z6A` |
| Bénévoles | contact@ | `https://tally.so/r/68Z0xA` |
| Partenaires & sponsors | pro@ | `https://tally.so/r/68k5jY` |
| Mannequin (disabled for now) | — | `https://tally.so/r/QK5JRk` |

**Add a photo to a gallery** (`galerie/index.html`): copy one `<div class="ph bw"><button data-full="…">…</button></div>` block and change the image paths. `data-full` is the large image shown in full screen. The first photo of a `.gal` grid is shown big.

**Black & white photos**: any `.ph` with the class `bw` is black and white until hovered. Remove `bw` to keep a photo in colour.

## Testing locally

```
python3 -m http.server 8000
```
Then open http://localhost:8000. The JavaScript uses ES modules, so the site has to be served by a server like this one. Opening the file directly won't run the scripts.
