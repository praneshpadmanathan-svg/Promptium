# Meadow Sway Letters (Text)

> A word that grows from the grass: every letter bends from its base like a stem, gusts of wind ripple through it from left to right, and letters near the pointer lean away.

Source: https://promptium-jet.vercel.app/fx/meadow-sway-letters.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#meadow-sway-letters · Library: https://promptium-jet.vercel.app

Tags: text, js, wind, nature, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `16 (deg)`: how far a gust bends a letter
- `.28`: gust frequency
- `220 (px)`: pointer reach
- `hsl(95…)`: the green ramp across the word

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@1,800&family=Alegreya+Sans:wght@500&display=swap" rel="stylesheet">

<div class="w"><h1 id="h"><span class="l" style="--i:0">w</span><span class="l" style="--i:1">i</span><span class="l" style="--i:2">l</span><span class="l" style="--i:3">d</span><span class="l" style="--i:4">f</span><span class="l" style="--i:5">l</span><span class="l" style="--i:6">o</span><span class="l" style="--i:7">w</span><span class="l" style="--i:8">e</span><span class="l" style="--i:9">r</span></h1><div class="gr" aria-hidden="true"><i style="left:0.0%;height:3.2vmin;--r:-3deg"></i><i style="left:2.6%;height:1.5vmin;--r:-10deg"></i><i style="left:5.2%;height:3.5vmin;--r:2deg"></i><i style="left:7.8%;height:1.8vmin;--r:-10deg"></i><i style="left:10.4%;height:1.8vmin;--r:13deg"></i><i style="left:13.0%;height:2.7vmin;--r:13deg"></i><i style="left:15.6%;height:3.1vmin;--r:11deg"></i><i style="left:18.2%;height:2.0vmin;--r:6deg"></i><i style="left:20.8%;height:1.7vmin;--r:-7deg"></i><i style="left:23.4%;height:2.3vmin;--r:-10deg"></i><i style="left:26.0%;height:2.6vmin;--r:-6deg"></i><i style="left:28.6%;height:2.3vmin;--r:12deg"></i><i style="left:31.2%;height:2.3vmin;--r:9deg"></i><i style="left:33.8%;height:1.8vmin;--r:-1deg"></i><i style="left:36.4%;height:1.5vmin;--r:-13deg"></i><i style="left:39.0%;height:3.5vmin;--r:-7deg"></i><i style="left:41.6%;height:2.1vmin;--r:11deg"></i><i style="left:44.2%;height:2.5vmin;--r:9deg"></i><i style="left:46.8%;height:1.6vmin;--r:-7deg"></i><i style="left:49.4%;height:2.8vmin;--r:6deg"></i><i style="left:52.0%;height:3.4vmin;--r:12deg"></i><i style="left:54.6%;height:1.6vmin;--r:0deg"></i><i style="left:57.2%;height:3.5vmin;--r:-12deg"></i><i style="left:59.8%;height:3.4vmin;--r:0deg"></i><i style="left:62.4%;height:2.9vmin;--r:-13deg"></i><i style="left:65.0%;height:2.1vmin;--r:13deg"></i><i style="left:67.6%;height:3.0vmin;--r:11deg"></i><i style="left:70.2%;height:2.8vmin;--r:2deg"></i><i style="left:72.8%;height:1.5vmin;--r:-13deg"></i><i style="left:75.4%;height:2.5vmin;--r:12deg"></i><i style="left:78.0%;height:2.5vmin;--r:2deg"></i><i style="left:80.6%;height:1.2vmin;--r:1deg"></i><i style="left:83.2%;height:1.4vmin;--r:-5deg"></i><i style="left:85.8%;height:2.6vmin;--r:-2deg"></i><i style="left:88.4%;height:2.5vmin;--r:-0deg"></i><i style="left:91.0%;height:2.5vmin;--r:-0deg"></i><i style="left:93.6%;height:2.0vmin;--r:5deg"></i><i style="left:96.2%;height:2.8vmin;--r:2deg"></i><i style="left:98.8%;height:2.7vmin;--r:-12deg"></i></div><p>Meadow seed mixes, sown by hand</p><b class="pt" style="--y:20%;--dl:0.0s;--c:#f2a6b8"></b><b class="pt" style="--y:34%;--dl:-2.3s;--c:#fff4e0"></b><b class="pt" style="--y:48%;--dl:-4.6s;--c:#f7c948"></b><b class="pt" style="--y:62%;--dl:-6.9s;--c:#e2553f"></b></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f3efe0;color:#2f4a2a;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{position:relative;text-align:center;padding:6vmin 4vmin}
h1{margin:0;font:800 italic 15vmin/1 'Alegreya',serif;letter-spacing:-.01em}
h1 .l{display:inline-block;transform-origin:50% 92%;color:hsl(calc(95 + var(--i)*5),38%,calc(26% + var(--i)*1.6%))}
.gr{position:relative;height:3vmin;margin-top:-1.5vmin}.gr i{position:absolute;bottom:0;width:.45vmin;border-radius:1vmin 1vmin 0 0;background:#5d8a45;transform:rotate(var(--r));transform-origin:bottom}
p{margin:3vmin 0 0;font:500 1.9vmin 'Alegreya Sans',sans-serif;letter-spacing:.3em;text-transform:uppercase;color:#6a7a58}
.pt{position:fixed;left:0;top:var(--y);width:1.6vmin;height:1vmin;border-radius:100% 0;background:var(--c);animation:fl 9s linear infinite var(--dl)}
@keyframes fl{0%{transform:translate(-5vw,0) rotate(0)}50%{transform:translate(50vw,-6vh) rotate(380deg)}100%{transform:translate(105vw,4vh) rotate(720deg)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const L=[...document.querySelectorAll('#h .l')];let mx=-1e4,my=-1e4;addEventListener('pointermove',e=>{mx=e.clientX;my=e.clientY});
function f(t){t/=1000;const pos=((t*.28)%1.6-.3)*L.length;L.forEach((l,i)=>{const r=l.getBoundingClientRect(),cx=r.left+r.width/2,cy=r.top+r.height/2,dx=cx-mx,dd=Math.hypot(dx,cy-my);
 const gust=Math.exp(-Math.pow(i-pos,2)/3)*16,base=Math.sin(t*1.6+i*.5)*3.5,push=dd<220?(1-dd/220)*Math.sign(dx)*18:0,a=base+gust+push;l.style.transform=`rotate(${a.toFixed(2)}deg) skewX(${(a*.4).toFixed(2)}deg)`});requestAnimationFrame(f)}
if(!RM)requestAnimationFrame(f);
</script>
```
