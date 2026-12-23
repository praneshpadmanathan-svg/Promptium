# Ink Wipe Sections (Scroll)

> Scrolling spills ink up from the bottom of a cream page: a ragged, turbulent blot spreads until the next section has fully bled through.

Source: https://promptium-jet.vercel.app/fx/ink-wipe-sections.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ink-wipe-sections · Library: https://promptium-jet.vercel.app

Tags: scroll, svg-filter, mask, transition

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `baseFrequency / scale`: raggedness of the ink edge
- `1350`: final blot radius in SVG units
- `cx / cy`: where the ink spills from

## Code

```html
<header class="hd"><small>Paper and ink</small><h1>Let it spill</h1><span>Scroll</span></header><div class="w" id="w"><div class="pin"><section class="pa"><small class="kk">Folio I</small><h2>Paper</h2></section><svg class="pb" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice"><defs><filter id="ink" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".011" numOctaves="3" seed="7"/><feDisplacementMap in="SourceGraphic" scale="150" xChannelSelector="R" yChannelSelector="G"/></filter><mask id="im"><circle id="ci" cx="800" cy="980" r="1" fill="#fff" filter="url(#ink)"/></mask></defs><g mask="url(#im)"><rect width="1600" height="900" fill="#0a0a0b"/><text x="800" y="420" text-anchor="middle" font-family="Georgia,serif" font-size="13" letter-spacing="7" fill="#c9a96e">FOLIO II</text><text x="800" y="540" text-anchor="middle" font-family="Georgia,serif" font-size="170" fill="#efe6d4">Ink</text></g></svg></div></div><footer class="ft">Dry to the touch by morning.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#f3eee4;color:#1b1814}.hd{min-height:72vh;display:grid;place-content:center;justify-items:center;gap:2vmin;text-align:center;padding:0 6vw}.hd small,.kk{font-size:11px;letter-spacing:.4em;text-transform:uppercase;opacity:.6}.hd h1{margin:0;font:400 9vmin/1 Georgia,Times New Roman,serif;letter-spacing:-.02em}.hd span{font-size:10px;letter-spacing:.35em;text-transform:uppercase;opacity:.45}.ft{min-height:60vh;display:grid;place-items:center;font:italic 400 3.2vmin Georgia,Times New Roman,serif;opacity:.6;text-align:center;padding:0 8vw}.w{height:300vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden}.pa{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin;background:#f3eee4;color:#1b1814}.pa h2{margin:0;font:400 15vmin/1 Georgia,Times New Roman,serif}.pb{position:absolute;inset:0;width:100%;height:100%}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const ez=v=>v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2;const prog=w=>cl((scrollY-w.offsetTop)/Math.max(1,w.offsetHeight-innerHeight));const w=document.getElementById('w'),ci=document.getElementById('ci');function u(){const k=prog(w);ci.setAttribute('r',Math.max(1,ez(cl(k/.85))*1350).toFixed(1))}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
