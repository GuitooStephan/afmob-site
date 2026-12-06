/* ==========================================================================
   HERO VIDEO — the home page has two videos: wide (desktop) and vertical
   (phone). CSS hides one of them; this plays only the visible one so phones
   don't download both. Videos with data-auto are handled here.
   ========================================================================== */

import { prefersReducedMotion, phoneQuery } from './prefs.js';

export function initHeroVideo() {
  const videos = document.querySelectorAll('video[data-auto]');
  if (!videos.length) return;

  function sync() {
    videos.forEach((video) => {
      if (prefersReducedMotion) { video.pause(); return; }   // keep the still poster image
      const visible = video.offsetParent !== null;
      if (visible) {
        if (video.preload === 'none') { video.preload = 'auto'; video.load(); }
        video.play().catch(() => {});   // browsers may block autoplay; the poster stays
      } else {
        video.pause();
      }
    });
  }

  sync();
  phoneQuery.addEventListener('change', sync);   // re-check when the window is resized
}
