# Cloud Sync (Loaders)

> Two arrows chase each other inside a cloud outline as small file dots float up into it, then the status settles to Up to date with a check.

Source: https://promptium-jet.vercel.app/fx/cloud-sync.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#cloud-sync · Library: https://promptium-jet.vercel.app

Tags: loader, sync, cloud, status, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `r 1.2s`: arrow spin speed
- `2600 (ms)`: time between syncing and synced
- `#818cf8 / #4ade80`: syncing and done colours

## Code

```html
<div class="cs"><svg class="cl" viewBox="0 0 120 80"><path d="M32 70h58a20 20 0 000-40 28 28 0 00-54-6A22 22 0 0032 70z" pathLength="1"/></svg><svg class="ar" viewBox="0 0 40 40"><path d="M30 14a12 12 0 00-21-3M10 26a12 12 0 0021 3"/><path d="M8 5v7h7M32 35v-7h-7"/></svg><svg class="ck" viewBox="0 0 40 40"><path d="M12 21l5 5 11-12"/></svg><i></i><i></i><i></i></div><p><span class="a">Syncing 3 files&hellip;</span><span class="b">Up to date</span></p>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.cs{position:relative;width:150px;height:100px}.cl{position:absolute;inset:0;width:100%;height:100%;fill:#0e0e17;stroke:#818cf8;stroke-width:2;filter:drop-shadow(0 0 12px #818cf855)}.ar,.ck{position:absolute;left:50%;top:56%;width:38px;height:38px;margin:-19px;fill:none;stroke:#c7d2fe;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}.ar{animation:r 1.2s linear infinite}.ck{stroke:#4ade80;stroke-dasharray:30;stroke-dashoffset:30;opacity:0}.cs i{position:absolute;left:var(--x);bottom:-26px;width:6px;height:6px;border-radius:2px;background:#67e8f9;box-shadow:0 0 8px #67e8f9;opacity:0;animation:up 1.4s ease-in infinite}.cs i:nth-of-type(1){--x:42%}.cs i:nth-of-type(2){--x:56%;animation-delay:.45s}.cs i:nth-of-type(3){--x:49%;animation-delay:.9s}p{margin:22px 0 0;display:grid;justify-items:center;font:500 13px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#9a9ab0}p span{grid-area:1/1;transition:opacity .4s}.b{opacity:0;color:#86efac}.cs.ok .ar{opacity:0;transition:opacity .3s}.cs.ok i{animation:none;opacity:0}.cs.ok .ck{opacity:1;stroke-dashoffset:0;transition:stroke-dashoffset .5s .2s,opacity .2s}.cs.ok .cl{stroke:#4ade80;transition:stroke .4s}.ok+p .a{opacity:0}.ok+p .b{opacity:1}@keyframes r{to{transform:rotate(1turn)}}@keyframes up{0%{opacity:0;transform:translateY(0)}20%{opacity:1}80%{opacity:1}100%{opacity:0;transform:translateY(-70px) scale(.6)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cs=document.querySelector('.cs');if(RM)cs.classList.add('ok');else{let ok=false;setInterval(()=>{ok=!ok;cs.classList.toggle('ok',ok)},2600)}
</script>
```
