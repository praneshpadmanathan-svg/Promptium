# Perfume Drop (Loaders)

> A single amber drop gathers at a gold nozzle, falls, and lands in a still pool, sending out two slow rings.

Source: https://promptium-jet.vercel.app/fx/perfume-drop-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#perfume-drop-loader · Library: https://promptium-jet.vercel.app

Tags: loader, svg, perfume, drop

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `2.6s`: one drop cycle
- `38% / 62%`: when the drop is full and when it lands
- `#e0a95c`: liquid tint

## Code

```html
<svg viewBox="0 0 200 200" width="200"><defs><radialGradient id="dg" cx=".35" cy=".35"><stop offset="0" stop-color="#fff3d6"/><stop offset=".5" stop-color="#e0a95c"/><stop offset="1" stop-color="#9a5f22"/></radialGradient><linearGradient id="pl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0a95c" stop-opacity=".55"/><stop offset="1" stop-color="#7a4a1a" stop-opacity=".1"/></linearGradient></defs><rect x="88" y="10" width="24" height="18" rx="3" fill="#c9a96e"/><rect x="96" y="27" width="8" height="8" fill="#a7823f"/><ellipse cx="100" cy="160" rx="70" ry="9" fill="url(#pl)"/><ellipse class="rp" cx="100" cy="160" rx="40" ry="5" fill="none" stroke="#f0c88a"/><ellipse class="rp r2" cx="100" cy="160" rx="40" ry="5" fill="none" stroke="#f0c88a"/><path class="dp" d="M100 35 C 92 47, 92 56, 100 58 C 108 56, 108 47, 100 35 Z" fill="url(#dg)"/><circle class="sp s1" cx="100" cy="158" r="2" fill="#f0c88a"/><circle class="sp s2" cx="100" cy="158" r="1.6" fill="#f0c88a"/></svg>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#120d09;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
svg{display:block;max-width:70vw;height:auto}.dp,.rp,.sp{transform-box:fill-box}.dp{transform-origin:50% 0;animation:dp 2.6s infinite}.rp{transform-origin:50% 50%;opacity:0;animation:rp 2.6s infinite}.r2{animation-delay:.35s}.sp{opacity:0;animation:sp 2.6s infinite}.s2{animation-name:sp2}@keyframes dp{0%{transform:translateY(0) scale(0);opacity:1;animation-timing-function:cubic-bezier(.3,.7,.4,1)}38%{transform:translateY(0) scale(1)}46%{transform:translateY(0) scale(.96,1.12);animation-timing-function:cubic-bezier(.5,0,.9,.6)}62%{transform:translateY(96px) scale(.88,1.18);opacity:1}63%,100%{transform:translateY(96px);opacity:0}}@keyframes rp{0%,62%{transform:scale(.2);opacity:0}66%{opacity:.9}100%{transform:scale(1.7);opacity:0}}@keyframes sp{0%,62%{transform:translate(0,0);opacity:0}64%{opacity:1}80%{transform:translate(-14px,-18px);opacity:.8}92%,100%{transform:translate(-20px,0);opacity:0}}@keyframes sp2{0%,62%{transform:translate(0,0);opacity:0}64%{opacity:1}80%{transform:translate(12px,-14px);opacity:.8}92%,100%{transform:translate(17px,0);opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
