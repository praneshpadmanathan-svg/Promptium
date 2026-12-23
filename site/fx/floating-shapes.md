# Floating Shapes (Backgrounds)

> Playful rings, pills and triangles bobbing gently over a cream backdrop.

Source: https://promptium-jet.vercel.app/fx/floating-shapes.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#floating-shapes · Library: https://promptium-jet.vercel.app

Tags: css, background

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colors`: hex values in the CSS
- `size`: background-size / dimensions
- `duration`: animation speed

## Code

```html
<i class="ring" style="left:50vw;top:9vh;--c:#ff8a65;--s:4.9vmin;animation-duration:16s;animation-delay:-5s"></i><i class="dotc" style="left:56vw;top:82vh;--c:#5c6bc0;--s:7.8vmin;animation-duration:24s;animation-delay:-10s"></i><i class="tri" style="left:36vw;top:68vh;--c:#1d1d1f;--s:7.9vmin;animation-duration:18s;animation-delay:-2s"></i><i class="pill" style="left:52vw;top:37vh;--c:#5c6bc0;--s:6.9vmin;animation-duration:18s;animation-delay:-6s"></i><i class="sq" style="left:47vw;top:63vh;--c:#ff8a65;--s:6.3vmin;animation-duration:22s;animation-delay:-13s"></i><i class="ring" style="left:82vw;top:59vh;--c:#ffd54f;--s:5.2vmin;animation-duration:24s;animation-delay:-0s"></i><i class="dotc" style="left:74vw;top:4vh;--c:#1d1d1f;--s:4.3vmin;animation-duration:22s;animation-delay:-20s"></i><i class="tri" style="left:16vw;top:17vh;--c:#ff8a65;--s:4.3vmin;animation-duration:15s;animation-delay:-19s"></i><i class="pill" style="left:42vw;top:30vh;--c:#ffd54f;--s:8.3vmin;animation-duration:14s;animation-delay:-4s"></i><i class="sq" style="left:37vw;top:53vh;--c:#ffd54f;--s:5.8vmin;animation-duration:22s;animation-delay:-14s"></i><i class="ring" style="left:17vw;top:33vh;--c:#ffd54f;--s:6.1vmin;animation-duration:19s;animation-delay:-12s"></i><i class="dotc" style="left:23vw;top:38vh;--c:#ff8a65;--s:4.6vmin;animation-duration:24s;animation-delay:-6s"></i><i class="tri" style="left:6vw;top:44vh;--c:#1d1d1f;--s:4.2vmin;animation-duration:17s;animation-delay:-5s"></i><i class="pill" style="left:55vw;top:51vh;--c:#1d1d1f;--s:7.3vmin;animation-duration:25s;animation-delay:-17s"></i><i class="sq" style="left:37vw;top:42vh;--c:#5c6bc0;--s:6.2vmin;animation-duration:24s;animation-delay:-1s"></i><i class="ring" style="left:56vw;top:11vh;--c:#1d1d1f;--s:7.4vmin;animation-duration:15s;animation-delay:-1s"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#fff7ef}i{position:fixed;width:var(--s);height:var(--s);animation:fl ease-in-out infinite alternate}.ring{border:.9vmin solid var(--c);border-radius:50%;box-sizing:border-box}.dotc{background:var(--c);border-radius:50%;transform:scale(.6)}.tri{background:var(--c);clip-path:polygon(50% 0,100% 100%,0 100%)}.pill{background:var(--c);height:calc(var(--s) * .4);border-radius:99px}.sq{border:.9vmin solid var(--c);border-radius:20%;box-sizing:border-box}@keyframes fl{0%{transform:translate(0,0) rotate(0)}100%{transform:translate(3vmin,-4vmin) rotate(60deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
