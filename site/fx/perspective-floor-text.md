# Perspective Floor Text (3D)

> Lines of text lie on a tilted floor and glide away toward a fading horizon in an endless loop.

Source: https://promptium-jet.vercel.app/fx/perspective-floor-text.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#perspective-floor-text · Library: https://promptium-jet.vercel.app

Tags: css, 3d, text, perspective

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `rotateX(58deg)`: floor tilt
- `16s`: scroll speed (content is doubled for a seamless loop)
- `mask`: where the horizon fades

## Code

```html
<div class="fl"><div class="cr"><div class="mv"><p>Make it simple.</p><p>Make it clear.</p><p>Make it fast.</p><p>Make it yours.</p><p>Then make it better.</p><p>Make it simple.</p><p>Make it clear.</p><p>Make it fast.</p><p>Make it yours.</p><p>Then make it better.</p></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
body{background:linear-gradient(#05060a,#0b1020 55%,#141a33)!important}
.fl{position:fixed;inset:0;perspective:340px;perspective-origin:50% 25%;overflow:hidden;-webkit-mask:linear-gradient(#0000 10%,#000 50%);mask:linear-gradient(#0000 10%,#000 50%)}
.cr{position:absolute;left:50%;bottom:0;width:min(84vw,600px);transform:translateX(-50%) rotateX(58deg);transform-origin:50% 100%}
.mv{animation:up 16s linear infinite}@keyframes up{to{transform:translateY(-50%)}}
.mv p{margin:0;padding:.3em 0;text-align:center;font-size:clamp(30px,7vw,64px);font-weight:700;letter-spacing:-.035em;color:#f5f5f7}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
