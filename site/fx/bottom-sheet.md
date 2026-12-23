# Bottom Sheet (Buttons & Hover)

> A sheet that slides up from the bottom of a phone screen while the page behind recedes and dims.

Source: https://promptium-jet.vercel.app/fx/bottom-sheet.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#bottom-sheet · Library: https://promptium-jet.vercel.app

Tags: css, sheet, mobile, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `cubic-bezier(.32,.72,0,1)`: the native-feeling sheet curve
- `scale(.92)`: how far the page recedes
- `.ap i delays`: stagger of the share targets

## Code

```html
<div class="ph"><div class="scr"><div class="pg"><b></b><i></i><i></i><i class="s"></i><button class="op">Share</button></div><div class="bd"></div><div class="sh"><span class="hd"></span><h4>Share to</h4><div class="ap"><i style="--c:#30d158"></i><i style="--c:#0a84ff"></i><i style="--c:#ff9f0a"></i><i style="--c:#bf5af2"></i></div><button class="cn">Cancel</button></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#e8e8ed;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ph{height:min(88vh,560px);aspect-ratio:9/19;padding:9px;border-radius:46px;background:#1d1d1f;box-shadow:0 30px 60px #0003}
.scr{position:relative;height:100%;border-radius:38px;overflow:hidden;background:#000}
.pg{position:absolute;inset:0;background:#f5f5f7;padding:56px 20px 24px;display:flex;flex-direction:column;gap:12px;border-radius:38px;transition:transform .55s cubic-bezier(.32,.72,0,1),border-radius .55s,filter .55s}
.open .pg{transform:scale(.92) translateY(14px);border-radius:22px;filter:brightness(.8)}
.pg b{height:28%;border-radius:18px;background:linear-gradient(135deg,#ffd60a,#ff9f0a)}.pg i{height:12px;border-radius:6px;background:#e3e3e8}.pg i.s{width:60%}
.op,.cn{all:unset;cursor:pointer;box-sizing:border-box;text-align:center;padding:13px;border-radius:14px;font-weight:600;font-size:15px;transition:transform .15s}.op:active,.cn:active{transform:scale(.97)}
.op{margin-top:auto;background:#0071e3;color:#fff}
.bd{position:absolute;inset:0;background:#0006;opacity:0;transition:opacity .45s;pointer-events:none}.open .bd{opacity:1;pointer-events:auto}
.sh{position:absolute;left:0;right:0;bottom:0;padding:10px 20px 24px;border-radius:28px 28px 0 0;background:#fff;color:#1d1d1f;transform:translateY(105%);transition:transform .55s cubic-bezier(.32,.72,0,1)}.open .sh{transform:none}
.hd{display:block;width:38px;height:5px;margin:0 auto 14px;border-radius:3px;background:#d1d1d6}.sh h4{margin:0 0 16px;font-size:16px}
.ap{display:flex;justify-content:space-between;margin-bottom:20px}.ap i{width:21%;aspect-ratio:1;border-radius:28%;background:var(--c);transform:translateY(16px);opacity:0;transition:transform .5s cubic-bezier(.2,1.2,.4,1),opacity .3s}
.open .ap i{transform:none;opacity:1}.open .ap i:nth-child(2){transition-delay:.05s}.open .ap i:nth-child(3){transition-delay:.1s}.open .ap i:nth-child(4){transition-delay:.15s}
.cn{display:block;width:100%;background:#f2f2f7;color:#1d1d1f}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const s=document.querySelector('.scr'),set=v=>s.classList.toggle('open',v);let on=false;const it=setInterval(()=>{on=!on;set(on)},2000);
addEventListener('pointerdown',()=>clearInterval(it),{once:true});document.querySelector('.op').addEventListener('click',()=>set(true));
document.querySelector('.bd').addEventListener('click',()=>set(false));document.querySelector('.cn').addEventListener('click',()=>set(false));
</script>
```
