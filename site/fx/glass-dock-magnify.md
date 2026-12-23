# Glass Dock Magnify (Buttons & Hover)

> A frosted glass dock of app icons that swell smoothly by distance to the pointer, lifting with a label tooltip and a dot under the active app.

Source: https://promptium-jet.vercel.app/fx/glass-dock-magnify.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#glass-dock-magnify · Library: https://promptium-jet.vercel.app

Tags: dock, hover, glass, magnify, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `70 (px)`: magnification falloff distance
- `.85`: extra scale at the pointer
- `DOCK`: app names and colours

## Code

```html
<div class="bg"></div><nav class="dk"><a href="#" style="--c:#818cf8"><svg viewBox="0 0 24 24"><path d="M4 11l8-7 8 7v8a1 1 0 01-1 1h-4v-6H9v6H5a1 1 0 01-1-1z"/></svg><span>Home</span></a><a href="#" style="--c:#22d3ee"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6"/><path d="M16 16l4 4"/></svg><span>Search</span></a><a href="#" style="--c:#f472b6"><svg viewBox="0 0 24 24"><path d="M4 13l3-8h10l3 8v6H4zM4 13h5l1 2h4l1-2h5"/></svg><span>Inbox</span></a><a href="#" style="--c:#fb923c"><svg viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/></svg><span>Calendar</span></a><a href="#" style="--c:#4ade80"><svg viewBox="0 0 24 24"><path d="M4 6a2 2 0 012-2h4l2 2h6a2 2 0 012 2v10a2 2 0 01-2 2H6a2 2 0 01-2-2z"/></svg><span>Files</span></a><a href="#" style="--c:#a78bfa"><svg viewBox="0 0 24 24"><path d="M5 20V10M10 20V4M15 20v-7M20 20v-11"/></svg><span>Analytics</span></a><a href="#" style="--c:#94a3b8"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/></svg><span>Settings</span></a></nav>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.bg{position:fixed;inset:0;background:radial-gradient(circle at 25% 30%,#4f46e5aa,transparent 45%),radial-gradient(circle at 75% 60%,#db2777aa,transparent 45%),radial-gradient(circle at 50% 100%,#0891b2aa,transparent 50%),#0a0a14}.dk{position:fixed;left:50%;bottom:12vh;transform:translateX(-50%);display:flex;align-items:flex-end;gap:10px;padding:10px 12px;border-radius:22px;background:#ffffff1a;backdrop-filter:blur(20px) saturate(160%);-webkit-backdrop-filter:blur(20px) saturate(160%);box-shadow:inset 0 0 0 1px #ffffff33,0 20px 50px #0006}.dk a{--s:1;position:relative;width:calc(48px*var(--s));height:calc(48px*var(--s));display:grid;place-items:center;border-radius:calc(13px*var(--s));background:linear-gradient(160deg,color-mix(in srgb,var(--c) 85%,#fff),color-mix(in srgb,var(--c) 70%,#000));box-shadow:0 6px 14px #0005,inset 0 1px 0 #ffffff66;transition:width .12s,height .12s}.dk svg{width:52%;height:52%;fill:none;stroke:#fff;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}.dk span{position:absolute;bottom:calc(100% + 10px);left:50%;transform:translateX(-50%) translateY(4px);font:500 12px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;padding:5px 9px;border-radius:7px;background:#000c;color:#fff;white-space:nowrap;opacity:0;transition:.15s;pointer-events:none}.dk a.hi span{opacity:1;transform:translateX(-50%)}.dk a::after{content:'';position:absolute;bottom:-7px;width:4px;height:4px;border-radius:50%;background:#fff;opacity:0}.dk a:first-child::after,.dk a.hi::after{opacity:.8}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const A=[...document.querySelectorAll('.dk a')];let auto=true,mx=-1e4;
function upd(px){let best=null,bd=1e9;A.forEach(a=>{const r=a.getBoundingClientRect(),c=r.left+r.width/2,dd=Math.abs(px-c),s=1+.85*Math.exp(-dd*dd/(2*70*70));a.style.setProperty('--s',s.toFixed(3));if(dd<bd){bd=dd;best=a}});A.forEach(a=>a.classList.toggle('hi',a===best&&bd<50))}
const dk=document.querySelector('.dk');dk.addEventListener('pointermove',e=>{auto=false;upd(e.clientX)});dk.addEventListener('pointerleave',()=>{A.forEach(a=>{a.style.setProperty('--s',1);a.classList.remove('hi')})});
if(!RM)(function l(t){if(!auto)return;const r=dk.getBoundingClientRect();upd(r.left+r.width*(.5+.48*Math.sin(t/1300)));requestAnimationFrame(l)})(0);
</script>
```
