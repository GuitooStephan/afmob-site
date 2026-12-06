/* ==========================================================================
   AFMOB — main script
   Loaded on every page with <script type="module">.
   Each feature lives in its own file in /modules and only runs if the page
   has the matching elements, so pages stay independent.
   ========================================================================== */

import { initHeader }     from './modules/header.js';
import { initMobileMenu } from './modules/mobile-menu.js';
import { initHeroVideo }  from './modules/hero-video.js';
import { initReveal }     from './modules/reveal.js';
import { initParallax }   from './modules/parallax.js';
import { initLightbox }   from './modules/lightbox.js';
import { initLangSwitch } from './modules/lang.js';

initHeader();      // white bar + dark logo after scrolling past the hero
initMobileMenu();  // burger menu on phones
initHeroVideo();   // play only the visible video (wide on desktop, vertical on phone)
initReveal();      // fade-in on scroll + B&W photos turn to colour on touch screens
initParallax();    // gentle image movement on large screens
initLightbox();    // full-screen photos in the galleries
initLangSwitch();  // remember the FR | EN choice
