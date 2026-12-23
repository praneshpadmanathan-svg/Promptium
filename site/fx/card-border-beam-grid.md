# Border Beam Cards (Cards)

> A grid of feature cards whose borders carry a travelling comet of light; each beam runs on its own phase and the hovered card brightens, speeds up and lifts.

Source: https://promptium-jet.vercel.app/fx/card-border-beam-grid.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#card-border-beam-grid · Library: https://promptium-jet.vercel.app

Tags: card, border, conic-gradient, css, features

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--speed (6s)`: lap time of the beam
- `--beam colour`: comet colour
- `BEAM`: card titles, copy and icons

## Code

```html
<div class="gd"><article class="fc" tabindex="0" style="--d:-0.0s;--beam:#8ab4ff"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg><h4>Realtime sync</h4><p>Edits land everywhere in under 80 ms.</p></article><article class="fc" tabindex="0" style="--d:-1.1s;--beam:#c18cff"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m12 3 9 5-9 5-9-5zM3 13l9 5 9-5"/></svg><h4>Version history</h4><p>Rewind any file to any moment.</p></article><article class="fc" tabindex="0" style="--d:-2.2s;--beam:#62e3b5"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg><h4>Shared inbox</h4><p>One queue for the whole team.</p></article><article class="fc" tabindex="0" style="--d:-3.3s;--beam:#ffb35c"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg><h4>Smart scheduling</h4><p>Find time without the back and forth.</p></article><article class="fc" tabindex="0" style="--d:-4.4s;--beam:#ff7ab6"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5M16 4.8a3.5 3.5 0 0 1 0 6.4M18 14.8c2 .7 3.2 2.5 3.5 5.2"/></svg><h4>Role controls</h4><p>Decide who sees what, per folder.</p></article><article class="fc" tabindex="0" style="--d:-5.5s;--beam:#7fe0ff"><svg class="ico " width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg><h4>Insights</h4><p>Weekly reports that write themselves.</p></article></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
*,*::before,*::after{box-sizing:border-box}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer}:focus-visible{outline:2px solid var(--ring,#8ab4ff);outline-offset:3px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}body{background:#07080c;color:#eef0f6;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased;margin:0}body{display:grid;place-items:center}@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}.gd{display:grid;grid-template-columns:repeat(3,minmax(0,190px));gap:14px;padding:18px}@media (max-width:620px){.gd{grid-template-columns:repeat(2,minmax(0,1fr))}}.fc{--speed:6s;--beam:#8ab4ff;position:relative;padding:18px;border-radius:18px;background:#10131c;color:#dfe5f5;isolation:isolate;transition:transform .4s cubic-bezier(.3,1.4,.4,1)}.fc::before{content:'';position:absolute;inset:0;padding:1px;border-radius:inherit;background:conic-gradient(from var(--a),transparent 0 70%,var(--beam) 84%,#fff 88%,transparent 92%),linear-gradient(#ffffff14,#ffffff14);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;animation:sp var(--speed) linear infinite;animation-delay:var(--d);z-index:-1}.fc::after{content:'';position:absolute;inset:0;border-radius:inherit;background:radial-gradient(120% 80% at 50% 0,#8ab4ff1a,transparent 60%);opacity:0;transition:opacity .4s;z-index:-1}.fc:hover,.fc.hot,.fc:focus-within{transform:translateY(-4px)}.fc:hover::after,.fc.hot::after{opacity:1}.fc:hover::before,.fc.hot::before{--speed:2.4s}@keyframes sp{to{--a:360deg}}.fc .ico{color:var(--beam)}.fc h4{margin:12px 0 4px;font-size:15px}.fc p{margin:0;font-size:13px;line-height:1.45;color:#98a2bb}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;let LIVE=true;const _stop=[];
function stopDemo(){if(!LIVE)return;LIVE=false;_stop.forEach(f=>f())}
['pointerdown','pointermove','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,stopDemo,{once:true,passive:true,capture:true}));
function demo(fn,ms){const id=setInterval(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearInterval(id));return id}
function later(fn,ms){const id=setTimeout(()=>{if(LIVE)fn()},ms);_stop.push(()=>clearTimeout(id));return id}
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,k)=>a+(b-a)*k,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const F=$$('.fc');let i=0;demo(()=>{F.forEach(f=>f.classList.remove('hot'));F[i++%F.length].classList.add('hot')},1500);_stop.push(()=>F.forEach(f=>f.classList.remove('hot')));
</script>
```
