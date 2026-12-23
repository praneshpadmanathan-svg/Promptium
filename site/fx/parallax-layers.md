# Parallax Depth (3D)

> Stacked mountain layers that shift at different depths as the pointer moves.

Source: https://promptium-jet.vercel.app/fx/parallax-layers.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#parallax-layers · Library: https://promptium-jet.vercel.app

Tags: 3d, css, canvas

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `perspective`: depth of the 3D camera
- `rotation speed`: animation duration
- `colors`: hex values

## Code

```html
<div class="sc"><svg class="ly" style="--k:0" viewBox="0 0 1000 400" preserveAspectRatio="none"><path fill="#3b2a5c" d="M0 300 L120 170 L300 260 L480 120 L650 240 L820 150 L1000 260 V400 H0Z"/></svg><svg class="ly" style="--k:1" viewBox="0 0 1000 400" preserveAspectRatio="none"><path fill="#5b3c7a" d="M0 260 L160 145 L300 230 L500 100 L650 210 L790 125 L1000 225 V400 H0Z"/></svg><svg class="ly" style="--k:2" viewBox="0 0 1000 400" preserveAspectRatio="none"><path fill="#8a4f8a" d="M0 220 L200 120 L300 200 L520 80 L650 180 L760 100 L1000 190 V400 H0Z"/></svg><svg class="ly" style="--k:3" viewBox="0 0 1000 400" preserveAspectRatio="none"><path fill="#c46a8a" d="M0 180 L240 95 L300 170 L540 60 L650 150 L730 75 L1000 155 V400 H0Z"/></svg></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:linear-gradient(#ffb38a,#ff7a8a)}.ly{position:fixed;left:-10%;width:120%;bottom:-5%;height:70%;transition:transform .2s}.ly[style*='--k:1']{height:55%}.ly[style*='--k:2']{height:40%}.ly[style*='--k:3']{height:28%}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const L=[...document.querySelectorAll('.ly')].reverse();let auto=true;function mv(px,py){L.forEach((l,i)=>{const k=(i+1)*14;l.style.transform=`translate(${-px*k}px,${-py*k*.4}px)`})}addEventListener('pointermove',e=>{auto=false;mv(e.clientX/innerWidth-.5,e.clientY/innerHeight-.5)});(function l(t){if(auto){mv(Math.sin(t/1500)*.5,Math.cos(t/2000)*.5);requestAnimationFrame(l)}})(0);
</script>
```
