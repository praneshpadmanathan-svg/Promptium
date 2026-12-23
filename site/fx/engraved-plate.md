# Engraved Plate (Text)

> Lettering cut into a brushed steel plate with corner screws; a slowly moving light shifts the highlight and shadow inside every groove.

Source: https://promptium-jet.vercel.app/fx/engraved-plate.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#engraved-plate · Library: https://promptium-jet.vercel.app

Tags: text, metal, engraved, js, light

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `a (light angle)`: -1.57 is light from the top
- `k`: groove depth in px
- `plate gradient`: steel tones in .pl background

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600&family=Jost:wght@500&display=swap" rel="stylesheet">

<div class="pl" id="pl"><i class="sc"></i><i class="sc"></i><i class="sc"></i><i class="sc"></i><small>Reference</small><h1>N&deg; 0427</h1><p>Calibre Lune &middot; Hand finished</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#121416;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.pl{position:relative;width:min(84vw,92vmin);padding:6vmin 4vmin;box-sizing:border-box;text-align:center;border-radius:1.2vmin;background:radial-gradient(circle at var(--lx,50%) var(--ly,10%),#ffffff4d,transparent 55%),repeating-linear-gradient(90deg,#ffffff0a 0 1px,#0000000c 1px 3px),linear-gradient(160deg,#cfd2d6,#9ea3a9 45%,#c3c7cc 70%,#8d9298);box-shadow:inset 0 1px 0 #fff9,inset 0 -2px 3px #0005,0 30px 60px #000b}
.sc{position:absolute;width:1.7vmin;height:1.7vmin;border-radius:50%;background:radial-gradient(circle at 35% 35%,#f2f2f2,#777);box-shadow:inset 0 0 0 1px #0004,0 1px 0 #fff6}
.sc::after{content:'';position:absolute;left:15%;right:15%;top:45%;height:10%;background:#4449;transform:rotate(35deg)}
.sc:nth-child(1){left:2vmin;top:2vmin}.sc:nth-child(2){right:2vmin;top:2vmin}.sc:nth-child(3){left:2vmin;bottom:2vmin}.sc:nth-child(4){right:2vmin;bottom:2vmin}
h1{margin:1.5vmin 0;font:600 13vmin/1 'Cinzel',serif;letter-spacing:.04em;color:#8b9096}
small,p{display:block;margin:0;font:500 1.8vmin 'Jost',sans-serif;letter-spacing:.4em;padding-left:.4em;text-transform:uppercase;color:#6c7177}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const pl=document.getElementById('pl'),E=[...pl.querySelectorAll('h1,small,p')];
function set(a){const c=Math.cos(a),s=Math.sin(a);pl.style.setProperty('--lx',(50+c*45).toFixed(1)+'%');pl.style.setProperty('--ly',(50+s*45).toFixed(1)+'%');
 E.forEach(e=>{const k=e.tagName==='H1'?2:1;e.style.textShadow=`${(c*k).toFixed(2)}px ${(s*k).toFixed(2)}px 0 #000a,${(-c*k).toFixed(2)}px ${(-s*k).toFixed(2)}px 0 #ffffffc0`})}
set(-1.9);if(!RM)(function f(t){set(-1.57+Math.sin(t/2200)*1.3);requestAnimationFrame(f)})(0);
</script>
```
