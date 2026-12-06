/* ==========================================================================
   LANGUAGE SWITCH — remember the visitor's choice when they click FR | EN.
   A small script in each page's <head> reads this choice and otherwise
   follows the browser's language (French browser → French, other → English).
   ========================================================================== */

export function initLangSwitch() {
  document.querySelectorAll('a[data-lang]').forEach((a) => {
    a.addEventListener('click', () => {
      try { localStorage.setItem('afmob-lang', a.dataset.lang); } catch (e) { /* storage blocked: link still works */ }
    });
  });
}
