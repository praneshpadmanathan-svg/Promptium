# Serif Index Menu (Buttons & Hover)

> A large Garamond menu where hovering one item dims the others, slides it forward, reveals its index number and swaps it to a gold italic.

Source: https://promptium-jet.vercel.app/fx/serif-index-menu.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#serif-index-menu · Library: https://promptium-jet.vercel.app

Tags: css, hover, menu, serif, navigation

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `MENU`: menu items
- `opacity:.25`: how far other items dim
- `translateX(16px)`: how far the hovered item slides

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;1,300&family=Jost:wght@400&display=swap" rel="stylesheet">

<ul class="mn" id="mn"><li><a href="#"><small>01</small><span class="t"><span>The House</span><em aria-hidden="true">The House</em></span></a></li><li><a href="#"><small>02</small><span class="t"><span>Collections</span><em aria-hidden="true">Collections</em></span></a></li><li><a href="#"><small>03</small><span class="t"><span>Craft</span><em aria-hidden="true">Craft</em></span></a></li><li><a href="#"><small>04</small><span class="t"><span>Appointments</span><em aria-hidden="true">Appointments</em></span></a></li></ul>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0a09;color:#efe6d6;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.mn{list-style:none;margin:0;padding:0;display:grid;gap:.4vmin}
.mn a{display:flex;align-items:baseline;gap:18px;color:#efe6d6;text-decoration:none;font:300 min(10vmin,60px)/1.12 'Cormorant Garamond',serif;transition:opacity .5s,transform .7s cubic-bezier(.16,1,.3,1)}
.mn small{width:26px;font:400 12px 'Jost',sans-serif;letter-spacing:.2em;color:#c9a96e;opacity:0;transform:translateX(-10px);transition:opacity .5s,transform .7s cubic-bezier(.16,1,.3,1)}
.mn .t{display:grid}
.mn .t>*{grid-area:1/1;transition:opacity .5s,transform .7s cubic-bezier(.16,1,.3,1)}
.mn em{font-style:italic;color:#d6b98c;opacity:0;transform:translateX(-8px)}
.mn:hover a,.mn.dim a{opacity:.25}
.mn a:hover,.mn a.demo{opacity:1;transform:translateX(16px)}
.mn a:hover small,.mn a.demo small{opacity:1;transform:none}
.mn a:hover .t span,.mn a.demo .t span{opacity:0;transform:translateX(8px)}
.mn a:hover em,.mn a.demo em{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const mn=document.getElementById('mn'),A=[...mn.querySelectorAll('a')];let k=0;
const it=setInterval(()=>{const on=k<A.length;mn.classList.toggle('dim',on);A.forEach((a,i)=>a.classList.toggle('demo',i===k));k=(k+1)%(A.length+1)},1200);
addEventListener('pointermove',()=>{clearInterval(it);mn.classList.remove('dim');A.forEach(a=>a.classList.remove('demo'))},{once:true});
</script>
```
