# Live Avatar Ring (Buttons & Hover)

> An avatar inside a slowly rotating gradient ring with a pulsing halo and a LIVE tag.

Source: https://promptium-jet.vercel.app/fx/live-avatar-ring.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#live-avatar-ring · Library: https://promptium-jet.vercel.app

Tags: css, avatar, status, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `conic-gradient colors`: ring palette
- `4s`: ring rotation period
- `calc(100% - 4px)`: ring thickness

## Code

```html
<div class="av" tabindex="0"><i class="rg"></i><span class="ph">AB</span><b class="lv">LIVE</b></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}
.av{position:relative;width:120px;height:120px;display:grid;place-items:center;cursor:pointer;outline:none}
.rg{position:absolute;inset:0;border-radius:50%;background:conic-gradient(from var(--a),#ff9f0a,#ff375f,#bf5af2,#5e5ce6,#ff9f0a);-webkit-mask:radial-gradient(farthest-side,transparent calc(100% - 4px),#000 calc(100% - 3px));mask:radial-gradient(farthest-side,transparent calc(100% - 4px),#000 calc(100% - 3px));animation:sp 4s linear infinite}
@keyframes sp{to{--a:360deg}}
.av::after{content:'';position:absolute;inset:-6px;border-radius:50%;border:2px solid #ff375f;opacity:0;animation:pr 2s cubic-bezier(.2,.6,.3,1) infinite}@keyframes pr{0%{transform:scale(.95);opacity:.7}100%{transform:scale(1.25);opacity:0}}
.ph{width:104px;height:104px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#3a3a3c,#1c1c1e);font-size:32px;font-weight:600;color:#f5f5f7;transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.av:hover .ph,.av:focus-visible .ph{transform:scale(.93)}
.lv{position:absolute;bottom:-6px;padding:4px 10px;border-radius:6px;background:#ff375f;color:#fff;font-size:11px;letter-spacing:.08em;box-shadow:0 0 0 3px #0b0b0d;animation:pl 2s ease-in-out infinite}@keyframes pl{50%{transform:scale(1.08)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
