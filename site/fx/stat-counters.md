# Stat Counters (Scroll)

> A row of statistics fades up and counts from zero with an exponential ease each time it scrolls into view.

Source: https://promptium-jet.vercel.app/fx/stat-counters.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#stat-counters · Library: https://promptium-jet.vercel.app

Tags: scroll, numbers, stats, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `data-to / data-dec / data-suf`: target value, decimals and suffix
- `1600`: count duration in ms
- `auto-scroll script`: demo only; delete it in production

## Code

```html
<section class="pad"><h1>By the numbers</h1><p>Keep scrolling.</p></section><section class="stats" id="st"><div class="s"><b data-to="98" data-dec="0" data-suf="%">0</b><span>on-time deliveries</span></div><div class="s"><b data-to="12400" data-dec="0" data-suf="">0</b><span>orders packed</span></div><div class="s"><b data-to="4.9" data-dec="1" data-suf="">0</b><span>average rating</span></div></section><section class="pad"><p>Counts run again whenever the row returns.</p></section>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#fff;color:#1d1d1f}.pad{min-height:80vh;display:grid;place-content:center;text-align:center}h1{margin:0;font-size:9vmin;letter-spacing:-.045em}.pad p{color:#86868b}.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:4vw;padding:10vh 8vw}.s{text-align:center;opacity:0;transform:translateY(24px);transition:opacity .8s,transform .9s cubic-bezier(.22,1,.36,1)}.s:nth-child(2){transition-delay:.1s}.s:nth-child(3){transition-delay:.2s}.in .s{opacity:1;transform:none}.s b{display:block;font-size:10vmin;letter-spacing:-.05em;font-variant-numeric:tabular-nums;background:linear-gradient(#1d1d1f,#6e6e73);-webkit-background-clip:text;background-clip:text;color:transparent}.s span{color:#86868b;font-size:2.6vmin}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const st=document.getElementById('st'),B=[...st.querySelectorAll('b')];
const fmt=(v,d)=>v.toLocaleString(undefined,{minimumFractionDigits:d,maximumFractionDigits:d});
function run(b,delay){const to=+b.dataset.to,d=+b.dataset.dec,suf=b.dataset.suf;cancelAnimationFrame(b._r);const t0=performance.now()+delay;
 (function s(t){const k=Math.max(0,Math.min(1,(t-t0)/1600)),e=k===1?1:1-Math.pow(2,-10*k);b.textContent=fmt(to*e,d)+suf;if(k<1)b._r=requestAnimationFrame(s)})(performance.now())}
new IntersectionObserver(([e])=>{st.classList.toggle('in',e.isIntersecting);B.forEach((b,i)=>{if(RM)b.textContent=fmt(+b.dataset.to,+b.dataset.dec)+b.dataset.suf;else if(e.isIntersecting)run(b,i*100);else{cancelAnimationFrame(b._r);b.textContent='0'}})},{threshold:.5}).observe(st);let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
