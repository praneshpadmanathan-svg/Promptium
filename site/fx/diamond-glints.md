# Diamond Glints (Text)

> A silver Bodoni word with a cool light gliding across it, where tiny four-point glints bloom at random spots on the letters and fade, like a gemstone turning.

Source: https://promptium-jet.vercel.app/fx/diamond-glints.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#diamond-glints · Library: https://promptium-jet.vercel.app

Tags: text, sparkle, silver, js, jewellery

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `520 ms`: time between glints
- `10-26 px`: glint size range
- `silver gradient`: stops of the h1 background

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:wght@500&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="w" id="w"><h1 id="h">Brilliance</h1><p>Round cut &middot; Platinum setting</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0d10;color:#f2ede4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.w{position:relative;text-align:center}
h1{margin:0;padding:0 .06em;font:500 15vmin/1.1 'Bodoni Moda',serif;background:linear-gradient(110deg,#7d868f 0%,#dfe5ea 25%,#ffffff 32%,#aab3bc 45%,#e8edf1 60%,#ffffff 66%,#8a939c 85%) 0 0/250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:s 8s ease-in-out infinite alternate}
p{margin:1.6vmin 0 0;font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.45em;padding-left:.45em;text-transform:uppercase;color:#8d96a1}
.g{position:absolute;width:var(--s);aspect-ratio:1;margin:calc(var(--s)/-2);pointer-events:none;animation:gl 1.6s ease-in-out forwards}
.g::before{content:'';position:absolute;inset:0;background:#fff;clip-path:polygon(50% 0,56% 44%,100% 50%,56% 56%,50% 100%,44% 56%,0 50%,44% 44%)}
.g::after{content:'';position:absolute;inset:30%;border-radius:50%;background:#fff;filter:blur(4px)}
@keyframes s{to{background-position:100% 0}}
@keyframes gl{0%{transform:scale(0) rotate(0);opacity:0}45%{transform:scale(1) rotate(45deg);opacity:1}100%{transform:scale(0) rotate(90deg);opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const w=document.getElementById('w'),h=document.getElementById('h');
function glint(){const r=h.getBoundingClientRect(),o=w.getBoundingClientRect(),g=document.createElement('i');g.className='g';
 const x=r.left-o.left+r.width*(.08+Math.random()*.84),y=r.top-o.top+r.height*(.25+Math.random()*.5),s=10+Math.random()*16;
 g.style.cssText=`left:${x}px;top:${y}px;--s:${s}px`;w.appendChild(g);setTimeout(()=>g.remove(),1700)}
if(!RM)setInterval(glint,520);
</script>
```
