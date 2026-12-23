# Lantern Glow (Backgrounds)

> Paper lanterns at different depths hang in a warm dusk, bobbing slightly and breathing light, the far ones soft and out of focus.

Source: https://promptium-jet.vercel.app/fx/lantern-glow.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#lantern-glow · Library: https://promptium-jet.vercel.app

Tags: css, background, light, warm, festive

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `11 lanterns`: count and placement
- `--b`: depth blur
- `#ffc46b`: lantern colour

## Code

```html
<i style="left:65vw;top:28vh;--s:18.9vmin;--b:0.0px;--d:8.6s;--k:-7.5s;opacity:0.88"></i><i style="left:34vw;top:33vh;--s:16.0vmin;--b:0.0px;--d:6.1s;--k:-6.7s;opacity:0.82"></i><i style="left:79vw;top:26vh;--s:12.8vmin;--b:0.6px;--d:7.3s;--k:-7.3s;opacity:0.76"></i><i style="left:13vw;top:66vh;--s:21.7vmin;--b:0.0px;--d:7.1s;--k:-5.9s;opacity:0.93"></i><i style="left:86vw;top:46vh;--s:11.2vmin;--b:1.4px;--d:9.6s;--k:-6.7s;opacity:0.72"></i><i style="left:79vw;top:44vh;--s:19.1vmin;--b:0.0px;--d:8.3s;--k:-0.6s;opacity:0.88"></i><i style="left:4vw;top:33vh;--s:10.1vmin;--b:1.9px;--d:10.3s;--k:-2.1s;opacity:0.70"></i><i style="left:44vw;top:19vh;--s:14.2vmin;--b:0.0px;--d:8.6s;--k:-1.0s;opacity:0.78"></i><i style="left:73vw;top:14vh;--s:7.0vmin;--b:3.5px;--d:8.4s;--k:-7.8s;opacity:0.64"></i><i style="left:88vw;top:39vh;--s:13.5vmin;--b:0.3px;--d:9.0s;--k:-4.0s;opacity:0.77"></i><i style="left:42vw;top:43vh;--s:21.2vmin;--b:0.0px;--d:6.6s;--k:-2.9s;opacity:0.92"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:radial-gradient(ellipse at 50% 120%,#2c1708,#0a0605 70%)}i{position:fixed;width:var(--s);height:calc(var(--s)*1.15);border-radius:46% 46% 42% 42%;background:radial-gradient(circle at 50% 45%,#fff1d0 0,#ffc46b 30%,#e07a2a 62%,#e07a2a00 72%);filter:blur(var(--b));box-shadow:0 0 calc(var(--s)*.8) calc(var(--s)*.1) #ff9a3c30;animation:f var(--d) ease-in-out infinite alternate,g calc(var(--d)*.7) ease-in-out infinite alternate;animation-delay:var(--k)}@keyframes f{to{transform:translateY(-3vh)}}@keyframes g{from{filter:blur(var(--b)) brightness(.85)}to{filter:blur(var(--b)) brightness(1.05)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
