# Facade Shadow Study (Scroll)

> Scrolling moves the sun across a classical portico from dawn to dusk: shadows of the columns swing and stretch across the plaza while the sky changes hour by hour.

Source: https://promptium-jet.vercel.app/fx/facade-shadow-study.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#facade-shadow-study · Library: https://promptium-jet.vercel.app

Tags: scroll, svg, lighting, architecture

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `70 / el`: shadow length versus sun elevation
- `K3`: sky colors at dawn, noon and dusk
- `6 + k*14`: the hours the scroll covers

## Code

```html
<header class="hd"><small>Light study</small><h1>A day on the portico</h1><span>Scroll</span></header><div class="w" id="w"><div class="pin"><svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop id="s1" offset="0"/><stop id="s2" offset="1"/></linearGradient><linearGradient id="cs" x1="0" x2="1"><stop offset="0" stop-color="#cfc2a6"/><stop offset=".5" stop-color="#efe5cf"/><stop offset="1" stop-color="#bfb193"/></linearGradient></defs><rect width="1600" height="900" fill="url(#sk)"/><circle id="sun" r="46" fill="#fff3d4"/><rect y="714" width="1600" height="186" fill="#cbbd9f"/><g id="shd" fill="#3a2f22"></g><rect x="260" y="330" width="1080" height="384" fill="#d9ccb0"/><rect x="290" y="380" width="1020" height="320" fill="#b9aa8c"/><g><rect x="330" y="330" width="60" height="370" fill="url(#cs)"/><rect class="lit" x="330" y="330" width="30" height="370" fill="#fff"/><rect x="318" y="314" width="84" height="16" fill="#e3d6bd"/><rect x="318" y="700" width="84" height="14" fill="#d8c9ad"/></g><g><rect x="490" y="330" width="60" height="370" fill="url(#cs)"/><rect class="lit" x="490" y="330" width="30" height="370" fill="#fff"/><rect x="478" y="314" width="84" height="16" fill="#e3d6bd"/><rect x="478" y="700" width="84" height="14" fill="#d8c9ad"/></g><g><rect x="650" y="330" width="60" height="370" fill="url(#cs)"/><rect class="lit" x="650" y="330" width="30" height="370" fill="#fff"/><rect x="638" y="314" width="84" height="16" fill="#e3d6bd"/><rect x="638" y="700" width="84" height="14" fill="#d8c9ad"/></g><g><rect x="810" y="330" width="60" height="370" fill="url(#cs)"/><rect class="lit" x="810" y="330" width="30" height="370" fill="#fff"/><rect x="798" y="314" width="84" height="16" fill="#e3d6bd"/><rect x="798" y="700" width="84" height="14" fill="#d8c9ad"/></g><g><rect x="970" y="330" width="60" height="370" fill="url(#cs)"/><rect class="lit" x="970" y="330" width="30" height="370" fill="#fff"/><rect x="958" y="314" width="84" height="16" fill="#e3d6bd"/><rect x="958" y="700" width="84" height="14" fill="#d8c9ad"/></g><g><rect x="1130" y="330" width="60" height="370" fill="url(#cs)"/><rect class="lit" x="1130" y="330" width="30" height="370" fill="#fff"/><rect x="1118" y="314" width="84" height="16" fill="#e3d6bd"/><rect x="1118" y="700" width="84" height="14" fill="#d8c9ad"/></g><g><rect x="1290" y="330" width="60" height="370" fill="url(#cs)"/><rect class="lit" x="1290" y="330" width="30" height="370" fill="#fff"/><rect x="1278" y="314" width="84" height="16" fill="#e3d6bd"/><rect x="1278" y="700" width="84" height="14" fill="#d8c9ad"/></g><path d="M240 314 L800 150 L1360 314 Z" fill="#e8dcc3"/><path d="M300 300 L800 170 L1300 300 Z" fill="#d6c7a9"/><rect x="240" y="300" width="1120" height="16" fill="#efe4cd"/><rect id="tint" width="1600" height="900" fill="#ff9a5a" opacity="0"/></svg><p class="tm" id="tm">06:00</p></div></div><footer class="ft">Sunset, and the stone keeps the warmth.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0a0a0b;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.w{height:360vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}.pin svg{position:absolute;inset:0;width:100%;height:100%}.tm{position:absolute;left:5vw;top:5vh;margin:0;font:400 5vmin/1 Georgia,Times New Roman,serif;color:#fff;mix-blend-mode:difference;font-variant-numeric:tabular-nums}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const prog=w=>cl((scrollY-w.offsetTop)/Math.max(1,w.offsetHeight-innerHeight));const w=document.getElementById('w'),sun=document.getElementById('sun'),shd=document.getElementById('shd'),s1=document.getElementById('s1'),s2=document.getElementById('s2'),tm=document.getElementById('tm'),tint=document.getElementById('tint'),LIT=[...document.querySelectorAll('.lit')],XS=[330,490,650,810,970,1130,1290];
const ns='http://www.w3.org/2000/svg',PL=XS.map(()=>{const p=document.createElementNS(ns,'polygon');shd.appendChild(p);return p});
const K3=[[0,'#f2b48a','#fbe2c4'],[.5,'#7fb0e0','#d8e8f4'],[1,'#2b3a63','#e48a6a']],hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mx2=(a,b,t)=>'rgb('+hx(a).map((v,i)=>Math.round(v+(hx(b)[i]-v)*t)).join(',')+')';
function u(){const k=prog(w),th=k*Math.PI,el=Math.sin(th),sx=800-Math.cos(th)*700,sy=640-el*520;sun.setAttribute('cx',sx.toFixed(1));sun.setAttribute('cy',sy.toFixed(1));
 const j=k<.5?0:1,t=(k-K3[j][0])/.5;s1.setAttribute('stop-color',mx2(K3[j][1],K3[j+1][1],t));s2.setAttribute('stop-color',mx2(K3[j][2],K3[j+1][2],t));
 const L2=Math.min(900,70/Math.max(el,.08)),dx=Math.cos(th)*L2,dy=Math.min(170,40/Math.max(el,.25));PL.forEach((p,i)=>{const x0=XS[i];p.setAttribute('points',`${x0},714 ${x0+60},714 ${x0+60+dx},${714+dy} ${x0+dx},${714+dy}`)});
 shd.setAttribute('opacity',(.12+.3*el).toFixed(3));LIT.forEach((r,i)=>{r.setAttribute('x',XS[i]+(Math.cos(th)>0?0:30));r.setAttribute('opacity',(.08+.2*el).toFixed(3))});tint.setAttribute('opacity',(.18*(1-el)).toFixed(3));
 const hr=6+k*14,hh=Math.floor(hr),mm=Math.floor((hr-hh)*60);tm.textContent=String(hh).padStart(2,'0')+':'+String(mm).padStart(2,'0')}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
