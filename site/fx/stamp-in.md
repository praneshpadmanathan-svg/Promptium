# Stamp In (Text)

> A bordered label slams down at an angle like a rubber stamp, with a faint ring pulsing out on impact.

Source: https://promptium-jet.vercel.app/fx/stamp-in.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#stamp-in · Library: https://promptium-jet.vercel.app

Tags: text, badge, css-only, playful

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `label`: the stamped word
- `color`: #d93a2b ink
- `rotate`: -8deg resting angle

## Code

```html
<div class="s"><span>Approved</span></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f6f1e7;color:#222;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.s{position:relative}.s span{display:block;padding:.18em .5em;border:.09em solid #d93a2b;border-radius:.18em;color:#d93a2b;font-size:11vmin;font-weight:800;letter-spacing:.06em;text-transform:uppercase;transform:rotate(-8deg);animation:s 4.5s infinite}.s::after{content:'';position:absolute;inset:-8%;border-radius:2vmin;border:2px solid #d93a2b;opacity:0;animation:r 4.5s infinite}@keyframes s{0%{transform:rotate(-14deg) scale(2.4);opacity:0;animation-timing-function:cubic-bezier(.55,0,.9,.4)}14%{transform:rotate(-8deg) scale(.94);opacity:1;animation-timing-function:cubic-bezier(.2,.8,.3,1)}22%,82%{transform:rotate(-8deg) scale(1);opacity:1}100%{transform:rotate(-8deg) scale(1);opacity:0}}@keyframes r{0%,13%{opacity:0;transform:rotate(-8deg) scale(.9)}15%{opacity:.6}40%,100%{opacity:0;transform:rotate(-8deg) scale(1.35)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
