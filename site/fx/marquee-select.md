# Marquee Select (Cursor & Trails)

> Dragging draws a translucent selection rectangle over a grid of file tiles, each one lighting up and counting as the box sweeps across it.

Source: https://promptium-jet.vercel.app/fx/marquee-select.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#marquee-select · Library: https://promptium-jet.vercel.app

Tags: cursor, selection, drag, js, ui

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.mq`: selection box border and fill
- `1700 (ms)`: duration of each demo drag
- `.ti.sel`: selected tile style

## Code

```html
<div class="gr"><div class="ti"><i style="--h:0"></i><span>brief.md</span></div><div class="ti"><i style="--h:37"></i><span>logo.svg</span></div><div class="ti"><i style="--h:74"></i><span>q3-plan.pdf</span></div><div class="ti"><i style="--h:111"></i><span>hero.png</span></div><div class="ti"><i style="--h:148"></i><span>tokens.json</span></div><div class="ti"><i style="--h:185"></i><span>api.ts</span></div><div class="ti"><i style="--h:222"></i><span>notes.txt</span></div><div class="ti"><i style="--h:259"></i><span>deck.key</span></div><div class="ti"><i style="--h:296"></i><span>audit.csv</span></div><div class="ti"><i style="--h:333"></i><span>flow.fig</span></div><div class="ti"><i style="--h:10"></i><span>build.log</span></div><div class="ti"><i style="--h:47"></i><span>theme.css</span></div><div class="ti"><i style="--h:84"></i><span>faq.md</span></div><div class="ti"><i style="--h:121"></i><span>icons.svg</span></div><div class="ti"><i style="--h:158"></i><span>copy.doc</span></div><div class="ti"><i style="--h:195"></i><span>seed.sql</span></div><div class="ti"><i style="--h:232"></i><span>intro.mp4</span></div><div class="ti"><i style="--h:269"></i><span>map.png</span></div></div><div class="mq"></div><div class="ct">0 selected</div>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{user-select:none}.gr{position:fixed;inset:0;margin:auto;width:min(92vw,640px);height:fit-content;display:grid;grid-template-columns:repeat(6,1fr);gap:12px}.ti{display:grid;justify-items:center;gap:8px;padding:12px 4px;border-radius:12px;transition:background .15s,box-shadow .15s}.ti i{width:38px;height:46px;border-radius:6px 14px 6px 6px;background:linear-gradient(160deg,hsl(var(--h),70%,62%),hsl(calc(var(--h) + 40),70%,42%));box-shadow:0 6px 14px #0006}.ti span{font-size:11px;color:#a0a0b5;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.ti.sel{background:#6366f126;box-shadow:inset 0 0 0 1px #818cf8}.ti.sel span{color:#fff}.mq{position:fixed;left:0;top:0;border:1px solid #818cf8;background:#6366f11f;border-radius:3px;pointer-events:none;display:none}.ct{position:fixed;left:50%;bottom:22px;transform:translateX(-50%);font:500 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;padding:7px 12px;border-radius:99px;background:#15151f;box-shadow:inset 0 0 0 1px #ffffff1a;color:#c7d2fe}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const mq=document.querySelector('.mq'),ct=document.querySelector('.ct'),T=[...document.querySelectorAll('.ti')];let auto=true,dn=false,ax=0,ay=0;
function sel(x0,y0,x1,y1){const l=Math.min(x0,x1),t=Math.min(y0,y1),r=Math.max(x0,x1),b=Math.max(y0,y1);Object.assign(mq.style,{display:'block',left:l+'px',top:t+'px',width:r-l+'px',height:b-t+'px'});let n=0;
 T.forEach(e=>{const q=e.getBoundingClientRect(),on=q.right>l&&q.left<r&&q.bottom>t&&q.top<b;e.classList.toggle('sel',on);n+=on});ct.textContent=n+' selected'}
addEventListener('pointerdown',e=>{auto=false;dn=true;ax=e.clientX;ay=e.clientY;sel(ax,ay,ax,ay)});addEventListener('pointermove',e=>{if(dn)sel(ax,ay,e.clientX,e.clientY)});addEventListener('pointerup',()=>{dn=false;mq.style.display='none'});
let A=null,Bp=null,t0=0;function demo(t){if(!auto)return;const g=document.querySelector('.gr').getBoundingClientRect(),k=(t-t0)/1700;
 if(!A||k>1.6){t0=t;A=[g.left-10+Math.random()*g.width*.4,g.top-10+Math.random()*g.height*.3];Bp=[A[0]+g.width*(.3+Math.random()*.45),A[1]+g.height*(.4+Math.random()*.5)]}
 const e=Math.min(1,k),s=e<.5?2*e*e:1-Math.pow(-2*e+2,2)/2;if(k<1.3)sel(A[0],A[1],A[0]+(Bp[0]-A[0])*s,A[1]+(Bp[1]-A[1])*s);else mq.style.display='none';requestAnimationFrame(demo)}
if(RM){const g=document.querySelector('.gr').getBoundingClientRect();sel(g.left,g.top,g.left+g.width*.5,g.top+g.height*.6)}else requestAnimationFrame(demo);
</script>
```
