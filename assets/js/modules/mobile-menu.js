/* ==========================================================================
   MOBILE MENU — open / close the full-screen menu with the burger button.
   CSS: layout/header.css (.menu-open, .mobile-menu)
   ========================================================================== */

export function initMobileMenu() {
  const burger = document.querySelector('.burger');
  if (!burger) return;
  const root = document.documentElement;

  function setOpen(open) {
    root.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';   // stop the page scrolling behind
    document.dispatchEvent(new Event('menu:toggle'));
  }

  burger.addEventListener('click', () => setOpen(!root.classList.contains('menu-open')));

  // Close the menu when a link is chosen or Escape is pressed
  document.querySelectorAll('.mobile-menu a').forEach((a) => a.addEventListener('click', () => setOpen(false)));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setOpen(false); });
}
