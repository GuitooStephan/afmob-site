/* ==========================================================================
   REVEAL — two scroll effects:
   1. Elements with .rv fade up when they enter the screen (CSS: reveal.css)
   2. On touch screens (no hover), black & white photos (.bw) turn to colour
      while they are in the middle of the screen (CSS: photos.css)
   ========================================================================== */

import { isTouch } from './prefs.js';

export function initReveal() {
  const items = document.querySelectorAll('.rv');

  // Old browsers: just show everything
  if (!('IntersectionObserver' in window)) {
    items.forEach((el) => el.classList.add('in'));
    return;
  }

  const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('in');
        revealObserver.unobserve(entry.target);   // animate once only
      }
    });
  }, { rootMargin: '0px 0px -10% 0px' });
  items.forEach((el) => revealObserver.observe(el));

  if (isTouch) {
    // "Middle band" of the screen: 35% margin top and bottom
    const colourObserver = new IntersectionObserver((entries) => {
      entries.forEach((entry) => entry.target.classList.toggle('on', entry.isIntersecting));
    }, { rootMargin: '-35% 0px -35% 0px' });
    document.querySelectorAll('.bw').forEach((el) => colourObserver.observe(el));
  }
}
