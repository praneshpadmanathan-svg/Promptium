# Light Pillars (Backgrounds)

> Tall slanted beams of light hang in a hazy dark hall, each fading in and out on its own slow rhythm.

Source: https://promptium-jet.vercel.app/fx/light-pillars.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#light-pillars · Library: https://promptium-jet.vercel.app

Tags: css, background, light, atmosphere, dark

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `9 beams`: count and placement
- `--t`: fade cycle per beam
- `#fff6e2`: beam colour

## Code

```html
<i style="left:-1vw;--w:5.6vw;--b:22px;--t:13.4s;--k:-7.2s"></i><i style="left:9vw;--w:7.5vw;--b:17px;--t:14.8s;--k:-2.4s"></i><i style="left:59vw;--w:7.0vw;--b:14px;--t:14.3s;--k:-10.9s"></i><i style="left:60vw;--w:7.9vw;--b:22px;--t:10.6s;--k:-2.0s"></i><i style="left:77vw;--w:11.9vw;--b:14px;--t:10.5s;--k:-5.6s"></i><i style="left:18vw;--w:9.5vw;--b:24px;--t:9.0s;--k:-9.8s"></i><i style="left:9vw;--w:7.6vw;--b:24px;--t:13.1s;--k:-5.5s"></i><i style="left:-1vw;--w:6.9vw;--b:23px;--t:13.2s;--k:-13.1s"></i><i style="left:11vw;--w:9.3vw;--b:19px;--t:15.6s;--k:-14.0s"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:linear-gradient(#0b0d12,#050608)}body::after{content:'';position:fixed;left:0;right:0;bottom:0;height:30vh;background:radial-gradient(60% 80% at 50% 100%,#f4e4c422,#0000)}i{position:fixed;top:-10vh;height:120vh;width:var(--w);background:linear-gradient(#fff6e2aa,#f4e4c433 55%,#0000);filter:blur(var(--b));transform:skewX(-8deg);opacity:.35;animation:p var(--t) ease-in-out infinite;animation-delay:var(--k)}@keyframes p{0%,100%{opacity:.06}50%{opacity:.6}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
