# Chart Tooltip Cursor (Cursor & Trails)

> Moving across a bar chart highlights the bar under the pointer with a guide line, while a tooltip card glides after it with the value and change.

Source: https://promptium-jet.vercel.app/fx/chart-tooltip-cursor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#chart-tooltip-cursor · Library: https://promptium-jet.vercel.app

Tags: cursor, chart, tooltip, data, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--v`: bar heights in percent
- `*41`: maps bar height to the shown value
- `.2`: tooltip follow smoothing

## Code

```html
<div class="ch"><header><b>Weekly sign-ups</b><span>Last 24 weeks</span></header><div class="pl"><i style="--v:50"></i><i style="--v:68"></i><i style="--v:71"></i><i style="--v:71"></i><i style="--v:76"></i><i style="--v:68"></i><i style="--v:57"></i><i style="--v:45"></i><i style="--v:35"></i><i style="--v:30"></i><i style="--v:31"></i><i style="--v:36"></i><i style="--v:49"></i><i style="--v:63"></i><i style="--v:77"></i><i style="--v:87"></i><i style="--v:71"></i><i style="--v:67"></i><i style="--v:68"></i><i style="--v:53"></i><i style="--v:39"></i><i style="--v:33"></i><i style="--v:30"></i><i style="--v:33"></i></div><i class="gl"></i></div><div class="tt"><small></small><b></b><em></em></div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased}.ch{position:fixed;inset:0;margin:auto;width:min(90vw,640px);height:min(70vh,360px);padding:22px;box-sizing:border-box;border-radius:18px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff12;display:grid;grid-template-rows:auto 1fr;gap:18px}.ch header{display:flex;justify-content:space-between;align-items:baseline;font-size:14px}.ch header span{color:#77778c;font-size:12px}.pl{position:relative;display:flex;align-items:flex-end;gap:5px;border-bottom:1px solid #ffffff14;background:repeating-linear-gradient(#0000 0 calc(25% - 1px),#ffffff0a calc(25% - 1px) 25%)}.pl i{flex:1;height:calc(var(--v)*1%);border-radius:4px 4px 1px 1px;background:linear-gradient(#6366f1aa,#6366f133);transition:background .2s,transform .2s;transform-origin:bottom}.pl i.on{background:linear-gradient(#a5b4fc,#6366f1);transform:scaleY(1.02)}.gl{position:fixed;top:0;width:1px;background:#a5b4fc66;pointer-events:none;opacity:0;transition:opacity .2s}.tt{position:fixed;left:0;top:0;min-width:130px;padding:10px 12px;border-radius:10px;background:#1a1a28f2;box-shadow:0 12px 30px #0008,inset 0 0 0 1px #ffffff1a;pointer-events:none;display:grid;gap:2px;opacity:0;transition:opacity .2s}.tt small{font-size:11px;color:#8a8aa0}.tt b{font-size:18px;letter-spacing:-.02em}.tt em{font-style:normal;font-size:11px;font-weight:600}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let mx=innerWidth/2,my=innerHeight/2,auto=true;addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto||RM)return;const s=1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0009*s)*W*.3+Math.sin(t*.0023*s)*W*.05;my=H/2+Math.sin(t*.0014*s+1)*H*.26}
const B=[...document.querySelectorAll('.pl i')],tt=document.querySelector('.tt'),gl=document.querySelector('.gl'),[sm,bb,em]=tt.children;let tx=0,ty=0,cur=-1;
(function l(t){pt(t);const pr=document.querySelector('.pl').getBoundingClientRect();let k=-1;if(mx>=pr.left&&mx<=pr.right&&my>=pr.top-30&&my<=pr.bottom+20)k=Math.min(B.length-1,Math.floor((mx-pr.left)/pr.width*B.length));
 if(k!==cur){if(cur>=0)B[cur].classList.remove('on');cur=k;if(k>=0){B[k].classList.add('on');const v=+B[k].style.getPropertyValue('--v'),p=k?+B[k-1].style.getPropertyValue('--v'):v,dl=((v-p)/p*100);
  sm.textContent='Week '+(k+1);bb.textContent=(v*41).toLocaleString()+' sign-ups';em.textContent=(dl>=0?'\u25b2 ':'\u25bc ')+Math.abs(dl).toFixed(1)+'%';em.style.color=dl>=0?'#86efac':'#fca5a5'}}
 tt.style.opacity=gl.style.opacity=k>=0?1:0;if(k>=0){const r=B[k].getBoundingClientRect();gl.style.left=r.left+r.width/2+'px';gl.style.top=pr.top+'px';gl.style.height=pr.height+'px'}
 const fx=Math.min(innerWidth-150,mx+18),fy=Math.max(10,my-70);tx+=(fx-tx)*.2;ty+=(fy-ty)*.2;tt.style.transform=`translate(${tx}px,${ty}px)`;requestAnimationFrame(l)})(0);
</script>
```
