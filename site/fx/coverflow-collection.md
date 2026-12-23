# Coverflow Collection (3D)

> Collection plates arranged in a coverflow: the focused plate faces you with a soft floor reflection while the rest fan back in perspective; it advances on its own and on click or arrow keys.

Source: https://promptium-jet.vercel.app/fx/coverflow-collection.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#coverflow-collection · Library: https://promptium-jet.vercel.app

Tags: css, 3d, carousel, gallery

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `58deg / 7.5vmin`: side plate angle and spacing
- `2200 (ms)`: auto-advance interval
- `-webkit-box-reflect`: floor reflection (WebKit/Blink)

## Code

```html
<div class="cf"><div class="cd" style="background:radial-gradient(circle at 70% 28%,#fff1d6 0 7%,#0000 7.5%),radial-gradient(140% 70% at 30% 110%,#7a4e2c 0 50%,#0000 51%),radial-gradient(120% 60% at 80% 105%,#a8683b 0 48%,#0000 49%),linear-gradient(#f0c9a0,#d99566)" data-i="0"></div><div class="cd" style="background:radial-gradient(circle at 50% 62%,#ffe7b0 0 10%,#0000 10.5%),linear-gradient(#0000 64%,#2b1c14 64%),linear-gradient(#e6a25e,#b24a3a 60%,#5a2030)" data-i="1"></div><div class="cd" style="background:linear-gradient(90deg,#0000 22%,#efe3c9 22% 78%,#0000 78%) 0 100%/100% 40% no-repeat,radial-gradient(28% 21% at 50% 60%,#efe3c9 0 99%,#0000 100%),linear-gradient(160deg,#8a4a35,#4a2218)" data-i="2"></div><div class="cd" style="background:repeating-linear-gradient(90deg,#d8ccb4 0 9%,#b9ab90 9% 10%,#0000 10% 16%),linear-gradient(#0000 82%,#c8bba0 82%),linear-gradient(#f0e6d2,#cdbf9f)" data-i="3"></div><div class="cd" style="background:repeating-linear-gradient(45deg,#ffffff0a 0 2px,#0000 2px 8px),radial-gradient(circle at 30% 20%,#3d7a5e,#0f2a20 70%)" data-i="4"></div><div class="cd" style="background:radial-gradient(circle at 30% 30%,#f3e7c9 0 5%,#0000 5.5%),repeating-linear-gradient(#0000 0 6px,#ffffff0d 6px 7px),linear-gradient(#0c1424 0 55%,#2a3a58 55% 56%,#0f1b30 56%)" data-i="5"></div><div class="cd" style="background:radial-gradient(circle at 60% 40%,#d6cbf0 0 14%,#0000 42%),conic-gradient(from 200deg at 60% 40%,#3a3360,#7c6fb0,#2b2546,#3a3360)" data-i="6"></div><div class="cd" style="background:radial-gradient(80% 50% at 20% 30%,#fff 0,#0000 60%),linear-gradient(115deg,#0000 40%,#b8b0a466 41% 42%,#0000 43% 60%,#9c948866 61%,#0000 62%),linear-gradient(160deg,#f2eee8,#d9d2c6)" data-i="7"></div><div class="cd" style="background:radial-gradient(circle at 70% 28%,#fff1d6 0 7%,#0000 7.5%),radial-gradient(140% 70% at 30% 110%,#7a4e2c 0 50%,#0000 51%),radial-gradient(120% 60% at 80% 105%,#a8683b 0 48%,#0000 49%),linear-gradient(#f0c9a0,#d99566)" data-i="8"></div></div><p class="ti" id="ti"></p>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 30%,#1d1a16,#070605 70%);color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.cf{position:relative;width:100vw;height:64vh;perspective:1100px;transform-style:preserve-3d}.cd{position:absolute;left:50%;top:50%;width:min(34vmin,230px);aspect-ratio:3/4;transform:translate(-50%,-50%);box-shadow:0 30px 60px #0009;transition:transform .9s cubic-bezier(.2,.8,.2,1),filter .9s;-webkit-box-reflect:below 4px linear-gradient(#0000 62%,#0005);cursor:pointer;outline:1px solid #ffffff1f;outline-offset:-8px}.ti{position:fixed;left:0;right:0;bottom:7vh;margin:0;text-align:center;font:italic 400 3.4vmin Georgia,serif;color:#efe6d4}.ti small{display:block;font:500 10px system-ui;font-style:normal;letter-spacing:.35em;color:#c9a96e;margin-bottom:6px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const T=["Nocturne", "Arcade", "Marbre", "Jardin", "Lumen", "Ambre", "Iris", "Couchant", "Atrium"];const C2=[...document.querySelectorAll('.cd')],ti=document.getElementById('ti'),N=C2.length;let cur=4,dir=1,au=true;
function lay(){C2.forEach((c,i)=>{const o=i-cur,a=Math.abs(o),s=Math.sign(o);c.style.transform=o===0?'translate(-50%,-50%) translateZ(140px)':`translate(-50%,-50%) translateX(${s*(15+a*7.5)}vmin) translateZ(${-a*50}px) rotateY(${-s*58}deg)`;c.style.zIndex=50-a;c.style.filter=`brightness(${(1-Math.min(a,4)*.16).toFixed(2)})`});ti.innerHTML='<small>N\u00ba 0'+(cur+1)+'</small>'+T[cur]}
lay();setInterval(()=>{if(!au)return;if(cur+dir<0||cur+dir>=N)dir=-dir;cur+=dir;lay()},2200);
addEventListener('pointermove',()=>au=false,{once:true});C2.forEach((c,i)=>c.addEventListener('click',()=>{au=false;cur=i;lay()}));addEventListener('keydown',e=>{if(e.key==='ArrowRight'&&cur<N-1){au=false;cur++;lay()}if(e.key==='ArrowLeft'&&cur>0){au=false;cur--;lay()}});
</script>
```
