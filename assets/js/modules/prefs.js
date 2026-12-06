/* Shared checks about the visitor's device, used by several modules. */

/** True if the visitor asked their device to reduce motion. */
export const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/** True on touch screens (phones, tablets): no mouse hover. */
export const isTouch = window.matchMedia('(hover: none)').matches;

/** Matches the phone layout breakpoint used in the CSS (820px). */
export const phoneQuery = window.matchMedia('(max-width: 820px)');
