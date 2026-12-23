# Swoop Underline Links (Buttons & Hover)

> Italic serif navigation links where a hand-drawn curved underline swoops in beneath the hovered link and the ink deepens to oxblood.

Source: https://promptium-jet.vercel.app/fx/swoop-underline-links.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#swoop-underline-links · Library: https://promptium-jet.vercel.app

Tags: css, hover, link, svg, navigation

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `path d`: curve of the swoop
- `#9c7a3c`: underline color
- `auto-demo`: walks through the links; stops on the first pointer move

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,400&display=swap" rel="stylesheet">

<nav><a class="sw" href="#">Maison<svg viewBox="0 0 120 20" preserveAspectRatio="none" aria-hidden="true"><path d="M2 12 C 30 2, 60 20, 118 6" pathLength="1"/></svg></a><a class="sw" href="#">Collections<svg viewBox="0 0 120 20" preserveAspectRatio="none" aria-hidden="true"><path d="M2 12 C 30 2, 60 20, 118 6" pathLength="1"/></svg></a><a class="sw" href="#">Rendez-vous<svg viewBox="0 0 120 20" preserveAspectRatio="none" aria-hidden="true"><path d="M2 12 C 30 2, 60 20, 118 6" pathLength="1"/></svg></a></nav>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f4efe6;color:#2a241c;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
nav{display:flex;flex-wrap:wrap;justify-content:center;gap:44px}
.sw{position:relative;font:italic 400 32px/1 'Cormorant Garamond',serif;color:#2a241c;text-decoration:none;padding:4px 2px 14px;transition:color .5s}
.sw svg{position:absolute;left:-4%;bottom:0;width:108%;height:14px;overflow:visible}
.sw path{fill:none;stroke:#9c7a3c;stroke-width:1.5;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset .7s cubic-bezier(.65,0,.35,1)}
.sw:hover path,.sw.demo path{stroke-dashoffset:0}
.sw:hover,.sw.demo{color:#7a2e2e}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const L=[...document.querySelectorAll('.sw')];let k=0;
const it=setInterval(()=>{L.forEach((l,i)=>l.classList.toggle('demo',i===k));k=(k+1)%(L.length+1)},1100);
addEventListener('pointermove',()=>{clearInterval(it);L.forEach(l=>l.classList.remove('demo'))},{once:true});
</script>
```
