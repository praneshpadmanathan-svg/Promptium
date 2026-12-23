# Scatter & Gather (Text)

> Letters fly in from random positions and angles, snap into a word, then scatter outward again.

Source: https://promptium-jet.vercel.app/fx/scatter-gather.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#scatter-gather · Library: https://promptium-jet.vercel.app

Tags: text, letters, js, entrance

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--x / --y range`: how far letters start (40vw, 30vh)
- `--r range`: starting rotation
- `animation duration`: cycle length

## Code

```html
<h1 id="h"><span class="l" style="--i:0">A</span><span class="l" style="--i:1">s</span><span class="l" style="--i:2">s</span><span class="l" style="--i:3">e</span><span class="l" style="--i:4">m</span><span class="l" style="--i:5">b</span><span class="l" style="--i:6">l</span><span class="l" style="--i:7">e</span></h1>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}h1{font-size:15vmin;font-weight:800}.l{display:inline-block;animation:g 6s infinite backwards;animation-delay:calc(var(--i)*.04s)}@keyframes g{0%{transform:translate(var(--x),var(--y)) rotate(var(--r)) scale(.6);opacity:0;filter:blur(6px);animation-timing-function:cubic-bezier(.22,1,.36,1)}35%,78%{transform:none;opacity:1;filter:blur(0);animation-timing-function:cubic-bezier(.64,0,.78,0)}100%{transform:translate(calc(var(--x)*-.6),calc(var(--y)*-.6)) rotate(calc(var(--r)*-1)) scale(.6);opacity:0;filter:blur(6px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
document.querySelectorAll('.l').forEach(s=>{const r=()=>Math.random()*2-1;s.style.setProperty('--x',(r()*40).toFixed(1)+'vw');s.style.setProperty('--y',(r()*30).toFixed(1)+'vh');s.style.setProperty('--r',(r()*120).toFixed(0)+'deg')});
</script>
```
