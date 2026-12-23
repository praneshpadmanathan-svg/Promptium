# Stretch Mona Sans (Fonts)

> Mona Sans flexes on two live sliders, width from 75 to 125 percent and weight from 200 to 900, for wide or compact product headlines.

Source: https://promptium-jet.vercel.app/fx/font-mona-stretch.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#font-mona-stretch · Library: https://promptium-jet.vercel.app

Tags: typography, google-fonts, specimen, product, variable

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `<link> tag`: Google Fonts import (both families are SIL Open Font License)
- `--df / --bf`: display and text font stacks
- `--bg / --fg / --acc`: palette
- `sliders`: drag to set the axis; the demo animates them until you do
- `contenteditable h1`: type your own sample text

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Mona+Sans:wdth,wght@75..125,200..900&family=Reddit+Mono:wght@400;500&display=swap" rel="stylesheet">
<main class="sp"><header><b>Mona Sans</b><em>Type tester</em><span>Text &middot; Reddit Mono</span></header><div class="mid"><div class="cts"><div class="ct" data-a="wdth" data-lo="75" data-hi="125"><label>Width</label><div class="tr"><i></i></div><output>75</output></div><div class="ct" data-a="wght" data-lo="200" data-hi="900"><label>Weight</label><div class="tr"><i></i></div><output>200</output></div></div><h1 contenteditable="true" spellcheck="false">Stretch to fit.</h1><div class="gl">Aa Bb Gg Rr Qq &amp; 0123456789 &rarr; &check; @ #</div></div><footer><p>A variable grotesk with width and weight axes, set beside a calm monospace for labels and data.</p><span>OFL &middot; Google Fonts</span></footer></main>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:#f5f5f2;--fg:#16161a;--acc:#e5484d;--mute:#6f6f78;--df:'Mona Sans',sans-serif;--bf:'Reddit Mono',monospace}
.sp{position:fixed;inset:0;box-sizing:border-box;padding:6vmin 7vmin;display:grid;grid-template-rows:auto 1fr auto;gap:3vmin;background:var(--bg);color:var(--fg);font-family:var(--bf)}
.sp header{display:flex;justify-content:space-between;align-items:center;gap:3vmin;font:500 1.6vmin/1 var(--bf);letter-spacing:.06em;color:var(--mute);text-transform:uppercase}
.sp header b{font:600 2.4vmin/1 var(--df);letter-spacing:-.02em;color:var(--fg);text-transform:none}.sp header em{font-style:normal;padding:.6vmin 1.2vmin;border-radius:99px;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--acc) 50%,transparent);color:var(--acc)}
.sp footer{display:flex;justify-content:space-between;align-items:flex-end;gap:4vmin;border-top:1px solid color-mix(in srgb,var(--fg) 12%,transparent);padding-top:2vmin}
.sp footer p{margin:0;max-width:46ch;font:400 2vmin/1.6 var(--bf);color:var(--mute)}.sp footer span{font:500 1.6vmin var(--bf);color:var(--acc);white-space:nowrap}
.mid{align-self:center;animation:in 1.1s cubic-bezier(.2,.8,.2,1) backwards .1s}@keyframes in{from{opacity:0;transform:translateY(14px)}}
.cts{display:flex;gap:4vmin;flex-wrap:wrap;margin-bottom:4vmin}.ct{display:flex;align-items:center;gap:1.6vmin;font:500 1.6vmin var(--bf);color:var(--mute);text-transform:uppercase;letter-spacing:.06em}
.tr{position:relative;width:min(28vw,220px);height:2px;background:color-mix(in srgb,var(--fg) 18%,transparent);border-radius:2px;cursor:pointer;touch-action:none}.tr::before{content:'';position:absolute;left:0;top:0;bottom:0;width:var(--p,0%);background:var(--acc);border-radius:2px}
.tr i{position:absolute;top:50%;left:var(--p,0%);width:14px;height:14px;margin:-7px;border-radius:50%;background:var(--fg);box-shadow:0 0 0 4px color-mix(in srgb,var(--acc) 35%,transparent)}
.ct output{min-width:4ch;color:var(--fg);font-variant-numeric:tabular-nums}
h1{margin:0;font:400 11vmin/1 var(--df);letter-spacing:-.035em;outline:none;caret-color:var(--acc)}.gl{margin-top:3.6vmin;font:400 3.2vmin/1.3 var(--df);letter-spacing:.06em;color:var(--mute)}

@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const C=[...document.querySelectorAll('.ct')],h=document.querySelector('h1'),gl=document.querySelector('.gl'),V={};let auto=true;
function apply(){const s=Object.entries(V).map(([a,v])=>`"${a}" ${v}`).join(',');h.style.fontVariationSettings=gl.style.fontVariationSettings=s;if(V.wght)h.style.fontWeight=gl.style.fontWeight=V.wght;if(V.wdth)h.style.fontStretch=V.wdth+'%'}
function set(c,u){const lo=+c.dataset.lo,hi=+c.dataset.hi,v=Math.round(lo+(hi-lo)*u);V[c.dataset.a]=v;c.querySelector('.tr').style.setProperty('--p',u*100+'%');c.querySelector('output').textContent=v;apply()}
C.forEach(c=>{const tr=c.querySelector('.tr');const mv=e=>{const r=tr.getBoundingClientRect();set(c,Math.max(0,Math.min(1,(e.clientX-r.left)/r.width)))};tr.addEventListener('pointerdown',e=>{auto=false;tr.setPointerCapture(e.pointerId);mv(e);tr.onpointermove=mv});tr.addEventListener('pointerup',()=>tr.onpointermove=null)});
h.addEventListener('focus',()=>auto=false);C.forEach((c,i)=>set(c,i?.5:.35));
if(!RM)(function l(t){if(!auto)return;C.forEach((c,i)=>set(c,.5+.5*Math.sin(t/(1600+i*900)+i*1.7)));requestAnimationFrame(l)})(0);
</script>
```
