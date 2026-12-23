# Spotlight Reveal (Cursor & Trails)

> The page is dark except for a soft circle of light around the pointer that reveals the content beneath.

Source: https://promptium-jet.vercel.app/fx/spotlight.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#spotlight · Library: https://promptium-jet.vercel.app

Tags: cursor, css, reveal, mask

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--r`: spotlight radius
- `dim color`: rgba of the darkness

## Code

```html
<main><h1>Look closer.</h1><p>The light follows you.</p></main><div class="dark"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:linear-gradient(135deg,#1d4ed8,#9333ea,#f43f5e)}
main{position:fixed;inset:0;display:grid;place-content:center;text-align:center;color:#fff;font-family:-apple-system,system-ui,sans-serif}
h1{font-size:11vmin;margin:0;letter-spacing:-.04em}p{opacity:.8;font-size:3.4vmin}
.dark{--x:50%;--y:50%;--r:22vmin;position:fixed;inset:0;pointer-events:none;background:radial-gradient(circle var(--r) at var(--x) var(--y),transparent 0,rgba(0,0,0,.6) 60%,rgba(0,0,0,.96) 100%)}
</style>
<script>
const s=document.querySelector('.dark');let auto=true,tx=innerWidth/2,ty=innerHeight/2,cx=tx,cy=ty;
addEventListener('pointermove',e=>{auto=false;tx=e.clientX;ty=e.clientY});
(function loop(t){if(auto){tx=innerWidth/2+Math.cos(t/900)*innerWidth*.3;ty=innerHeight/2+Math.sin(t/700)*innerHeight*.25}
 cx+=(tx-cx)*.12;cy+=(ty-cy)*.12;s.style.setProperty('--x',cx+'px');s.style.setProperty('--y',cy+'px');requestAnimationFrame(loop)})(0);
</script>
```
