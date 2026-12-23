# Blob Follower (Cursor & Trails)

> A large blurred color blob trailing lazily behind the pointer, lighting the page.

Source: https://promptium-jet.vercel.app/fx/blob-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#blob-cursor · Library: https://promptium-jet.vercel.app

Tags: cursor, interactive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colors`: hex values
- `size`: effect size in px
- `auto-demo`: moves on its own until the pointer moves; keep or remove

## Code

```html
<i class="blob"></i><h1>Follow</h1>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#0b0b10;display:grid;place-items:center;color:#fff;font:700 14vmin -apple-system,system-ui,sans-serif;letter-spacing:-.05em}.blob{position:fixed;left:0;top:0;width:40vmin;height:40vmin;margin:-20vmin;border-radius:50%;background:linear-gradient(#ff375f,#5e5ce6);filter:blur(50px);opacity:.75;animation:sp 6s linear infinite;pointer-events:none}h1{margin:0;position:relative;mix-blend-mode:difference}@keyframes sp{to{rotate:1turn}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const b=document.querySelector('.blob');let tx=innerWidth/2,ty=innerHeight/2,cx=tx,cy=ty,auto=true;addEventListener('pointermove',e=>{auto=false;tx=e.clientX;ty=e.clientY});(function l(t){if(auto){tx=innerWidth/2+Math.cos(t/1200)*innerWidth*.3;ty=innerHeight/2+Math.sin(t/900)*innerHeight*.3}cx+=(tx-cx)*.05;cy+=(ty-cy)*.05;b.style.translate=`${cx}px ${cy}px`;requestAnimationFrame(l)})(0);
</script>
```
