# Integration Connect Card (Buttons & Hover)

> Hovering an integration card draws a dashed connection with a travelling pulse between two app tiles, and the status flips from Connect to Connected.

Source: https://promptium-jet.vercel.app/fx/integration-connect-card.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#integration-connect-card · Library: https://promptium-jet.vercel.app

Tags: card, hover, integration, svg, css

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.a1 / .a2`: the two app tiles
- `mv keyframes`: pulse travel across the 120-unit line
- `button em`: the two status labels

## Code

```html
<div class="ic"><div class="row"><i class="ap a1"><svg viewBox="0 0 24 24"><path d="M4 7l8-4 8 4-8 4zM4 12l8 4 8-4M4 17l8 4 8-4"/></svg></i><svg class="ln" viewBox="0 0 120 20" preserveAspectRatio="none"><path d="M2 10H118" pathLength="1"/><circle r="3" cy="10"/></svg><i class="ap a2"><svg viewBox="0 0 24 24"><path d="M5 5h14v10H8l-3 3z"/></svg></i></div><b>Sync to team chat</b><span>Post deploy notes and alerts to a channel.</span><button><em>Connect</em><em>Connected</em></button></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.ic{width:min(86vw,320px);padding:22px;border-radius:18px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff14;display:grid;gap:8px;transition:transform .4s cubic-bezier(.2,.8,.2,1),box-shadow .4s}.ic:hover,.ic.demo{transform:translateY(-3px);box-shadow:inset 0 0 0 1px #818cf866,0 20px 50px #0008}.row{display:flex;align-items:center;margin-bottom:10px}.ap{flex:none;width:48px;height:48px;display:grid;place-items:center;border-radius:13px;box-shadow:inset 0 0 0 1px #ffffff1f}.a1{background:linear-gradient(135deg,#4f46e5,#1e1b4b)}.a2{background:linear-gradient(135deg,#0891b2,#083344)}.ap svg{width:24px;height:24px;fill:none;stroke:#fff;stroke-width:1.7;stroke-linejoin:round}.ln{flex:1;height:20px;overflow:visible}.ln path{fill:none;stroke:#ffffff22;stroke-width:1.5;stroke-dasharray:.04 .03;vector-effect:non-scaling-stroke}.ln circle{fill:#67e8f9;opacity:0;filter:drop-shadow(0 0 4px #67e8f9)}.ic:hover .ln path,.ic.demo .ln path{stroke:#818cf8;animation:da 1s linear infinite}.ic:hover .ln circle,.ic.demo .ln circle{opacity:1;animation:mv 1.4s cubic-bezier(.6,0,.4,1) infinite}.ic b{font-size:15px}.ic span{font-size:13px;color:#8a8aa0;line-height:1.5}.ic button{justify-self:start;margin-top:8px;display:grid;border:0;padding:9px 14px;border-radius:9px;background:#ededf2;color:#000;font:600 13px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;cursor:pointer;transition:background .3s}.ic button em{grid-area:1/1;font-style:normal;transition:opacity .3s,transform .3s}.ic button em+em{opacity:0;transform:translateY(6px)}.ic:hover button,.ic.demo button{background:#16a34a;color:#fff}.ic:hover button em:first-child,.ic.demo button em:first-child{opacity:0;transform:translateY(-6px)}.ic:hover button em+em,.ic.demo button em+em{opacity:1;transform:none}@keyframes da{to{stroke-dashoffset:-.07}}@keyframes mv{from{transform:translateX(2px)}to{transform:translateX(116px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
(()=>{const els=document.querySelectorAll('.ic');let on=false;const id=setInterval(()=>{on=!on;els.forEach(e=>e.classList.toggle('demo',on))},1800);addEventListener('pointermove',()=>{clearInterval(id);els.forEach(e=>e.classList.remove('demo'))},{once:true})})();
</script>
```
