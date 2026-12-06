/* ==========================================================================
   PARALLAX — images inside .parallax move slightly as you scroll.
   Only on large screens with a mouse, never for reduced motion.
   CSS: components/photos.css (.parallax)
   ========================================================================== */

import { prefersReducedMotion, isTouch } from './prefs.js';

const STRENGTH = 6;   // maximum movement, in % of the image height

export function initParallax() {
  const images = [...document.querySelectorAll('.parallax img')];
  if (!images.length || prefersReducedMotion || isTouch) return;

  let ticking = false;

  function move() {
    const vh = window.innerHeight;
    images.forEach((img) => {
      const box = img.parentElement.getBoundingClientRect();
      if (box.bottom < 0 || box.top > vh) return;             // off screen: skip
      const offset = (box.top + box.height / 2 - vh / 2) / vh;   // -1 … 1
      img.style.transform = `translate3d(0, ${(offset * -STRENGTH).toFixed(2)}%, 0)`;
    });
    ticking = false;
  }

  // requestAnimationFrame keeps it smooth: at most one update per frame
  window.addEventListener('scroll', () => {
    if (!ticking) { ticking = true; requestAnimationFrame(move); }
  }, { passive: true });
  move();
}
