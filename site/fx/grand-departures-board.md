# Grand Departures Board (Text)

> A black-and-ivory split-flap board where every character clatters through the alphabet to its new letter, row by row, like a grand old station.

Source: https://promptium-jet.vercel.app/fx/grand-departures-board.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#grand-departures-board · Library: https://promptium-jet.vercel.app

Tags: text, split-flap, board, js, travel

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SETS`: rows of 17 characters: time, destination, gate
- `40 ms`: flap speed per letter
- `5600 ms`: time between board updates

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Jost:wght@500&family=Cormorant+Garamond:ital,wght@1,500&display=swap" rel="stylesheet">

<div class="bd"><header><h2>Departures</h2><span>Time &middot; Destination &middot; Gate</span></header><div id="rows" class="rows"></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#1a1816;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.bd{padding:3.4vmin 3.6vmin 3.8vmin;border-radius:1vmin;background:#0d0c0b;box-shadow:0 0 0 1px #c9a96e40,0 30px 60px #000c}
header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:2.4vmin;padding-bottom:1.4vmin;border-bottom:1px solid #c9a96e33}
h2{margin:0;font:italic 500 5vmin/1 'Cormorant Garamond',serif;color:#d6b98c}
header span{font:500 1.4vmin 'Jost',sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#7d7466}
.rows{display:grid;gap:1.1vmin}
.row{display:flex}
.ch{position:relative;display:inline-grid;place-items:center;width:3.5vmin;height:5.2vmin;margin:0 .22vmin;border-radius:.5vmin;background:linear-gradient(#1d1c1a 50%,#151412 50%);box-shadow:inset 0 1px 0 #ffffff0d,0 2px 3px #0009;font:500 3.3vmin/1 'Jost',sans-serif;color:#f2e8d2;perspective:200px;overflow:hidden}
.ch::after{content:'';position:absolute;left:0;right:0;top:50%;height:1px;background:#000b}
.ch span{display:block}
.ch:nth-child(n+16){color:#d6b98c}
.ch.f span{animation:fl .12s ease-out}
@keyframes fl{from{transform:rotateX(-85deg);opacity:.35}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const SETS=[["07:40 GENEVA   04", "08:15 FLORENCE 11", "09:05 LISBON   07"], ["10:20 VIENNA   02", "11:45 KYOTO    09", "12:30 MONACO   05"], ["14:10 PARIS    03", "15:55 SEVILLE  08", "17:25 SALZBURG 12"]];
const A=' ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:',rows=document.getElementById('rows'),cells=[];
SETS[0].forEach(()=>{const r=document.createElement('div');r.className='row';for(let i=0;i<17;i++){const b=document.createElement('b');b.className='ch';b.innerHTML='<span> </span>';r.appendChild(b);cells.push(b)}rows.appendChild(r)});
function show(set,instant){const s=set.join('');cells.forEach((c,i)=>{const sp=c.firstChild,tg=s[i];if(instant){sp.textContent=tg;return}
 let k=A.indexOf(sp.textContent);const g=A.indexOf(tg);if(k===g)return;
 setTimeout(function st(){k=(k+1)%A.length;sp.textContent=A[k];c.classList.remove('f');void c.offsetWidth;c.classList.add('f');if(k!==g)setTimeout(st,40)},i*16)})}
let n=0;show(SETS[0],RM);if(!RM)setInterval(()=>{n=(n+1)%SETS.length;show(SETS[n])},5600);
</script>
```
