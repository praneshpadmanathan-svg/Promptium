# Before & After Drag (Buttons & Hover)

> Drag the handle to compare an architect's blueprint sketch with the finished rendering of the same facade; it sways on its own until you take hold.

Source: https://promptium-jet.vercel.app/fx/before-after-drag.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#before-after-drag · Library: https://promptium-jet.vercel.app

Tags: interactive, compare, drag, architecture

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--p`: divider position in percent
- `facade()`: Python helper that draws both versions from one shape list
- `32 / .0009`: auto-sway range and speed

## Code

```html
<div class="ba" id="ba" role="slider" aria-label="Compare sketch and render" aria-valuemin="0" aria-valuemax="100"><svg viewBox="0 0 600 400" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="sy" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fb6d6"/><stop offset="1" stop-color="#f1dcc0"/></linearGradient><linearGradient id="st" x1="0" x2="1"><stop offset="0" stop-color="#d9cbb0"/><stop offset=".5" stop-color="#f2e9d6"/><stop offset="1" stop-color="#cbbb9c"/></linearGradient><pattern id="gp" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#2a3b5c22" stroke-width=".5"/></pattern></defs><rect width="600" height="400" fill="url(#sy)"/><circle cx="470" cy="90" r="30" fill="#fff4dc"/><rect x="40" y="120" width="520" height="250" fill="url(#st)" stroke="#a8977a" stroke-width=".6"/><polygon points="30,122 300,40 570,122" fill="url(#st)" stroke="#a8977a" stroke-width=".6"/><rect x="20" y="370" width="560" height="14" fill="url(#st)" stroke="#a8977a" stroke-width=".6"/><rect x="0" y="384" width="600" height="16" fill="url(#st)" stroke="#a8977a" stroke-width=".6"/><rect x="78" y="140" width="34" height="220" fill="url(#st)" stroke="#a8977a" stroke-width=".6"/><rect x="170" y="140" width="34" height="220" fill="url(#st)" stroke="#a8977a" stroke-width=".6"/><rect x="354" y="140" width="34" height="220" fill="url(#st)" stroke="#a8977a" stroke-width=".6"/><rect x="446" y="140" width="34" height="220" fill="url(#st)" stroke="#a8977a" stroke-width=".6"/><path d="M262 370 V230 a38 38 0 0 1 76 0 V370 Z" fill="#2a1e14" stroke="#c9a96e" stroke-width="1.5"/><rect x="66" y="128" width="58" height="12" fill="url(#st)" stroke="#a8977a" stroke-width=".6"/><rect x="158" y="128" width="58" height="12" fill="url(#st)" stroke="#a8977a" stroke-width=".6"/><rect x="342" y="128" width="58" height="12" fill="url(#st)" stroke="#a8977a" stroke-width=".6"/><rect x="434" y="128" width="58" height="12" fill="url(#st)" stroke="#a8977a" stroke-width=".6"/><rect y="384" width="600" height="16" fill="#b9aa8c"/></svg><svg class="b" viewBox="0 0 600 400" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="sy" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fb6d6"/><stop offset="1" stop-color="#f1dcc0"/></linearGradient><linearGradient id="st" x1="0" x2="1"><stop offset="0" stop-color="#d9cbb0"/><stop offset=".5" stop-color="#f2e9d6"/><stop offset="1" stop-color="#cbbb9c"/></linearGradient><pattern id="gp" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#2a3b5c22" stroke-width=".5"/></pattern></defs><rect width="600" height="400" fill="#f4efe4"/><rect width="600" height="400" fill="url(#gp)"/><rect x="40" y="120" width="520" height="250" fill="none" stroke="#2a3b5c" stroke-width="1.1"/><polygon points="30,122 300,40 570,122" fill="none" stroke="#2a3b5c" stroke-width="1.1"/><rect x="20" y="370" width="560" height="14" fill="none" stroke="#2a3b5c" stroke-width="1.1"/><rect x="0" y="384" width="600" height="16" fill="none" stroke="#2a3b5c" stroke-width="1.1"/><rect x="78" y="140" width="34" height="220" fill="none" stroke="#2a3b5c" stroke-width="1.1"/><rect x="170" y="140" width="34" height="220" fill="none" stroke="#2a3b5c" stroke-width="1.1"/><rect x="354" y="140" width="34" height="220" fill="none" stroke="#2a3b5c" stroke-width="1.1"/><rect x="446" y="140" width="34" height="220" fill="none" stroke="#2a3b5c" stroke-width="1.1"/><path d="M262 370 V230 a38 38 0 0 1 76 0 V370 Z" fill="none" stroke="#2a3b5c" stroke-width="1.1"/><rect x="66" y="128" width="58" height="12" fill="none" stroke="#2a3b5c" stroke-width="1.1"/><rect x="158" y="128" width="58" height="12" fill="none" stroke="#2a3b5c" stroke-width="1.1"/><rect x="342" y="128" width="58" height="12" fill="none" stroke="#2a3b5c" stroke-width="1.1"/><rect x="434" y="128" width="58" height="12" fill="none" stroke="#2a3b5c" stroke-width="1.1"/><path d="M40 30 H560 M40 24 V36 M560 24 V36" stroke="#a87b35" stroke-width=".8"/><text x="300" y="22" text-anchor="middle" font-family="ui-monospace,monospace" font-size="10" fill="#a87b35">24 600 mm</text></svg><div class="hd"><span>‹ ›</span></div><small class="la">Sketch</small><small class="lb">Finished</small></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ba{position:relative;width:min(88vw,640px);aspect-ratio:3/2;overflow:hidden;touch-action:none;cursor:ew-resize;box-shadow:0 30px 60px #0008;outline:none}.ba>svg{position:absolute;inset:0;width:100%;height:100%}.b{clip-path:inset(0 calc(100% - var(--p,50%)) 0 0)}.hd{position:absolute;top:0;bottom:0;left:var(--p,50%);width:1px;background:#f3eee4;box-shadow:0 0 12px #0006}.hd span{position:absolute;left:50%;top:50%;width:44px;height:44px;margin:-22px;border-radius:50%;background:#0b0b0dcc;border:1px solid #c9a96e;color:#e2c58f;display:grid;place-items:center;font:16px/1 Georgia,serif;letter-spacing:.2em;text-indent:.2em}.la,.lb{position:absolute;top:14px;font:500 9px system-ui;letter-spacing:.3em;text-transform:uppercase;padding:6px 10px;background:#0b0b0d99;color:#efe6d4}.la{left:14px}.lb{right:14px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const ba=document.getElementById('ba');let p=50,auto=true,drag=false;ba.tabIndex=0;
function setp(v){p=Math.max(0,Math.min(100,v));ba.style.setProperty('--p',p.toFixed(2)+'%');ba.setAttribute('aria-valuenow',Math.round(p))}
function fromE(e){const r=ba.getBoundingClientRect();setp((e.clientX-r.left)/r.width*100)}
ba.addEventListener('pointerdown',e=>{auto=false;drag=true;ba.setPointerCapture(e.pointerId);fromE(e)});ba.addEventListener('pointermove',e=>{if(drag)fromE(e)});ba.addEventListener('pointerup',()=>drag=false);
addEventListener('pointermove',()=>auto=false,{once:true});ba.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'){auto=false;setp(p-4)}if(e.key==='ArrowRight'){auto=false;setp(p+4)}});
(function l(t){if(auto)setp(50+32*Math.sin(t*(RM?.0003:.0009)));requestAnimationFrame(l)})(0);
</script>
```
