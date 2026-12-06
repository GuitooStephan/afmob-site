/* ==========================================================================
   LIGHTBOX — full-screen photo viewer for the galleries only.

   HTML it expects:
     <div data-gallery="tissages" data-title="Tissages d'Afrique"
          data-more="https://…pic-time…">            ← data-more is optional
       <div class="ph bw">
         <button data-full="path/to/big.jpg"><img …></button>
       </div>
     </div>

   Keyboard: ← → to browse, Esc to close. Phones: swipe left / right.
   If data-more is set, a last screen links to the full Pic-Time gallery.
   CSS: components/lightbox.css
   ========================================================================== */

export function initLightbox() {
  // 1. Collect the photos of each gallery
  const groups = {};
  document.querySelectorAll('[data-gallery] button[data-full]').forEach((button) => {
    const gallery = button.closest('[data-gallery]');
    const key = gallery.dataset.gallery;
    groups[key] ??= { items: [], more: gallery.dataset.more, title: gallery.dataset.title || '' };
    groups[key].items.push(button);
    button.addEventListener('click', () => open(key, groups[key].items.indexOf(button)));
  });
  if (!Object.keys(groups).length) return;   // no gallery on this page

  // 2. Build the viewer once
  const box = document.createElement('div');
  box.className = 'lb';
  box.setAttribute('role', 'dialog');
  box.setAttribute('aria-modal', 'true');
  box.setAttribute('aria-label', 'Photo en plein écran');
  box.innerHTML = `
    <button class="ctl x" aria-label="Fermer">✕</button>
    <button class="ctl prev" aria-label="Photo précédente">←</button>
    <button class="ctl next" aria-label="Photo suivante">→</button>
    <div class="stage"></div>`;
  document.body.appendChild(box);
  const stage = box.querySelector('.stage');

  let current = { key: null, index: 0 };
  let lastFocus = null;

  // 3. Show the current photo (or the Pic-Time end screen)
  function render() {
    const group = groups[current.key];
    const count = group.items.length;
    const last = group.more ? count : count - 1;   // extra step for the end screen
    if (current.index > last) current.index = 0;
    if (current.index < 0) current.index = last;

    if (current.index === count) {
      stage.innerHTML = `
        <div class="end">
          <p class="cap c-gold"></p>
          <p class="h2">Toutes les photos <span class="it">sur Pic-Time</span></p>
          <a class="br br--gold" target="_blank" rel="noopener">Voir la galerie ↗</a>
        </div>`;
      stage.querySelector('.cap').textContent = group.title;
      stage.querySelector('a').href = group.more;
    } else {
      const button = group.items[current.index];
      const figure = document.createElement('figure');
      const img = document.createElement('img');
      img.src = button.dataset.full;
      img.alt = button.querySelector('img')?.alt || '';
      const caption = document.createElement('figcaption');
      caption.className = 'cap';
      caption.textContent = `${current.index + 1} / ${count}`;
      figure.append(img, caption);
      stage.replaceChildren(figure);
    }
  }

  function open(key, index) {
    lastFocus = document.activeElement;
    current = { key, index };
    render();
    box.classList.add('open');
    document.body.style.overflow = 'hidden';
    box.querySelector('.x').focus();
  }

  function close() {
    box.classList.remove('open');
    document.body.style.overflow = '';
    lastFocus?.focus();   // give focus back to the photo that was clicked
  }

  function step(direction) { current.index += direction; render(); }

  // 4. Controls: buttons, click outside, keyboard, swipe
  box.querySelector('.x').addEventListener('click', close);
  box.querySelector('.prev').addEventListener('click', () => step(-1));
  box.querySelector('.next').addEventListener('click', () => step(1));
  box.addEventListener('click', (e) => { if (e.target === box || e.target === stage) close(); });

  document.addEventListener('keydown', (e) => {
    if (!box.classList.contains('open')) return;
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowLeft') step(-1);
    if (e.key === 'ArrowRight') step(1);
  });

  let touchStartX = null;
  box.addEventListener('touchstart', (e) => { touchStartX = e.touches[0].clientX; }, { passive: true });
  box.addEventListener('touchend', (e) => {
    if (touchStartX === null) return;
    const dx = e.changedTouches[0].clientX - touchStartX;
    if (Math.abs(dx) > 40) step(dx < 0 ? 1 : -1);
    touchStartX = null;
  });
}
