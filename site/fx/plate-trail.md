# Gallery Plate Trail (Cursor & Trails)

> Moving the pointer lays down a trail of small framed art plates that bloom in, linger and fade, like a gallery wall being hung.

Source: https://promptium-jet.vercel.app/fx/plate-trail.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#plate-trail · Library: https://promptium-jet.vercel.app

Tags: cursor, image-trail, gallery, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `85 (px)`: distance travelled before the next plate drops
- `ART backgrounds`: replace with your own images
- `duration 1700`: how long each plate lingers

## Code

```html
<h1 class="t">Atelier<br><em>de lumière</em></h1><i class="pl" style="background:radial-gradient(circle at 70% 28%,#fff1d6 0 7%,#0000 7.5%),radial-gradient(140% 70% at 30% 110%,#7a4e2c 0 50%,#0000 51%),radial-gradient(120% 60% at 80% 105%,#a8683b 0 48%,#0000 49%),linear-gradient(#f0c9a0,#d99566)"></i><i class="pl" style="background:radial-gradient(circle at 30% 30%,#f3e7c9 0 5%,#0000 5.5%),repeating-linear-gradient(#0000 0 6px,#ffffff0d 6px 7px),linear-gradient(#0c1424 0 55%,#2a3a58 55% 56%,#0f1b30 56%)"></i><i class="pl" style="background:linear-gradient(90deg,#0000 22%,#efe3c9 22% 78%,#0000 78%) 0 100%/100% 40% no-repeat,radial-gradient(28% 21% at 50% 60%,#efe3c9 0 99%,#0000 100%),linear-gradient(160deg,#8a4a35,#4a2218)"></i><i class="pl" style="background:radial-gradient(80% 50% at 20% 30%,#fff 0,#0000 60%),linear-gradient(115deg,#0000 40%,#b8b0a466 41% 42%,#0000 43% 60%,#9c948866 61%,#0000 62%),linear-gradient(160deg,#f2eee8,#d9d2c6)"></i><i class="pl" style="background:repeating-linear-gradient(45deg,#ffffff0a 0 2px,#0000 2px 8px),radial-gradient(circle at 30% 20%,#3d7a5e,#0f2a20 70%)"></i><i class="pl" style="background:radial-gradient(circle at 50% 62%,#ffe7b0 0 10%,#0000 10.5%),linear-gradient(#0000 64%,#2b1c14 64%),linear-gradient(#e6a25e,#b24a3a 60%,#5a2030)"></i><i class="pl" style="background:radial-gradient(circle at 60% 40%,#d6cbf0 0 14%,#0000 42%),conic-gradient(from 200deg at 60% 40%,#3a3360,#7c6fb0,#2b2546,#3a3360)"></i><i class="pl" style="background:repeating-linear-gradient(90deg,#d8ccb4 0 9%,#b9ab90 9% 10%,#0000 10% 16%),linear-gradient(#0000 82%,#c8bba0 82%),linear-gradient(#f0e6d2,#cdbf9f)"></i><i class="pl" style="background:radial-gradient(circle at 70% 28%,#fff1d6 0 7%,#0000 7.5%),radial-gradient(140% 70% at 30% 110%,#7a4e2c 0 50%,#0000 51%),radial-gradient(120% 60% at 80% 105%,#a8683b 0 48%,#0000 49%),linear-gradient(#f0c9a0,#d99566)"></i><i class="pl" style="background:radial-gradient(circle at 30% 30%,#f3e7c9 0 5%,#0000 5.5%),repeating-linear-gradient(#0000 0 6px,#ffffff0d 6px 7px),linear-gradient(#0c1424 0 55%,#2a3a58 55% 56%,#0f1b30 56%)"></i><i class="pl" style="background:linear-gradient(90deg,#0000 22%,#efe3c9 22% 78%,#0000 78%) 0 100%/100% 40% no-repeat,radial-gradient(28% 21% at 50% 60%,#efe3c9 0 99%,#0000 100%),linear-gradient(160deg,#8a4a35,#4a2218)"></i><i class="pl" style="background:radial-gradient(80% 50% at 20% 30%,#fff 0,#0000 60%),linear-gradient(115deg,#0000 40%,#b8b0a466 41% 42%,#0000 43% 60%,#9c948866 61%,#0000 62%),linear-gradient(160deg,#f2eee8,#d9d2c6)"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#0a0a0b;color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}.t{position:fixed;inset:0;margin:0;display:grid;place-content:center;text-align:center;font:400 13vmin/.95 Georgia,Times New Roman,serif;letter-spacing:-.02em;color:#efe7d8;pointer-events:none}.t em{font-size:.42em;color:#c9a96e}.pl{position:fixed;left:0;top:0;width:min(24vw,170px);aspect-ratio:3/4;opacity:0;pointer-events:none;box-shadow:0 24px 50px #0009;outline:1px solid #ffffff22;outline-offset:-7px;will-change:transform,opacity}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const pl=[...document.querySelectorAll('.pl')];let k=0,lx=-999,ly=-999;
(function l(t){pt(t);if(Math.hypot(mx-lx,my-ly)>(RM?220:85)){lx=mx;ly=my;const e=pl[k++%pl.length],r=(Math.random()-.5)*14;e.style.left=mx+'px';e.style.top=my+'px';e.style.zIndex=k;e.getAnimations().forEach(a=>a.cancel());
 const f=`translate(-50%,-50%) rotate(${(r*.4).toFixed(1)}deg)`;e.animate([{opacity:0,transform:`translate(-50%,-50%) scale(.7) rotate(${r.toFixed(1)}deg)`},{opacity:1,transform:f+' scale(1)',offset:.22},{opacity:1,transform:f+' scale(1)',offset:.7},{opacity:0,transform:f+' scale(.88)'}],{duration:RM?900:1700,easing:'cubic-bezier(.2,.8,.2,1)',fill:'forwards'})}
 requestAnimationFrame(l)})(0);
</script>
```
