# Swash Underline Links (Buttons & Hover)

> Serif navigation links whose underline is a calligraphic swash that draws itself in gold on hover and withdraws on leave.

Source: https://promptium-jet.vercel.app/fx/swash-underline-links.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#swash-underline-links · Library: https://promptium-jet.vercel.app

Tags: css, svg, links, underline

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `path d`: the swash shape
- `.8s`: draw duration
- `#c9a96e`: ink color

## Code

```html
<nav><a class="sw" href="#">Collections<svg viewBox="0 0 200 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M2 12 C 40 4, 90 18, 130 9 S 185 6, 198 13"/></svg></a><a class="sw" href="#">Maison<svg viewBox="0 0 200 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M2 12 C 40 4, 90 18, 130 9 S 185 6, 198 13"/></svg></a><a class="sw" href="#">Journal<svg viewBox="0 0 200 20" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M2 12 C 40 4, 90 18, 130 9 S 185 6, 198 13"/></svg></a></nav>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
nav{display:flex;gap:clamp(22px,6vw,52px);flex-wrap:wrap;justify-content:center}.sw{position:relative;padding:6px 0;color:#efe8da;font:400 clamp(20px,4vmin,28px)/1 Georgia,serif;text-decoration:none;transition:color .5s}.sw svg{position:absolute;left:-4%;width:108%;bottom:-12px;height:14px;overflow:visible}.sw path{fill:none;stroke:#c9a96e;stroke-width:1.4;stroke-linecap:round;vector-effect:non-scaling-stroke;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset .8s cubic-bezier(.6,0,.2,1)}.sw:hover,.sw.demo{color:#fff}.sw:hover path,.sw.demo path{stroke-dashoffset:0}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const Ls=[...document.querySelectorAll('.sw')];let k=0;const it=setInterval(()=>{Ls.forEach((l,i)=>l.classList.toggle('demo',i===k%Ls.length));k++},1300);addEventListener('pointermove',()=>{clearInterval(it);Ls.forEach(l=>l.classList.remove('demo'))},{once:true});
</script>
```
