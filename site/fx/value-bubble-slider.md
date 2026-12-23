# Value Bubble Slider (Buttons & Hover)

> A range slider with a filled track and a floating value bubble that rides along with the thumb.

Source: https://promptium-jet.vercel.app/fx/value-bubble-slider.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#value-bubble-slider · Library: https://promptium-jet.vercel.app

Tags: css, form, slider, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `min / max`: range of the slider
- `#0a84ff`: track fill and bubble color
- `thumb size (26px)`: update the 13px / 26px offsets to match

## Code

```html
<div class="rs"><output>50</output><input type="range" min="0" max="100" step="any" value="50" aria-label="Value"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.rs{position:relative;width:min(80vw,340px);padding-top:44px;--p:50%;--v:.5}
.rs input{-webkit-appearance:none;appearance:none;display:block;width:100%;height:6px;margin:0;border-radius:9px;background:linear-gradient(90deg,#0a84ff var(--p),#ffffff1f var(--p));outline:none}
.rs input::-webkit-slider-thumb{-webkit-appearance:none;width:26px;height:26px;border-radius:50%;background:#fff;box-shadow:0 2px 8px #0006;cursor:grab;transition:transform .25s cubic-bezier(.3,1.5,.5,1)}
.rs input:active::-webkit-slider-thumb{transform:scale(1.2)}
.rs input::-moz-range-thumb{width:26px;height:26px;border:0;border-radius:50%;background:#fff;box-shadow:0 2px 8px #0006;cursor:grab}
.rs output{position:absolute;top:0;left:calc(13px + (100% - 26px)*var(--v));transform:translateX(-50%);min-width:24px;text-align:center;padding:6px 9px;border-radius:9px;background:#0a84ff;color:#fff;font-size:13px;font-weight:600;font-variant-numeric:tabular-nums}
.rs output::after{content:'';position:absolute;left:50%;bottom:-4px;width:8px;height:8px;margin-left:-4px;background:inherit;transform:rotate(45deg)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const r=document.querySelector('.rs input'),o=document.querySelector('.rs output'),w=document.querySelector('.rs');
function set(v){r.value=v;w.style.setProperty('--p',v+'%');w.style.setProperty('--v',v/100);o.textContent=Math.round(v)}
r.addEventListener('input',()=>set(+r.value));let auto=true;addEventListener('pointerdown',()=>auto=false,{once:true});
(function l(t){if(auto){set(50+Math.sin(t/900)*40);requestAnimationFrame(l)}})(0);
</script>
```
