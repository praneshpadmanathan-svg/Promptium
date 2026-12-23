# Page Turn (3D)

> An open book whose right page lifts and turns over to the left in 3D, shading as it passes the spine.

Source: https://promptium-jet.vercel.app/fx/page-turn.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#page-turn · Library: https://promptium-jet.vercel.app

Tags: css, 3d, book, page

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `4s`: one page turn
- `repeating-linear-gradient`: the ruled text lines
- `perspective:1400px`: curl depth

## Code

```html
<div class="bk"><div class="pg l"></div><div class="pg r"></div><div class="fl"><div class="fr"></div><div class="bk2"></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#e7e3dc;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.bk{position:relative;width:min(84vw,460px,120vh);aspect-ratio:3/2;perspective:1400px}
.bk::before{content:'';position:absolute;left:4%;right:4%;bottom:-16px;height:26px;border-radius:50%;background:#00000033;filter:blur(14px)}
.pg,.fl>div{box-sizing:border-box;padding:9% 8%;background:repeating-linear-gradient(#0000 0 14px,#e4e4ea 14px 17px) content-box,#fbfbfd}
.pg{position:absolute;top:0;bottom:0;width:50%}
.l,.bk2{border-radius:10px 2px 2px 10px;box-shadow:inset -16px 0 22px -16px #00000030}.r,.fr{border-radius:2px 10px 10px 2px;box-shadow:inset 16px 0 22px -16px #00000030}
.l{left:0}.r{right:0}
.fl{position:absolute;top:0;bottom:0;left:50%;width:50%;transform-origin:left;transform-style:preserve-3d;animation:turn 4s cubic-bezier(.6,0,.3,1) infinite}
.fl>div{position:absolute;inset:0;backface-visibility:hidden}.bk2{transform:rotateY(180deg)}
.fl>div::after{content:'';position:absolute;inset:0;border-radius:inherit;background:linear-gradient(90deg,#00000026,#0000 60%);opacity:0;animation:sh 4s cubic-bezier(.6,0,.3,1) infinite}
@keyframes turn{0%,20%{transform:rotateY(0)}70%,100%{transform:rotateY(-180deg)}}@keyframes sh{0%,20%,70%,100%{opacity:0}45%{opacity:1}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
