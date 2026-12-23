# Colonnade Light (Cursor & Trails)

> A lantern follows the pointer along a dark colonnade; each fluted column is lit on the side facing the light and a warm pool glows on the floor.

Source: https://promptium-jet.vercel.app/fx/colonnade-light.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#colonnade-light · Library: https://promptium-jet.vercel.app

Tags: cursor, lighting, architecture, css-vars

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `W*.18`: how far the lantern's light reaches
- `62% / 48%`: maximum lightness of lit faces and fronts
- `9 columns`: number of .col elements

## Code

```html
<div class="row"><i class="col"><b></b></i><i class="col"><b></b></i><i class="col"><b></b></i><i class="col"><b></b></i><i class="col"><b></b></i><i class="col"><b></b></i><i class="col"><b></b></i><i class="col"><b></b></i><i class="col"><b></b></i></div><div class="floor"></div><div class="pool"></div><p class="cap">The Colonnade</p>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#0a0a0b;color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}.row{position:fixed;left:6vw;right:6vw;top:16vh;height:56vh;display:flex;justify-content:space-between;z-index:1}.row::before{content:'';position:absolute;left:-3vw;right:-3vw;top:-5vh;height:3.4vh;background:linear-gradient(90deg,#1a1713,#3a332a var(--lx,50%),#1a1713);box-shadow:0 2vh 0 -1vh #12100d}.col{position:relative;width:5vw;max-width:56px;height:100%;background:linear-gradient(90deg,hsl(36 18% calc(6% + var(--a,0)*62%)),hsl(36 16% calc(6% + var(--m,0)*48%)) 50%,hsl(36 18% calc(6% + var(--b,0)*62%)))}.col::before{content:'';position:absolute;inset:0;background:repeating-linear-gradient(90deg,#0000 0 5px,#0000002a 5px 7px)}.col b{position:absolute;top:-1.6vh;left:-12%;right:-12%;height:1.6vh;background:hsl(36 18% calc(8% + var(--m,0)*52%))}.col::after{content:'';position:absolute;bottom:-1.6vh;left:-14%;right:-14%;height:1.6vh;background:hsl(36 18% calc(6% + var(--m,0)*40%))}.floor{position:fixed;left:0;right:0;top:73.6vh;bottom:0;background:linear-gradient(#1c1915,#0b0a09)}.pool{position:fixed;left:0;top:73.6vh;width:70vw;height:18vh;margin-left:-35vw;border-radius:50%;background:radial-gradient(closest-side,#f1d9a640,transparent);pointer-events:none}.cap{position:fixed;left:0;right:0;bottom:6vh;margin:0;text-align:center;font:italic 400 3.4vmin Georgia,Times New Roman,serif;color:#8c8273;z-index:2}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const C=[...document.querySelectorAll('.col')],pool=document.querySelector('.pool'),row=document.querySelector('.row');let lx=mx,ly=my;
(function l(t){pt(t);lx+=(mx-lx)*.08;ly+=(my-ly)*.08;const W=innerWidth,H=innerHeight,k=.6+.4*(1-Math.min(1,Math.max(0,ly/H)));
 C.forEach(c=>{const r=c.getBoundingClientRect(),dx=r.left+r.width/2-lx,i=Math.exp(-(dx*dx)/(2*(W*.18)**2))*k,s=Math.max(-1,Math.min(1,dx/(W*.08)));
  c.style.setProperty('--a',(i*(.3+.7*Math.max(0,s))).toFixed(3));c.style.setProperty('--b',(i*(.3+.7*Math.max(0,-s))).toFixed(3));c.style.setProperty('--m',(i*.7).toFixed(3))});
 row.style.setProperty('--lx',(lx/W*100).toFixed(1)+'%');pool.style.transform=`translateX(${lx}px)`;pool.style.opacity=k;requestAnimationFrame(l)})(0);
</script>
```
