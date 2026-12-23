# Voice Orb Particles (Particles)

> A ring of particles breathes with a simulated voice: syllable peaks push it outward in ripples and silences let it settle into a calm halo.

Source: https://promptium-jet.vercel.app/fx/voice-orb-particles.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#voice-orb-particles · Library: https://promptium-jet.vercel.app

Tags: canvas, particles, voice, ai, audio

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N = 900`: particles in the ring
- `env()`: the fake speech envelope; replace with a real AnalyserNode level
- `R0`: resting ring radius

## Code

```html
<canvas id="c"></canvas>
<style>html,body{margin:0;height:100%;overflow:hidden;background:#050509}canvas{display:block;width:100vw;height:100vh}</style>
<script>
const c=document.getElementById('c'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2),R=Math.random,RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let w=0,h=0,T=0,m={x:-1e4,y:-1e4,down:false},onsize=()=>{};
function size(){w=c.width=Math.round(innerWidth*d);h=c.height=Math.round(innerHeight*d);onsize();if(RM)still()}
addEventListener('resize',size);
addEventListener('pointermove',e=>{m.x=e.clientX*d;m.y=e.clientY*d});addEventListener('pointerleave',()=>{m.x=m.y=-1e4});
addEventListener('pointerdown',()=>m.down=true);addEventListener('pointerup',()=>m.down=false);
const N=900;let P=[],lv=0;
onsize=()=>{P=Array.from({length:N},(_,i)=>({a:i/N*6.283+R()*.01,o:R()*6.283,j:R(),r:0}))};
function env(t){const syl=Math.max(0,Math.sin(t*7.3))*Math.max(0,Math.sin(t*2.1+1))*(.6+.4*Math.sin(t*13.7)),talk=Math.sin(t*.45)>-.3?1:0;return syl*talk}
function frame(){x.fillStyle='rgba(5,5,9,.3)';x.fillRect(0,0,w,h);lv+=(env(T)-lv)*.18;const cx=w/2,cy=h/2,R0=Math.min(w,h)*.22;
 const g=x.createRadialGradient(cx,cy,R0*.2,cx,cy,R0*1.6);g.addColorStop(0,`rgba(110,90,255,${.12+lv*.25})`);g.addColorStop(1,'rgba(110,90,255,0)');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.globalCompositeOperation='lighter';
 for(const p of P){const wob=Math.sin(p.a*6+T*2+p.o)*.04+Math.sin(p.a*11-T*3.1)*.03*lv,push=lv*(.25+.35*Math.sin(p.a*3+T*4)**2)*(.6+p.j*.8);
  const tr=R0*(1+wob+push),rr=p.r+=(tr-p.r)*.2,px=cx+Math.cos(p.a+T*.05)*rr,py=cy+Math.sin(p.a+T*.05)*rr;
  x.fillStyle=`hsla(${200+p.a/6.283*90+lv*30},95%,${60+lv*25}%,${.5+p.j*.5})`;x.fillRect(px,py,(1+lv*1.5)*d,(1+lv*1.5)*d)}
 x.globalCompositeOperation='source-over';x.fillStyle=`rgba(230,230,255,${.7})`;x.font=`500 ${Math.round(13*d)}px -apple-system,system-ui,sans-serif`;x.textAlign='center';x.fillText(lv>.12?'Listening\u2026':'Say something',cx,cy+5*d)}
function still(){for(let i=0;i<60;i++){T=6+i/60;frame()}}
size();if(!RM)(function L(ms){T=ms/1000;frame();requestAnimationFrame(L)})(0);
</script>
```
