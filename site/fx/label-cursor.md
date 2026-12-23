# Label Cursor (Cursor & Trails)

> A small dot cursor that swells into a labeled disc reading View whenever it passes over a card.

Source: https://promptium-jet.vercel.app/fx/label-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#label-cursor · Library: https://promptium-jet.vercel.app

Tags: css, cursor, hover, cards

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.cd selector`: which elements trigger the label
- `84px`: expanded disc size
- `View`: label text

## Code

```html
<div class="g"><a class="cd" href="#" style="--a:#5e5ce6;--b:#0a84ff"></a><a class="cd" href="#" style="--a:#ff375f;--b:#ff9f0a"></a><a class="cd" href="#" style="--a:#30d158;--b:#64d2ff"></a><a class="cd" href="#" style="--a:#bf5af2;--b:#ff375f"></a></div><div class="cur" aria-hidden="true"><span>View</span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
html,body{cursor:none}.g{display:grid;grid-template-columns:repeat(2,min(38vw,200px,30vh));gap:14px}
.cd{display:block;aspect-ratio:4/3;border-radius:18px;background:linear-gradient(135deg,var(--a),var(--b));cursor:none;transition:transform .5s cubic-bezier(.2,.8,.2,1)}.cd.hot{transform:scale(.97)}
.cur{position:fixed;left:0;top:0;z-index:9;width:12px;height:12px;margin:-6px 0 0 -6px;border-radius:50%;background:#f5f5f7;display:grid;place-items:center;pointer-events:none;transition:width .45s cubic-bezier(.2,.8,.2,1),height .45s cubic-bezier(.2,.8,.2,1),margin .45s cubic-bezier(.2,.8,.2,1)}
.cur span{font-size:13px;font-weight:600;color:#1d1d1f;opacity:0;transform:scale(.5);transition:opacity .3s,transform .45s cubic-bezier(.2,.8,.2,1)}
.cur.big{width:84px;height:84px;margin:-42px 0 0 -42px}.cur.big span{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const cur=document.querySelector('.cur'),cds=[...document.querySelectorAll('.cd')];let cx=mx,cy=my;cds.forEach(a=>a.addEventListener('click',e=>e.preventDefault()));
(function l(t){pt(t);cx+=(mx-cx)*.22;cy+=(my-cy)*.22;cur.style.transform=`translate(${cx}px,${cy}px)`;const el=document.elementFromPoint(mx,my),hot=el&&el.closest('.cd');
 cur.classList.toggle('big',!!hot);cds.forEach(c=>c.classList.toggle('hot',c===hot));requestAnimationFrame(l)})(0);
</script>
```
