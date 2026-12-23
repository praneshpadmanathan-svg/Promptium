# Character Count Ring (Buttons & Hover)

> A compose box with a ring that fills as you type, turning amber near the limit and red past it.

Source: https://promptium-jet.vercel.app/fx/character-ring.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#character-ring · Library: https://promptium-jet.vercel.app

Tags: css, form, counter, compose

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `LIM`: character limit
- `20`: how close to the limit the warning starts
- `94.25`: ring circumference (2 x pi x r)

## Code

```html
<div class="ta"><div class="tx" aria-label="Message"></div><div class="ft"><span class="ct"></span><svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="15" class="tr"/><circle cx="18" cy="18" r="15" class="pr"/></svg></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ta{width:min(88vw,420px);box-sizing:border-box;padding:18px 18px 12px;border-radius:18px;background:#1c1c1e;box-shadow:inset 0 0 0 1px #ffffff14}
.tx{min-height:104px;font-size:17px;line-height:1.5;color:#f5f5f7;overflow-wrap:break-word}.tx .over{background:#ff453a40;color:#ffb3ae;border-radius:3px}
.tx::after{content:'';display:inline-block;width:2px;height:1.1em;margin-left:1px;vertical-align:-.2em;background:#0a84ff;animation:bl 1s steps(1) infinite}@keyframes bl{50%{opacity:0}}
.ft{display:flex;justify-content:flex-end;align-items:center;gap:10px;margin-top:8px;padding-top:10px;border-top:1px solid #ffffff14}
.ct{font-size:13px;font-variant-numeric:tabular-nums;opacity:0;transition:opacity .3s,color .3s}.warn .ct{opacity:1;color:#ff9f0a}.bad .ct{color:#ff453a}
.ft svg{width:26px;height:26px;transform:rotate(-90deg);transition:transform .45s cubic-bezier(.2,1.6,.4,1)}.warn svg{transform:rotate(-90deg) scale(1.2)}
.ft circle{fill:none;stroke-width:3}.tr{stroke:#ffffff1f}.pr{stroke:#0a84ff;stroke-linecap:round;stroke-dasharray:94.25;stroke-dashoffset:94.25;transition:stroke-dashoffset .2s,stroke .3s}
.warn .pr{stroke:#ff9f0a}.bad .pr{stroke:#ff453a}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const LIM=100,ta=document.querySelector('.ta'),tx=ta.querySelector('.tx'),ct=ta.querySelector('.ct'),pr=ta.querySelector('.pr');
const TEXT='Shipped the new onboarding flow today. Small details, smoother steps, and a calmer first minute for everyone who signs up.';let v='',auto=true;
function draw(){tx.textContent=v.slice(0,LIM);if(v.length>LIM){const s=document.createElement('span');s.className='over';s.textContent=v.slice(LIM);tx.appendChild(s)}
 const n=v.length,left=LIM-n;pr.style.strokeDashoffset=94.25*(1-Math.min(n/LIM,1));ta.classList.toggle('warn',left<=20);ta.classList.toggle('bad',left<0);ct.textContent=left}
addEventListener('keydown',e=>{auto=false;if(e.key==='Backspace')v=v.slice(0,-1);else if(e.key.length===1)v+=e.key;else return;e.preventDefault();draw()});
(function tick(){if(!auto)return;if(v.length<TEXT.length){v=TEXT.slice(0,v.length+1);draw();setTimeout(tick,v.length===TEXT.length?2000:55)}else{v='';draw();setTimeout(tick,600)}})();
</script>
```
