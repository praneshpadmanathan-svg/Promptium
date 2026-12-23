# Colorway Scroll (Scroll)

> A glass flacon stays pinned at centre while scrolling blends it through four fragrance colorways, its liquid, the room and the name changing together.

Source: https://promptium-jet.vercel.app/fx/colorway-scroll.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#colorway-scroll · Library: https://promptium-jet.vercel.app

Tags: scroll, sticky, product, perfume

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `CW`: colorway names, liquid and room colors
- `smoothstep s`: blend curve between colorways
- `420vh`: scroll length

## Code

```html
<div class="w" id="w"><div class="pin" id="pin"><div class="fl" id="fl"><i class="cap"></i><i class="neck"></i><div class="gl"><i class="lq"></i><span class="lab">Atelier<br><b>12</b></span></div><i class="flr"></i></div><div class="nm"><small class="kk">Eau de parfum</small><div class="win"><ul id="nm"><li>Rose de mai</li><li>Ambre gris</li><li>Vétiver</li><li>Iris pallida</li></ul></div></div></div></div><footer class="ft">Four moods, one bottle.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0a0a0b;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.w{height:420vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;display:grid;place-items:center;background:var(--bg,#2a1418);--lq:#e8a4a6}.fl{position:relative;width:min(28vmin,190px);height:min(46vmin,310px);will-change:transform}.cap{position:absolute;left:30%;right:30%;top:0;height:16%;border-radius:4px;background:linear-gradient(90deg,#121212,#4b4b4b 40%,#0c0c0c)}.neck{position:absolute;left:38%;right:38%;top:15%;height:9%;background:linear-gradient(90deg,#9e7c3e,#f0dca8,#a7823f)}.gl{position:absolute;left:0;right:0;bottom:0;height:77%;border-radius:16%/11%;background:linear-gradient(90deg,#ffffff38,#ffffff08 30%,#ffffff14 70%,#ffffff40);box-shadow:inset 0 0 0 1px #ffffff55,0 40px 70px #0007;overflow:hidden}.lq{position:absolute;left:0;right:0;bottom:0;height:74%;background:linear-gradient(var(--lq),color-mix(in srgb,var(--lq),#000 40%))}.lq::before{content:'';position:absolute;left:-10%;right:-10%;top:-6px;height:12px;border-radius:50%;background:color-mix(in srgb,var(--lq),#fff 35%);animation:sl 5s ease-in-out infinite alternate}@keyframes sl{to{transform:rotate(2deg) translateY(2px)}}.lab{position:absolute;left:22%;right:22%;top:30%;padding:10px 0;background:#f6f0e4;color:#2a2016;text-align:center;font:400 9px/1.6 system-ui;letter-spacing:.3em;text-transform:uppercase}.lab b{font:400 22px/1 Georgia,Times New Roman,serif;letter-spacing:0}.flr{position:absolute;left:-30%;right:-30%;bottom:-6%;height:12%;border-radius:50%;background:radial-gradient(closest-side,#0008,#0000);z-index:-1}.nm{position:absolute;left:7vw;bottom:10vh;color:#f3eee4}.win{height:1.15em;overflow:hidden;font:400 6vmin/1.15 Georgia,Times New Roman,serif}.win ul{margin:0;padding:0;list-style:none;transition:transform .8s cubic-bezier(.2,.8,.2,1)}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const prog=w=>cl((scrollY-w.offsetTop)/Math.max(1,w.offsetHeight-innerHeight));const CW=[["#e8a4a6", "#2a1418"], ["#d8a25c", "#1d140a"], ["#8fa67a", "#111a12"], ["#a9a2d8", "#14131f"]];const w=document.getElementById('w'),pin=document.getElementById('pin'),fl=document.getElementById('fl'),nm=document.getElementById('nm');let ci=-1;
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mix=(a,b,t)=>{const A=hx(a),B=hx(b);return 'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*t)).join(',')+')'};
function u(){const k=prog(w),f=k*(CW.length-1),i=Math.min(CW.length-2,Math.floor(f)),t=f-i,s=t*t*(3-2*t);pin.style.setProperty('--lq',mix(CW[i][0],CW[i+1][0],s));pin.style.setProperty('--bg',mix(CW[i][1],CW[i+1][1],s));
 fl.style.transform=`rotate(${(Math.sin(k*Math.PI*3)*4).toFixed(2)}deg) translateY(${(Math.sin(k*Math.PI*6)*6).toFixed(1)}px)`;const r=Math.round(f);if(r!==ci){ci=r;nm.style.transform=`translateY(${-r*1.15}em)`}}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
