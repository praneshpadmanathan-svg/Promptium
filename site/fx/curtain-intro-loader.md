# Curtain Intro Loader (Loaders)

> A full-screen intro counts from 000 to 100 beside a hairline, then splits horizontally like a curtain to reveal the page, and closes again to loop.

Source: https://promptium-jet.vercel.app/fx/curtain-intro-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#curtain-intro-loader · Library: https://promptium-jet.vercel.app

Tags: loader, intro, page-transition, counter

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `CYC`: loop length in ms (count 2400, open 1000, hold, close)
- `50.5vh panels`: the two halves of the curtain
- `ez`: easing for counter and panels

## Code

```html
<main class="pg" id="pg"><small>Spring collection</small><h1>La Lumière</h1></main><div class="ld"><i class="pn t" id="pt"></i><i class="pn b" id="pb"></i><div class="cn" id="cn"><span id="n">000</span><i class="ln"><b id="bar"></b></i><small>Loading the collection</small></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.pg{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:2vmin;background:radial-gradient(circle at 50% 40%,#fbf3e2,#e3cfa6);color:#2a2016}.pg small{font-size:11px;letter-spacing:.45em;text-transform:uppercase}.pg h1{margin:0;font:400 14vmin/1 Georgia,serif;will-change:transform}.pn{position:fixed;left:0;right:0;height:50.5vh;background:#0b0b0d;will-change:transform}.t{top:0}.b{bottom:0}.cn{position:fixed;left:6vw;bottom:8vh;color:#efe6d4;display:grid;gap:12px;will-change:opacity}.cn span{font:300 16vmin/1 Georgia,serif;font-variant-numeric:tabular-nums;letter-spacing:-.03em}.ln{position:relative;width:min(40vw,320px);height:1px;background:#ffffff26}.ln b{position:absolute;inset:0;background:#c9a96e;transform-origin:left;transform:scaleX(0)}.cn small{font-size:10px;letter-spacing:.35em;text-transform:uppercase;color:#8d867a}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const pt=document.getElementById('pt'),pb=document.getElementById('pb'),cn=document.getElementById('cn'),n=document.getElementById('n'),bar=document.getElementById('bar'),h1=document.querySelector('.pg h1'),ez=v=>v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2,CYC=6200;
(function l(t){const T=t%CYC;let p=0,o=0,c=1;if(T<2400){p=ez(T/2400)}else if(T<3400){p=1;o=ez((T-2400)/1000)}else if(T<5100){p=1;o=1}else{o=1-ez((T-5100)/1100);p=0;c=0}
 n.textContent=String(Math.round(p*100)).padStart(3,'0');bar.style.transform=`scaleX(${p.toFixed(4)})`;cn.style.opacity=(c*(1-Math.min(1,o*2.5))).toFixed(3);
 const d=RM?0:o*100;pt.style.transform=`translateY(${-d}%)`;pb.style.transform=`translateY(${d}%)`;if(RM){pt.style.opacity=pb.style.opacity=(1-o).toFixed(3)}h1.style.transform=`scale(${(1.08-.08*o).toFixed(4)})`;requestAnimationFrame(l)})(0);
</script>
```
