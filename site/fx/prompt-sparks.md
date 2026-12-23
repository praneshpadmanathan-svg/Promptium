# Prompt Sparks (Particles)

> Streams of sparks spiral in from the edges and are absorbed by a glowing prompt box, which brightens as it types out each request.

Source: https://promptium-jet.vercel.app/fx/prompt-sparks.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#prompt-sparks · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, ai, input, glow

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `SW = .9`: how strongly sparks swirl as they fall in
- `R()<.7`: spark spawn rate
- `Q`: the prompts typed into the box

## Code

```html
<canvas id="c"></canvas><div class="pb"><i>&#10022;</i><b></b><span>&#8629;</span></div>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#05050a}canvas{display:block;width:100vw;height:100vh}.pb{--g:0;position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);width:min(78vw,460px);height:56px;box-sizing:border-box;display:flex;align-items:center;gap:12px;padding:0 16px;border-radius:14px;background:#0d0d16;font:500 15px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#e8e8f0;box-shadow:inset 0 0 0 1px rgb(165 160 255/calc(.2 + var(--g)*.6)),0 0 calc(20px + var(--g)*60px) rgb(124 108 255/calc(.2 + var(--g)*.6))}.pb i{font-style:normal;color:#a5a0ff}.pb b{flex:1;font-weight:500;white-space:nowrap;overflow:hidden}.pb b::after{content:'';display:inline-block;width:2px;height:1.1em;margin-left:2px;vertical-align:-.15em;background:#a5a0ff;animation:bl 1s steps(1) infinite}.pb span{font-size:13px;padding:4px 8px;border-radius:7px;background:#ffffff12;color:#9a9ab0}@keyframes bl{50%{opacity:0}}@media (prefers-reduced-motion:reduce){.pb b::after{animation:none}}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
let P=[],glow=0;const box=document.querySelector('.pb'),tx=document.querySelector('.pb b'),SW=.9;
const Q=['Summarize this week\u2019s incidents','Draft a migration plan','Find slow queries in checkout','Write release notes for v2.4'];let qi=0,ci=0,hold=0;
function spawn(){const a=R()*6.283,rad=Math.hypot(w,h)*.55;P.push({x:w/2+Math.cos(a)*rad,y:h/2+Math.sin(a)*rad,vx:0,vy:0,hue:R()<.6?255:190,l:0})}
function frame(){x.fillStyle='rgba(5,5,10,.28)';x.fillRect(0,0,w,h);const r=box.getBoundingClientRect(),cx=(r.left+r.width/2)*d,cy=(r.top+r.height/2)*d,bw=r.width*d/2,bh=r.height*d/2;
 for(let i=0;i<3;i++)if(R()<.7)spawn();x.globalCompositeOperation='lighter';
 for(let i=P.length-1;i>=0;i--){const p=P[i],dx=cx-p.x,dy=cy-p.y,dd=Math.hypot(dx,dy)||1,f=.5*d/Math.max(.35,dd/(300*d));
  p.vx+=dx/dd*f-dy/dd*f*SW;p.vy+=dy/dd*f+dx/dd*f*SW;p.vx*=.95;p.vy*=.95;const ox=p.x,oy=p.y;p.x+=p.vx;p.y+=p.vy;p.l++;
  if(Math.abs(p.x-cx)<bw&&Math.abs(p.y-cy)<bh||p.l>600){P.splice(i,1);glow=Math.min(1,glow+.02);continue}
  x.strokeStyle=`hsla(${p.hue},100%,72%,.8)`;x.lineWidth=1.3*d;x.beginPath();x.moveTo(ox,oy);x.lineTo(p.x,p.y);x.stroke()}
 x.globalCompositeOperation='source-over';glow*=.97;box.style.setProperty('--g',glow.toFixed(3));
 if(hold>0)hold--;else if(ci<Q[qi].length){if(Math.round(T*60)%3===0)tx.textContent=Q[qi].slice(0,++ci)}else{hold=110;ci=0;qi=(qi+1)%Q.length}}
function still(){for(let i=0;i<120;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
