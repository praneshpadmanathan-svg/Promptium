# Retreat Into Type (Scroll)

> A full-bleed coastal scene shrinks back into the letters of one serif word as you scroll, the rest of the frame darkening while the view keeps drifting inside the type.

Source: https://promptium-jet.vercel.app/fx/retreat-into-type.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#retreat-into-type · Library: https://promptium-jet.vercel.app

Tags: scroll, svg, mask, typography

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `6 - 5*a`: starting and resting scale of the word
- `Horizon`: the word inside the SVG mask
- `scn transform`: drift of the scene inside the type

## Code

```html
<div class="w" id="w"><div class="pin"><svg id="sv" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-label="Horizon"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2440"/><stop offset=".55" stop-color="#c98a5e"/><stop offset="1" stop-color="#f1d3a1"/></linearGradient><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b3f5c"/><stop offset="1" stop-color="#11142a"/></linearGradient><mask id="m"><rect id="mr" width="1600" height="900" fill="#fff"/><text id="mt" x="800" y="470" text-anchor="middle" dominant-baseline="middle" font-family="Georgia,serif" font-size="300" fill="#fff" letter-spacing="-6">Horizon</text></mask></defs><rect width="1600" height="900" fill="#0b0b0d"/><g mask="url(#m)"><g id="scn"><rect width="1600" height="1000" y="-50" fill="url(#sky)"/><circle cx="980" cy="520" r="70" fill="#fff1d2"/><path d="M0 600 L240 470 L420 560 L620 430 L860 600 Z" fill="#4a3a52"/><path d="M700 600 L980 500 L1240 580 L1600 470 L1600 600 Z" fill="#5c4560"/><rect y="600" width="1600" height="400" fill="url(#sea)"/><rect x="900" y="620" width="160" height="2" fill="#fff1d2" opacity="0.60"/><rect x="920" y="638" width="120" height="2" fill="#fff1d2" opacity="0.56"/><rect x="910" y="656" width="140" height="2" fill="#fff1d2" opacity="0.52"/><rect x="935" y="674" width="90" height="2" fill="#fff1d2" opacity="0.48"/><rect x="925" y="692" width="110" height="2" fill="#fff1d2" opacity="0.44"/><rect x="950" y="710" width="60" height="2" fill="#fff1d2" opacity="0.40"/><rect x="940" y="728" width="80" height="2" fill="#fff1d2" opacity="0.36"/><rect x="960" y="746" width="40" height="2" fill="#fff1d2" opacity="0.32"/></g></g></svg><p class="cp" id="cp">Seen through the word, not around it.</p></div></div><footer class="ft">Coastline studies, 2026.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#0a0a0b;color:#f3eee4}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.w{height:300vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}svg{position:absolute;inset:0;width:100%;height:100%}.cp{position:absolute;left:0;right:0;bottom:9vh;margin:0;text-align:center;font:italic 400 2.8vmin Georgia,Times New Roman,serif;color:#cdbfa6;opacity:0}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const ez=v=>v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2;const prog=w=>cl((scrollY-w.offsetTop)/Math.max(1,w.offsetHeight-innerHeight));const w=document.getElementById('w'),mr=document.getElementById('mr'),mt=document.getElementById('mt'),scn=document.getElementById('scn'),cp=document.getElementById('cp');
function u(){const k=prog(w),a=ez(cl(k/.6)),s=6-5*a;mr.setAttribute('fill-opacity',(1-a).toFixed(3));mt.setAttribute('transform',`translate(800 470) scale(${s.toFixed(4)}) translate(-800 -470)`);
 scn.setAttribute('transform',`translate(${(-k*140).toFixed(1)} ${(k*40).toFixed(1)}) scale(${(1.15-k*.1).toFixed(4)})`);cp.style.opacity=cl((k-.55)*4).toFixed(3)}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
