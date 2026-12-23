# Badge Odometer (Buttons & Hover)

> A notification badge whose number rolls like an odometer and bumps each time the count changes.

Source: https://promptium-jet.vercel.app/fx/badge-odometer.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#badge-odometer · Library: https://promptium-jet.vercel.app

Tags: css, badge, counter, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `22px`: badge height; also the roll step
- `#ff3b30`: badge color
- `set(n)`: call with the new count

## Code

```html
<button class="ib" aria-label="Inbox"><svg viewBox="0 0 24 24"><path d="M3 13l2.5-7.5A2 2 0 0 1 7.4 4h9.2a2 2 0 0 1 1.9 1.5L21 13v5a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M3 13h5l1.5 2.5h5L16 13h5"/></svg><span class="bg"><span class="d"></span><span class="d"></span></span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ib{all:unset;cursor:pointer;position:relative;width:64px;height:64px;border-radius:18px;display:grid;place-items:center;background:#1c1c1e;box-shadow:inset 0 0 0 1px #ffffff14;transition:transform .15s,background .2s}
.ib:hover{background:#2c2c2e}.ib:active{transform:scale(.94)}
.ib svg{width:28px;height:28px;fill:none;stroke:#f5f5f7;stroke-width:1.6;stroke-linejoin:round}
.bg{position:absolute;top:-7px;right:-7px;display:flex;justify-content:center;height:22px;min-width:22px;padding:0 6px;box-sizing:border-box;border-radius:11px;background:#ff3b30;color:#fff;font-size:13px;font-weight:700;line-height:22px;font-variant-numeric:tabular-nums;box-shadow:0 0 0 3px #0b0b0d;overflow:hidden;transition:transform .35s cubic-bezier(.2,1.6,.4,1)}
.bg.bump{animation:bm .5s cubic-bezier(.2,1.6,.4,1)}@keyframes bm{30%{transform:scale(1.28)}}.bg.hide{transform:scale(0)}
.d{width:.62em;height:22px;overflow:hidden;transition:width .35s cubic-bezier(.2,.8,.2,1)}.d.z{width:0}
.d i{display:block;font-style:normal;text-align:center;transition:transform .6s cubic-bezier(.2,.9,.2,1)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const b=document.querySelector('.bg'),ds=[...b.querySelectorAll('.d')];ds.forEach(d=>d.innerHTML='<i>'+[...'0123456789'].join('<br>')+'</i>');
function set(v){const t=Math.floor(v/10)%10,o=v%10;ds[0].classList.toggle('z',t===0);ds[0].firstChild.style.transform=`translateY(${-t*22}px)`;ds[1].firstChild.style.transform=`translateY(${-o*22}px)`;
 b.classList.toggle('hide',v===0);b.classList.remove('bump');void b.offsetWidth;if(v)b.classList.add('bump')}
let n=3;set(n);document.querySelector('.ib').addEventListener('click',()=>{clearInterval(it);n=0;set(0)});
const it=setInterval(()=>{n=n>24?1:n+1+Math.floor(Math.random()*3);set(n)},1400);
</script>
```
