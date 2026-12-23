# Focus Collection Grid (Buttons & Hover)

> Hovering one tile of a collection grid dims and desaturates its siblings, while the focused plate zooms softly and its caption slides up from below.

Source: https://promptium-jet.vercel.app/fx/focus-collection-grid.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#focus-collection-grid · Library: https://promptium-jet.vercel.app

Tags: css, hover, grid, gallery

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `grayscale(.7) brightness(.5)`: how far siblings recede
- `scale(1.08)`: focused plate zoom
- `1500 (ms)`: auto-demo focus interval

## Code

```html
<div class="g" id="g"><figure class="t"><div style="background:linear-gradient(90deg,#0000 22%,#efe3c9 22% 78%,#0000 78%) 0 100%/100% 40% no-repeat,radial-gradient(28% 21% at 50% 60%,#efe3c9 0 99%,#0000 100%),linear-gradient(160deg,#8a4a35,#4a2218)"></div><figcaption><small>Watches</small>Nocturne</figcaption></figure><figure class="t"><div style="background:radial-gradient(circle at 50% 62%,#ffe7b0 0 10%,#0000 10.5%),linear-gradient(#0000 64%,#2b1c14 64%),linear-gradient(#e6a25e,#b24a3a 60%,#5a2030)"></div><figcaption><small>Jewellery</small>Rivière</figcaption></figure><figure class="t"><div style="background:radial-gradient(circle at 70% 28%,#fff1d6 0 7%,#0000 7.5%),radial-gradient(140% 70% at 30% 110%,#7a4e2c 0 50%,#0000 51%),radial-gradient(120% 60% at 80% 105%,#a8683b 0 48%,#0000 49%),linear-gradient(#f0c9a0,#d99566)"></div><figcaption><small>Architecture</small>Atrium</figcaption></figure><figure class="t"><div style="background:radial-gradient(80% 50% at 20% 30%,#fff 0,#0000 60%),linear-gradient(115deg,#0000 40%,#b8b0a466 41% 42%,#0000 43% 60%,#9c948866 61%,#0000 62%),linear-gradient(160deg,#f2eee8,#d9d2c6)"></div><figcaption><small>Fragrance</small>Ambre</figcaption></figure><figure class="t"><div style="background:radial-gradient(circle at 60% 40%,#d6cbf0 0 14%,#0000 42%),conic-gradient(from 200deg at 60% 40%,#3a3360,#7c6fb0,#2b2546,#3a3360)"></div><figcaption><small>Lighting</small>Lumen</figcaption></figure><figure class="t"><div style="background:radial-gradient(circle at 30% 30%,#f3e7c9 0 5%,#0000 5.5%),repeating-linear-gradient(#0000 0 6px,#ffffff0d 6px 7px),linear-gradient(#0c1424 0 55%,#2a3a58 55% 56%,#0f1b30 56%)"></div><figcaption><small>Objects</small>Marbre</figcaption></figure></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;width:min(86vw,720px)}.t{position:relative;margin:0;aspect-ratio:4/5;overflow:hidden;cursor:pointer;transition:filter .6s,transform .7s cubic-bezier(.2,.8,.2,1)}.t>div{position:absolute;inset:0;transition:transform 1.1s cubic-bezier(.2,.8,.2,1)}.t::after{content:'';position:absolute;inset:0;background:linear-gradient(#0000 45%,#000b);opacity:0;transition:opacity .6s}.t figcaption{position:absolute;left:12px;right:12px;bottom:12px;z-index:1;color:#f3eee4;font:400 clamp(13px,2.4vmin,18px) Georgia,serif;transform:translateY(140%);transition:transform .7s cubic-bezier(.2,.8,.2,1)}.t small{display:block;font:500 8px system-ui;letter-spacing:.3em;text-transform:uppercase;color:#e2c58f;margin-bottom:4px}.g:is(:hover,.h) .t:not(:hover,.f){filter:grayscale(.7) brightness(.5);transform:scale(.97)}.t:is(:hover,.f)>div{transform:scale(1.08)}.t:is(:hover,.f) figcaption{transform:none}.t:is(:hover,.f)::after{opacity:1}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const g=document.getElementById('g'),T=[...g.children];let k=0;const it=setInterval(()=>{g.classList.add('h');T.forEach((t,i)=>t.classList.toggle('f',i===k%T.length));k++},1500);
addEventListener('pointermove',()=>{clearInterval(it);g.classList.remove('h');T.forEach(t=>t.classList.remove('f'))},{once:true});
</script>
```
