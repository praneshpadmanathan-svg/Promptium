# Device Turntable (3D)

> A phone built from CSS 3D faces turns slowly on a glowing turntable, showing its app screen, rounded sides and a camera bump on the back.

Source: https://promptium-jet.vercel.app/fx/device-turntable.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#device-turntable · Library: https://promptium-jet.vercel.app

Tags: 3d, css-only, device, mockup, product

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--w / --dp`: phone width and thickness
- `sp keyframes`: turntable rotation and pauses
- `.scr`: the app screen content

## Code

```html
<div class="sc"><div class="ph"><div class="f fr"><div class="scr"><header><b>Today</b><i></i></header><div class="cd"><small>Balance</small><b>$12,480</b><svg viewBox="0 0 100 30" preserveAspectRatio="none"><path d="M0 24 C15 20 25 8 40 12 S65 26 80 14 S95 4 100 6"/></svg></div><div class="rw"></div><div class="rw"></div><div class="rw"></div></div></div><div class="f bk"><i class="cam"></i></div><div class="f sd l"></div><div class="f sd r"></div><div class="f tp t"></div><div class="f tp b"></div></div><i class="tt"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#06060b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased}.sc{position:fixed;inset:0;display:grid;place-items:center;perspective:1300px}.ph{--w:min(34vmin,200px);--h:calc(var(--w)*2.05);--dp:16px;position:relative;width:var(--w);height:var(--h);transform-style:preserve-3d;animation:sp 12s cubic-bezier(.45,0,.55,1) infinite}.f{position:absolute;left:50%;top:50%;backface-visibility:hidden}.fr,.bk{width:var(--w);height:var(--h);margin:calc(var(--h)/-2) 0 0 calc(var(--w)/-2);border-radius:calc(var(--w)*.16)}.fr{transform:translateZ(calc(var(--dp)/2));background:#111;padding:6%;box-sizing:border-box;box-shadow:inset 0 0 0 2px #2b2b38}.bk{transform:rotateY(180deg) translateZ(calc(var(--dp)/2));background:linear-gradient(150deg,#2a2a40,#15151f);box-shadow:inset 0 0 0 2px #3a3a52}.cam{position:absolute;left:10%;top:6%;width:34%;aspect-ratio:1;border-radius:28%;background:#0c0c14;box-shadow:inset 0 0 0 2px #444460,0 4px 10px #0008}.cam::before,.cam::after{content:'';position:absolute;width:38%;aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 35% 35%,#4b5bff,#05050a 60%);box-shadow:0 0 0 2px #2a2a3a}.cam::before{left:8%;top:8%}.cam::after{right:8%;bottom:8%}.sd{width:var(--dp);height:calc(var(--h) - var(--w)*.2);margin:calc((var(--h) - var(--w)*.2)/-2) 0 0 calc(var(--dp)/-2);background:linear-gradient(#3a3a52,#22222f)}.l{transform:rotateY(-90deg) translateZ(calc(var(--w)/2 - 1px))}.r{transform:rotateY(90deg) translateZ(calc(var(--w)/2 - 1px))}.tp{width:calc(var(--w)*.8);height:var(--dp);margin:calc(var(--dp)/-2) 0 0 calc(var(--w)*-.4);background:#2e2e44}.t{transform:rotateX(90deg) translateZ(calc(var(--h)/2 - 1px))}.b{transform:rotateX(-90deg) translateZ(calc(var(--h)/2 - 1px))}.scr{height:100%;border-radius:calc(var(--w)*.11);background:linear-gradient(#14142a,#0b0b14);padding:12% 8%;box-sizing:border-box;display:grid;align-content:start;gap:8%;overflow:hidden}.scr header{display:flex;justify-content:space-between;align-items:center}.scr header b{font-size:calc(var(--w)*.09)}.scr header i{width:16%;aspect-ratio:1;border-radius:50%;background:linear-gradient(135deg,#f472b6,#818cf8)}.cd{padding:8%;border-radius:12%;background:linear-gradient(135deg,#4f46e5,#0891b2);display:grid;gap:4px}.cd small{font-size:calc(var(--w)*.05);opacity:.8}.cd b{font-size:calc(var(--w)*.1);letter-spacing:-.03em}.cd svg{height:calc(var(--w)*.16);width:100%}.cd path{fill:none;stroke:#fff;stroke-width:2;vector-effect:non-scaling-stroke}.rw{height:calc(var(--w)*.13);border-radius:10px;background:#ffffff10}.tt{position:absolute;left:50%;top:calc(50% + min(34vmin,200px)*1.12);width:min(60vmin,360px);height:46px;margin-left:max(-30vmin,-180px);border-radius:50%;background:radial-gradient(closest-side,#818cf888,#6366f122 60%,transparent);filter:blur(4px)}@keyframes sp{0%{transform:rotateX(8deg) rotateY(-25deg)}45%{transform:rotateX(8deg) rotateY(205deg)}55%{transform:rotateX(8deg) rotateY(205deg)}100%{transform:rotateX(8deg) rotateY(335deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
