# Document Scan (Loaders)

> A glowing scan beam sweeps down a document skeleton, lines turning indigo as it passes, while a percentage counts up and the beam resets.

Source: https://promptium-jet.vercel.app/fx/document-scan.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#document-scan · Library: https://promptium-jet.vercel.app

Tags: loader, scan, document, ai, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `sc 2.8s`: time per scan
- `.pg i widths`: skeleton line lengths (0 = paragraph gap)
- `.bm`: beam colour and glow

## Code

```html
<div class="dc"><div class="pg"><i style="width:72%"></i><i style="width:94%"></i><i style="width:88%"></i><i style="width:60%"></i><i style="width:0%"></i><i style="width:90%"></i><i style="width:84%"></i><i style="width:96%"></i><i style="width:52%"></i><i style="width:0%"></i><i style="width:80%"></i><i style="width:70%"></i></div><div class="pg hi"><i style="width:72%"></i><i style="width:94%"></i><i style="width:88%"></i><i style="width:60%"></i><i style="width:0%"></i><i style="width:90%"></i><i style="width:84%"></i><i style="width:96%"></i><i style="width:52%"></i><i style="width:0%"></i><i style="width:80%"></i><i style="width:70%"></i></div><b class="bm"></b></div><p>Scanning document <span>0%</span></p>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
@property --p{syntax:'<number>';inherits:true;initial-value:0}.dc{position:relative;width:min(70vw,240px);aspect-ratio:3/4;padding:26px 22px;box-sizing:border-box;border-radius:12px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff14,0 30px 60px #0008;animation:sc 2.8s cubic-bezier(.45,0,.55,1) infinite}.pg{position:absolute;inset:26px 22px;display:grid;align-content:start;gap:10px}.pg i{display:block;height:7px;border-radius:4px;background:#ffffff14}.pg i[style*='width:0']{height:4px;background:none}.pg.hi i{background:linear-gradient(90deg,#818cf8,#67e8f9)}.pg.hi{clip-path:inset(0 0 calc((1 - var(--p))*100%) 0)}.bm{position:absolute;left:10px;right:10px;top:calc(26px + var(--p)*(100% - 52px));height:2px;border-radius:2px;background:#c7d2fe;box-shadow:0 0 14px 3px #818cf8,0 -18px 30px #818cf833}p{margin:18px 0 0;text-align:center;font:500 13px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#9a9ab0}p span{display:inline-block;min-width:4ch;color:#e0e7ff;font-variant-numeric:tabular-nums}@keyframes sc{0%{--p:0}85%,100%{--p:1}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const dc=document.querySelector('.dc'),sp=document.querySelector('p span');if(!RM)(function l(){sp.textContent=Math.round(parseFloat(getComputedStyle(dc).getPropertyValue('--p'))*100||0)+'%';requestAnimationFrame(l)})();else sp.textContent='100%';
</script>
```
