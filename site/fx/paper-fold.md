# Paper Fold (3D)

> An invitation card folds its top half down over the bottom in 3D, with soft shading as the paper bends, then opens again.

Source: https://promptium-jet.vercel.app/fx/paper-fold.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#paper-fold · Library: https://promptium-jet.vercel.app

Tags: css, 3d, fold, card

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `rotateX(-178deg)`: how far it folds
- `5s`: full fold cycle
- `shade keyframes`: darkening while the paper bends

## Code

```html
<div class="sc"><div class="card"><div class="bot"><p>See you there</p><small>Saturday, seven o'clock</small></div><div class="top"><div class="f"><h3>You're invited</h3></div><div class="bk"></div></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#efe9e1;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sc{perspective:1100px}.card{position:relative;width:min(70vw,280px,48vh);aspect-ratio:4/5;transform:rotateX(16deg);transform-style:preserve-3d}
.bot,.top{position:absolute;left:0;right:0;height:50%}
.bot{bottom:0;display:grid;place-content:center;text-align:center;border-radius:0 0 14px 14px;background:#fff;box-shadow:0 30px 50px #0000002a}.bot p{margin:0;font-size:18px;font-weight:600}.bot small{color:#86868b;font-size:13px}
.bot::after{content:'';position:absolute;inset:0;border-radius:inherit;background:#0000;animation:bs 5s cubic-bezier(.65,0,.35,1) infinite}@keyframes bs{0%,15%,95%,100%{background:#0000}40%,70%{background:#0000001a}}
.top{top:0;transform-origin:bottom;transform-style:preserve-3d;animation:fold 5s cubic-bezier(.65,0,.35,1) infinite}
.f,.bk{position:absolute;inset:0;backface-visibility:hidden}
.f{display:grid;place-items:center;border-radius:14px 14px 0 0;background:linear-gradient(#fff,#f6f6f8)}.f h3{margin:0;font-size:22px;letter-spacing:-.02em}
.f::after{content:'';position:absolute;inset:0;border-radius:inherit;background:linear-gradient(#0000,#00000033);opacity:0;animation:sh 5s cubic-bezier(.65,0,.35,1) infinite}@keyframes sh{0%,15%,95%,100%{opacity:0}32%{opacity:1}45%{opacity:0}}
.bk{transform:rotateX(180deg);border-radius:0 0 14px 14px;background:radial-gradient(#d9d9e3 1px,transparent 1.5px) 0 0/12px 12px,linear-gradient(#ececf1,#f8f8fa)}
@keyframes fold{0%,15%{transform:rotateX(0)}45%,65%{transform:rotateX(-178deg)}95%,100%{transform:rotateX(0)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
