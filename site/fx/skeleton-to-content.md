# Skeleton to Content (Loaders)

> A dashboard card shimmers as a skeleton, then each block resolves into real content, a chart, avatars and figures, before reloading.

Source: https://promptium-jet.vercel.app/fx/skeleton-to-content.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#skeleton-to-content · Library: https://promptium-jet.vercel.app

Tags: loader, skeleton, shimmer, dashboard, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.b`: skeleton block colour and radius
- `sh 1.3s`: shimmer speed
- `.sk.on`: the loaded state

## Code

```html
<div class="sk"><header><i class="b av"></i><div><i class="b t1"></i><i class="b t2"></i></div></header><div class="b ch"><svg viewBox="0 0 200 60" preserveAspectRatio="none"><path d="M0 50 C30 44 40 20 70 26 S110 50 140 30 S180 8 200 14"/></svg></div><div class="st"><div><i class="b n"></i><s>12.4k</s></div><div><i class="b n"></i><s>+18%</s></div><div><i class="b n"></i><s>3m 12s</s></div></div><p class="cap">Visitors &middot; Growth &middot; Avg. session</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sk{width:min(88vw,380px);padding:20px;border-radius:18px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff12;display:grid;gap:16px}.sk header{display:flex;gap:12px;align-items:center}.sk header div{flex:1;display:grid;gap:8px}.b{position:relative;display:block;border-radius:8px;background:#1a1a27;overflow:hidden}.b::after{content:'';position:absolute;inset:0;transform:translateX(-100%);background:linear-gradient(90deg,transparent,#ffffff12,transparent);animation:sh 1.3s infinite}.av{width:42px;height:42px;border-radius:50%}.t1{height:12px;width:60%}.t2{height:10px;width:35%}.ch{height:110px}.ch svg{position:absolute;inset:14px;width:calc(100% - 28px);height:calc(100% - 28px);opacity:0}.ch path{fill:none;stroke:#818cf8;stroke-width:2.2;vector-effect:non-scaling-stroke;stroke-dasharray:400;stroke-dashoffset:400}.st{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.st div{display:grid}.st div>*{grid-area:1/1}.n{height:28px}.st s{text-decoration:none;font-size:22px;font-weight:700;letter-spacing:-.03em;opacity:0;transform:translateY(6px);transition:.5s}.cap{margin:0;font-size:12px;color:#6b6b80;opacity:0;transition:.5s}.sk.on .b{background:transparent;transition:background .5s calc(var(--k,0)*.12s)}.sk.on .b::after{opacity:0}.sk.on .av{background:linear-gradient(135deg,#818cf8,#22d3ee)}.sk.on .t1{background:#ededf2;width:48%;transition:.5s}.sk.on .t2{background:#4b4b60;transition:.5s .1s}.sk.on .ch{background:#13131e}.sk.on .ch svg{opacity:1}.sk.on .ch path{stroke-dashoffset:0;transition:stroke-dashoffset 1.2s .3s cubic-bezier(.6,0,.2,1)}.sk.on .st s{opacity:1;transform:none}.sk.on .st div:nth-child(2) s{transition-delay:.1s;color:#4ade80}.sk.on .st div:nth-child(3) s{transition-delay:.2s}.sk.on .cap{opacity:1;transition-delay:.4s}@keyframes sh{to{transform:translateX(100%)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const s=document.querySelector('.sk');if(RM)s.classList.add('on');else setInterval(()=>s.classList.toggle('on'),2800);
</script>
```
