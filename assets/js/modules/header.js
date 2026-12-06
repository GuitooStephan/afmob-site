/* ==========================================================================
   HEADER — switch to the solid white bar once the hero is scrolled past.
   CSS: layout/header.css (.site-header.is-solid)
   ========================================================================== */

export function initHeader() {
  const header = document.querySelector('.site-header');
  if (!header) return;
  const hero = document.querySelector('.hero');

  function update() {
    // Point where the bar becomes solid: just before the end of the hero
    const limit = hero ? hero.offsetHeight - 80 : 40;
    const menuOpen = document.documentElement.classList.contains('menu-open');
    header.classList.toggle('is-solid', window.scrollY > limit && !menuOpen);
  }

  window.addEventListener('scroll', update, { passive: true });
  document.addEventListener('menu:toggle', update);   // sent by mobile-menu.js
  update();
}
