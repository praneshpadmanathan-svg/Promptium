# Date Wheel Window (Text)

> A sunray watch dial whose date wheel clicks forward one numeral at a time behind a framed window at three o'clock, while gold hands sweep.

Source: https://promptium-jet.vercel.app/fx/date-wheel-window.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#date-wheel-window · Library: https://promptium-jet.vercel.app

Tags: text, numerals, watch, js, dial

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--D`: dial diameter
- `1800 ms`: time between date changes
- `clip-path inset`: position of the date window

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Libre+Bodoni:wght@500&family=Cinzel:wght@500&display=swap" rel="stylesheet">

<div class="dial"><i class="sun"></i><i class="ix" style="--r:0deg"></i><i class="ix" style="--r:30deg"></i><i class="ix" style="--r:60deg"></i><i class="ix" style="--r:120deg"></i><i class="ix" style="--r:150deg"></i><i class="ix" style="--r:180deg"></i><i class="ix" style="--r:210deg"></i><i class="ix" style="--r:240deg"></i><i class="ix" style="--r:270deg"></i><i class="ix" style="--r:300deg"></i><i class="ix" style="--r:330deg"></i><div class="clip"><div class="wh" id="wh"><b style="--a:0.0000deg">1</b><b style="--a:11.6129deg">2</b><b style="--a:23.2258deg">3</b><b style="--a:34.8387deg">4</b><b style="--a:46.4516deg">5</b><b style="--a:58.0645deg">6</b><b style="--a:69.6774deg">7</b><b style="--a:81.2903deg">8</b><b style="--a:92.9032deg">9</b><b style="--a:104.5161deg">10</b><b style="--a:116.1290deg">11</b><b style="--a:127.7419deg">12</b><b style="--a:139.3548deg">13</b><b style="--a:150.9677deg">14</b><b style="--a:162.5806deg">15</b><b style="--a:174.1935deg">16</b><b style="--a:185.8065deg">17</b><b style="--a:197.4194deg">18</b><b style="--a:209.0323deg">19</b><b style="--a:220.6452deg">20</b><b style="--a:232.2581deg">21</b><b style="--a:243.8710deg">22</b><b style="--a:255.4839deg">23</b><b style="--a:267.0968deg">24</b><b style="--a:278.7097deg">25</b><b style="--a:290.3226deg">26</b><b style="--a:301.9355deg">27</b><b style="--a:313.5484deg">28</b><b style="--a:325.1613deg">29</b><b style="--a:336.7742deg">30</b><b style="--a:348.3871deg">31</b></div></div><i class="win"></i><small class="nm">Automatique</small><i class="hd hh"></i><i class="hd mh"></i><i class="hd sh"></i><i class="pin"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#06080d;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.dial{--D:min(76vmin,76vw);position:relative;width:var(--D);height:var(--D);border-radius:50%;background:radial-gradient(circle at 50% 38%,#24396a,#0d1a33 72%);box-shadow:0 0 0 1.2vmin #161616,0 0 0 1.6vmin #c9a96e,0 0 0 2vmin #3a2f1e,0 4vmin 8vmin #000c;overflow:hidden}
.sun{position:absolute;inset:0;border-radius:50%;background:repeating-conic-gradient(#ffffff07 0 1deg,#0000 1deg 2deg)}
.ix{position:absolute;left:50%;top:47%;width:1.1%;height:6%;margin-left:-.55%;border-radius:2px;background:linear-gradient(90deg,#a8843f,#f4e2b8,#a8843f);transform:rotate(var(--r)) translateY(-610%)}
.clip{position:absolute;inset:0;background:#f4efe4;clip-path:inset(45.5% 6% 45.5% 80%)}
.wh{position:absolute;inset:0;transition:transform .7s cubic-bezier(.34,1.56,.64,1)}
.wh b{position:absolute;left:45%;top:46%;width:10%;height:8%;display:grid;place-items:center;font:500 calc(var(--D)*.058)/1 'Libre Bodoni',serif;color:#141414;transform:rotate(var(--a)) translateX(calc(var(--D)*.37))}
.win{position:absolute;left:80%;right:6%;top:45.5%;bottom:45.5%;border-radius:.3vmin;box-shadow:inset 0 0 0 .35vmin #c9a96e,inset 0 .6vmin 1vmin #0006;background:linear-gradient(160deg,#ffffff40,transparent 45%)}
.nm{position:absolute;left:0;right:0;top:29%;text-align:center;font:500 calc(var(--D)*.026) 'Cinzel',serif;letter-spacing:.34em;padding-left:.34em;color:#c9a96e}
.hd{position:absolute;left:50%;bottom:50%;transform-origin:50% 100%;border-radius:1vmin;background:linear-gradient(90deg,#a8843f,#f4e2b8,#a8843f);animation:rot linear infinite}
.hh{width:2.2%;margin-left:-1.1%;height:24%;--s:300deg;animation-duration:720s}
.mh{width:1.6%;margin-left:-.8%;height:36%;--s:60deg;animation-duration:60s}
.sh{width:.5%;margin-left:-.25%;height:40%;--s:200deg;animation-duration:20s;background:#e9d3a1}
.pin{position:absolute;left:50%;top:50%;width:4%;height:4%;margin:-2%;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff1cf,#a8843f)}
.hd{transform:rotate(var(--s))}
@keyframes rot{from{transform:rotate(var(--s))}to{transform:rotate(calc(var(--s) + 1turn))}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const wh=document.getElementById('wh'),S=360/31;let d=0;
if(!RM)setInterval(()=>{d++;wh.style.transform=`rotate(${(-d*S).toFixed(3)}deg)`},1800);
</script>
```
