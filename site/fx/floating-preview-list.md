# Floating Preview List (Cursor & Trails)

> Hovering a row of a project index summons a floating preview plate that trails the pointer with lag, leans with its speed and crossfades between rows.

Source: https://promptium-jet.vercel.app/fx/floating-preview-list.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#floating-preview-list · Library: https://promptium-jet.vercel.app

Tags: cursor, hover, list, image-reveal

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.1`: how lazily the preview trails the pointer
- `vx*.8 / 12deg`: lean from horizontal speed and its cap
- `ART plates`: one preview background per row

## Code

```html
<ul class="ls"><li><span class="n">01</span><b>Nocturne</b><em>Watches</em><span class="y">2026</span></li><li><span class="n">02</span><b>Rivière</b><em>High jewellery</em><span class="y">2025</span></li><li><span class="n">03</span><b>Atrium</b><em>Architecture</em><span class="y">2024</span></li><li><span class="n">04</span><b>Ambre</b><em>Fragrance</em><span class="y">2026</span></li><li><span class="n">05</span><b>Lumen</b><em>Lighting</em><span class="y">2023</span></li></ul><div class="pv" aria-hidden="true"><i style="background:radial-gradient(circle at 50% 62%,#ffe7b0 0 10%,#0000 10.5%),linear-gradient(#0000 64%,#2b1c14 64%),linear-gradient(#e6a25e,#b24a3a 60%,#5a2030)"></i><i style="background:linear-gradient(90deg,#0000 22%,#efe3c9 22% 78%,#0000 78%) 0 100%/100% 40% no-repeat,radial-gradient(28% 21% at 50% 60%,#efe3c9 0 99%,#0000 100%),linear-gradient(160deg,#8a4a35,#4a2218)"></i><i style="background:repeating-linear-gradient(90deg,#d8ccb4 0 9%,#b9ab90 9% 10%,#0000 10% 16%),linear-gradient(#0000 82%,#c8bba0 82%),linear-gradient(#f0e6d2,#cdbf9f)"></i><i style="background:radial-gradient(circle at 70% 28%,#fff1d6 0 7%,#0000 7.5%),radial-gradient(140% 70% at 30% 110%,#7a4e2c 0 50%,#0000 51%),radial-gradient(120% 60% at 80% 105%,#a8683b 0 48%,#0000 49%),linear-gradient(#f0c9a0,#d99566)"></i><i style="background:radial-gradient(circle at 60% 40%,#d6cbf0 0 14%,#0000 42%),conic-gradient(from 200deg at 60% 40%,#3a3360,#7c6fb0,#2b2546,#3a3360)"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#0a0a0b;color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}.ls{position:fixed;left:8vw;right:8vw;top:50%;transform:translateY(-50%);margin:0;padding:0;list-style:none}.ls li{display:grid;grid-template-columns:3em 1fr auto 4em;align-items:baseline;gap:12px;padding:2.1vmin 0;border-top:1px solid #ffffff1c;transition:color .5s}.ls li:last-child{border-bottom:1px solid #ffffff1c}.ls b{font:400 clamp(26px,7vmin,62px)/1.05 Georgia,Times New Roman,serif;letter-spacing:-.02em;transition:transform .7s cubic-bezier(.2,.8,.2,1)}.ls em{font-style:normal;font-size:11px;letter-spacing:.25em;text-transform:uppercase;color:#8d867a}.n,.y{font-size:12px;color:#8d867a}.y{text-align:right}.ls.h li{color:#ffffff40}.ls.h li.on{color:#f3eee4}.ls li.on b{transform:translateX(2vw)}.pv{position:fixed;left:0;top:0;width:min(26vw,240px);aspect-ratio:4/5;pointer-events:none;overflow:hidden;opacity:0;transition:opacity .45s;box-shadow:0 30px 60px #000b;z-index:2;will-change:transform}.pv.on{opacity:1}.pv i{position:absolute;inset:0;opacity:0;transform:scale(1.18);transition:opacity .5s,transform .9s cubic-bezier(.2,.8,.2,1)}.pv i.on{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let mx=innerWidth*.6,my=innerHeight/2,auto=true;addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
const ls=document.querySelector('.ls'),rows=[...ls.children],pv=document.querySelector('.pv'),A=[...pv.children];let px=mx,py=my,cur=-1,rot=0;
(function l(t){if(auto){const r=ls.getBoundingClientRect(),s=RM?.3:1;my=r.top+r.height*(.5+.47*Math.sin(t*.00045*s));mx=innerWidth*(.55+.18*Math.sin(t*.0011*s))}
 const el=document.elementFromPoint(mx,my),row=el&&el.closest('.ls li'),i=row?rows.indexOf(row):-1;
 if(i!==cur){cur=i;rows.forEach((r,k)=>r.classList.toggle('on',k===i));ls.classList.toggle('h',i>=0);pv.classList.toggle('on',i>=0);if(i>=0)A.forEach((a,k)=>a.classList.toggle('on',k===i))}
 const nx=px+(mx-px)*.1,vx=nx-px;px=nx;py+=(my-py)*.1;rot+=(Math.max(-12,Math.min(12,vx*.8))-rot)*.1;
 pv.style.transform=`translate(${px.toFixed(1)}px,${py.toFixed(1)}px) translate(-50%,-50%) rotate(${rot.toFixed(2)}deg)`;requestAnimationFrame(l)})(0);
</script>
```
