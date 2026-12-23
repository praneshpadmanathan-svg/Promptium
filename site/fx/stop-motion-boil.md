# Stop-motion Boil (Text)

> Hand-lettered words wobble at eight frames a second like a stop-motion title card: the outlines boil, letters shift a hair each frame and little doodled sparks twitch around them.

Source: https://promptium-jet.vercel.app/fx/stop-motion-boil.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#stop-motion-boil · Library: https://promptium-jet.vercel.app

Tags: text, svg-filter, stop-motion, hand-drawn, playful

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `125 (ms)`: frame time; 125 is eight frames a second
- `scale="5"`: outline boil strength
- `2.4 / 3.5`: per-frame letter jitter in px and degrees

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Patrick+Hand&display=swap" rel="stylesheet">

<svg width="0" height="0" style="position:absolute"><filter id="b0"><feTurbulence type="turbulence" baseFrequency=".035" numOctaves="2" seed="1"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter><filter id="b1"><feTurbulence type="turbulence" baseFrequency=".035" numOctaves="2" seed="8"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter><filter id="b2"><feTurbulence type="turbulence" baseFrequency=".035" numOctaves="2" seed="15"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter></svg><div class="w" id="w"><h1><span class="l" style="--i:0">H</span><span class="l" style="--i:1">a</span><span class="l" style="--i:2">n</span><span class="l" style="--i:3">d</span><span class="l" style="--i:4">m</span><span class="l" style="--i:5">a</span><span class="l" style="--i:6">d</span><span class="l" style="--i:7">e</span><br><span class="l" style="--i:0">f</span><span class="l" style="--i:1">r</span><span class="l" style="--i:2">a</span><span class="l" style="--i:3">m</span><span class="l" style="--i:4">e</span><span class="l" style="--i:5">&nbsp;</span><span class="l" style="--i:6">b</span><span class="l" style="--i:7">y</span><span class="l" style="--i:8">&nbsp;</span><span class="l" style="--i:9">f</span><span class="l" style="--i:10">r</span><span class="l" style="--i:11">a</span><span class="l" style="--i:12">m</span><span class="l" style="--i:13">e</span></h1><svg class="sp" viewBox="0 0 400 200" aria-hidden="true"><g fill="none" stroke="#e2553f" stroke-width="4" stroke-linecap="round"><path d="M30 40l12 12M42 40L30 52M36 30v32M20 46h32"/><path d="M360 150l10-10M370 150l-10-10M365 132v26M352 145h26"/><path d="M350 30q10 10 0 20t0 20"/><circle cx="60" cy="160" r="8"/></g></svg></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f1e6d0;color:#2b2118;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{position:relative;padding:6vmin;filter:url(#b0)}
h1{margin:0;text-align:center;font:400 13vmin/1 'Patrick Hand',cursive;color:#2b2118;text-shadow:.04em .05em 0 #f2b04a}
h1 .l{display:inline-block}
.sp{position:absolute;inset:-6%;width:112%;height:112%;pointer-events:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const w=document.getElementById('w'),L=[...document.querySelectorAll('.l')];let f=0;
function tick(){f=(f+1)%3;w.style.filter=`url(#b${f})`;L.forEach(l=>{l.style.transform=`translate(${(Math.random()-.5)*2.4}px,${(Math.random()-.5)*2.4}px) rotate(${(Math.random()-.5)*3.5}deg)`})}
if(!RM)setInterval(tick,125);
</script>
```
