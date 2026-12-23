# Gatefold Invitation (3D)

> A gatefold invitation opens its two navy flaps on paper hinges to reveal the engraved card inside, holds, then folds shut over its gilt wax seal.

Source: https://promptium-jet.vercel.app/fx/gatefold-invitation.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#gatefold-invitation · Library: https://promptium-jet.vercel.app

Tags: css, 3d, fold, paper

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `178deg`: closed angle of each flap
- `7s`: open-hold-close cycle
- `seal gradient`: the wax seal split across the flaps

## Code

```html
<div class="sc"><div class="cd"><div class="ctr"><small>You are invited to</small><h2>An Evening<br>of Light</h2><p>Saturday, the ninth<br>at eight o’clock</p></div><div class="fl l"><i class="fa"></i><i class="fb"></i></div><div class="fl r"><i class="fa"></i><i class="fb"></i></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 40%,#2a2420,#0b0908 70%);color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sc{perspective:1400px;transform:scale(var(--k,1))}.cd{position:relative;width:200px;height:280px;transform-style:preserve-3d;transform:rotateX(16deg) rotateZ(-3deg)}
.ctr{position:absolute;inset:0;background:#f6f0e4;box-shadow:0 30px 60px #0008;display:grid;place-content:center;text-align:center;color:#2a2016;box-sizing:border-box;padding:18px;outline:1px solid #c9a96e;outline-offset:-10px}
.ctr small{font:500 8px system-ui;letter-spacing:.3em;text-transform:uppercase;color:#8a6a32}.ctr h2{margin:12px 0;font:italic 400 26px/1.1 Georgia,serif}.ctr p{margin:0;font:400 10px/1.6 Georgia,serif;color:#5c5446}
.fl{position:absolute;top:0;width:100px;height:280px;transform-style:preserve-3d}.fl.l{left:-100px;transform-origin:100% 50%;animation:fL 7s cubic-bezier(.65,0,.35,1) infinite}.fl.r{right:-100px;transform-origin:0 50%;animation:fR 7s cubic-bezier(.65,0,.35,1) infinite}
.fa,.fb{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;overflow:hidden}.fa{background:repeating-linear-gradient(135deg,#efe7d6 0 6px,#ebe2cf 6px 12px);box-shadow:inset 0 0 0 1px #c9a96e55}.fb{transform:rotateY(180deg);background:#0c1424;box-shadow:inset 0 0 0 6px #0c1424,inset 0 0 0 7px #c9a96e}
.fb::after{content:'';position:absolute;top:50%;width:44px;height:44px;margin-top:-22px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#f1dca6,#b48a45 60%,#7d5f2c)}.l .fb::after{right:-22px}.r .fb::after{left:-22px}
@keyframes fL{0%,14%{transform:rotateY(178deg)}38%,72%{transform:rotateY(0)}94%,100%{transform:rotateY(178deg)}}@keyframes fR{0%,14%{transform:rotateY(-178deg)}38%,72%{transform:rotateY(0)}94%,100%{transform:rotateY(-178deg)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const fit=()=>document.body.style.setProperty('--k',Math.min(1,innerWidth/460,innerHeight/380));addEventListener('resize',fit);fit();
</script>
```
