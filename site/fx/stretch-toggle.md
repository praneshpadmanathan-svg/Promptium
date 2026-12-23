# Stretch Toggle (Buttons & Hover)

> Settings switches whose knob stretches as it travels and widens slightly while pressed, like a native control.

Source: https://promptium-jet.vercel.app/fx/stretch-toggle.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#stretch-toggle · Library: https://promptium-jet.vercel.app

Tags: css, toggle, switch, settings

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `left / right transitions`: the staggered edges create the stretch
- `#34c759`: on color
- `52px x 32px`: track size; knob insets follow

## Code

```html
<div class="ls"><label class="rw"><span>Notifications</span><input type="checkbox" checked><i class="sw"><b></b></i></label><label class="rw"><span>Auto-save</span><input type="checkbox"><i class="sw"><b></b></i></label><label class="rw"><span>Sync across devices</span><input type="checkbox" checked><i class="sw"><b></b></i></label></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#f5f5f7;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ls{width:min(86vw,360px);background:#fff;border-radius:16px;box-shadow:0 1px 2px #0000000d,0 8px 24px #0000000f;padding:0 16px}
.rw{position:relative;display:flex;align-items:center;justify-content:space-between;padding:14px 0;font-size:16px;cursor:pointer;-webkit-tap-highlight-color:transparent}.rw+.rw{border-top:1px solid #e8e8ed}
.rw input{position:absolute;opacity:0;pointer-events:none}
.sw{position:relative;flex:none;width:52px;height:32px;border-radius:16px;background:#e9e9ea;transition:background .35s}
.sw b{position:absolute;top:2px;bottom:2px;left:2px;right:22px;border-radius:14px;background:#fff;box-shadow:0 2px 6px #0003,0 0 1px #0003;transition:left .3s cubic-bezier(.4,0,.2,1),right .3s cubic-bezier(.4,0,.2,1) .08s}
input:checked+.sw{background:#34c759}input:checked+.sw b{left:22px;right:2px;transition:right .3s cubic-bezier(.4,0,.2,1),left .3s cubic-bezier(.4,0,.2,1) .08s}
.rw:active input:not(:checked)+.sw b{right:14px}.rw:active input:checked+.sw b{left:14px}
input:focus-visible+.sw{box-shadow:0 0 0 3px #0071e366}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const cb=[...document.querySelectorAll('.rw input')];let k=0;const it=setInterval(()=>{cb[k++%cb.length].click()},1100);addEventListener('pointerdown',()=>clearInterval(it),{once:true});
</script>
```
