# Rotating Seal Button (Buttons & Hover)

> A circular seal of engraved lettering slowly turns around an arrow; on hover it spins faster, the centre fills with gold and the whole badge leans magnetically toward the pointer.

Source: https://promptium-jet.vercel.app/fx/rotating-seal-button.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#rotating-seal-button · Library: https://promptium-jet.vercel.app

Tags: svg, textpath, magnetic, button

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.35 / 2.4`: resting and hover spin speed (deg per frame)
- `.22 / 180px`: magnetic pull and its reach
- `textPath`: the engraved phrase

## Code

```html
<a class="seal" href="#" id="sl" aria-label="Book a private viewing"><svg viewBox="0 0 200 200" aria-hidden="true"><defs><path id="cpth" d="M100,100 m-74,0 a74,74 0 1,1 148,0 a74,74 0 1,1 -148,0"/></defs><circle cx="100" cy="100" r="96" fill="none" stroke="#c9a96e33"/><g id="rg"><text font-size="12.5" fill="#e2c58f" font-family="system-ui,sans-serif" letter-spacing="3"><textPath href="#cpth" textLength="458" lengthAdjust="spacing">BOOK A PRIVATE VIEWING · BOOK A PRIVATE VIEWING ·</textPath></text></g></svg><span class="ct"><svg viewBox="0 0 24 24"><path d="M6 18L18 6M9 6h9v9"/></svg></span></a>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.seal{position:relative;display:block;width:200px;height:200px;border-radius:50%;will-change:transform}.seal>svg{position:absolute;inset:0;width:100%;height:100%}.ct{position:absolute;left:50%;top:50%;width:84px;height:84px;margin:-42px;border-radius:50%;box-shadow:inset 0 0 0 1px #c9a96e;display:grid;place-items:center;transition:background .5s,transform .6s cubic-bezier(.2,.8,.2,1)}.ct svg{width:26px;fill:none;stroke:#e2c58f;stroke-width:1.4;transition:transform .6s cubic-bezier(.2,.8,.2,1),stroke .5s}.seal:hover .ct,.seal.demo .ct{background:#c9a96e;transform:scale(1.06)}.seal:hover .ct svg,.seal.demo .ct svg{stroke:#14100a;transform:rotate(45deg)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const sl=document.getElementById('sl'),rg=document.getElementById('rg');let a=0,v=.35,tx=0,ty=0,cx=0,cy=0;
const it=setInterval(()=>sl.classList.toggle('demo'),1900);addEventListener('pointermove',e=>{clearInterval(it);sl.classList.remove('demo');const r=sl.getBoundingClientRect(),dx=e.clientX-(r.left+r.width/2-cx),dy=e.clientY-(r.top+r.height/2-cy),d=Math.hypot(dx,dy);if(d<180){tx=dx*.22;ty=dy*.22}else{tx=0;ty=0}});
(function l(){const hv=sl.matches(':hover')||sl.classList.contains('demo');v+=((hv?2.4:.35)-v)*.05;a=(a+v*(RM?.2:1))%360;rg.setAttribute('transform',`rotate(${a.toFixed(2)} 100 100)`);cx+=(tx-cx)*.12;cy+=(ty-cy)*.12;sl.style.transform=`translate(${cx.toFixed(2)}px,${cy.toFixed(2)}px)`;requestAnimationFrame(l)})();
</script>
```
