# Selectable Cards (Buttons & Hover)

> Option cards that gain a blue ring and a springy check badge when chosen while the others step back.

Source: https://promptium-jet.vercel.app/fx/selectable-cards.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#selectable-cards · Library: https://promptium-jet.vercel.app

Tags: css, card, select, form

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `#0071e3`: ring and badge color
- `opacity:.65`: dimming of unselected options
- `cubic-bezier(.2,1.6,.4,1)`: badge spring

## Code

```html
<div class="ops"><button class="op" aria-pressed="false"><span class="ck"><svg viewBox="0 0 12 12"><path d="M2.5 6.2l2.3 2.3L9.5 3.8"/></svg></span><b>Starter</b><small>1 seat</small><em>Free</em></button><button class="op" aria-pressed="false"><span class="ck"><svg viewBox="0 0 12 12"><path d="M2.5 6.2l2.3 2.3L9.5 3.8"/></svg></span><b>Standard</b><small>5 seats</small><em>$9</em></button><button class="op" aria-pressed="false"><span class="ck"><svg viewBox="0 0 12 12"><path d="M2.5 6.2l2.3 2.3L9.5 3.8"/></svg></span><b>Team</b><small>Unlimited</small><em>$19</em></button></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ops{display:grid;grid-template-columns:repeat(3,minmax(0,140px));gap:12px;width:min(92vw,460px);justify-content:center}
.op{all:unset;cursor:pointer;position:relative;padding:18px 16px;border-radius:16px;background:#fff;box-shadow:inset 0 0 0 1px #d2d2d7;display:flex;flex-direction:column;gap:4px;transition:box-shadow .3s,transform .35s cubic-bezier(.2,.8,.2,1),opacity .3s}
.op:hover{box-shadow:inset 0 0 0 1px #86868b}.op:active{transform:scale(.97)}.op:focus-visible{outline:2px solid #0071e3;outline-offset:2px}
.op b{font-size:16px}.op small{color:#86868b;font-size:13px}.op em{font-style:normal;font-size:22px;font-weight:700;margin-top:10px}
.op.on{box-shadow:inset 0 0 0 2px #0071e3,0 8px 24px #0071e31f}
.ck{position:absolute;top:12px;right:12px;width:22px;height:22px;border-radius:50%;background:#0071e3;display:grid;place-items:center;transform:scale(0);transition:transform .45s cubic-bezier(.2,1.6,.4,1)}
.ck svg{width:12px;height:12px;fill:none;stroke:#fff;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:12;stroke-dashoffset:12;transition:stroke-dashoffset .3s .15s}
.op.on .ck{transform:scale(1)}.op.on .ck svg{stroke-dashoffset:0}.ops:has(.on) .op:not(.on){opacity:.65}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const ops=[...document.querySelectorAll('.op')];let k=1;function sel(i){k=i;ops.forEach((o,j)=>{o.classList.toggle('on',j===i);o.setAttribute('aria-pressed',j===i)})}
ops.forEach((o,i)=>o.addEventListener('click',()=>sel(i)));sel(1);const it=setInterval(()=>sel((k+1)%ops.length),1500);addEventListener('pointerdown',()=>clearInterval(it),{once:true});
</script>
```
