# Stardust CTA (Buttons & Hover)

> A deep violet button filled with twinkling star particles drifting slowly inside it, which rush and brighten when hovered as a glow swells beneath.

Source: https://promptium-jet.vercel.app/fx/stardust-cta.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#stardust-cta · Library: https://promptium-jet.vercel.app

Tags: button, particles, ai, glow, canvas

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `70`: number of stars
- `.15 + hov*2.2`: drift speed at rest and on hover
- `radial-gradient`: button colours

## Code

```html
<button class="sd"><canvas></canvas><span>Generate with AI</span></button>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sd{position:relative;padding:18px 34px;border:0;border-radius:14px;background:radial-gradient(120% 140% at 50% 120%,#7c3aed,#1e1b4b 60%,#0b0a1a);color:#fff;font:600 16px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;cursor:pointer;overflow:hidden;box-shadow:inset 0 0 0 1px #c4b5fd55,inset 0 1px 0 #ffffff44,0 10px 40px #7c3aed55;transition:box-shadow .4s,transform .3s}.sd canvas{position:absolute;inset:0;width:100%;height:100%}.sd span{position:relative;text-shadow:0 0 14px #c4b5fd}.sd:hover,.sd.demo{box-shadow:inset 0 0 0 1px #ddd6fe99,inset 0 1px 0 #ffffff66,0 14px 60px #8b5cf6aa;transform:translateY(-1px)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const b=document.querySelector('.sd'),c=b.querySelector('canvas'),x=c.getContext('2d'),d=Math.min(devicePixelRatio,2);let P=[],hov=0,tg=0;
function size(){c.width=b.offsetWidth*d;c.height=b.offsetHeight*d;P=Array.from({length:70},()=>({x:Math.random()*c.width,y:Math.random()*c.height,z:.3+Math.random()*.7,p:Math.random()*6}))}size();addEventListener('resize',size);
b.addEventListener('pointerenter',()=>tg=1);b.addEventListener('pointerleave',()=>tg=0);
const it=setInterval(()=>{tg=1-tg;b.classList.toggle('demo',tg===1)},1800);addEventListener('pointermove',()=>{clearInterval(it);b.classList.remove('demo')},{once:true});
(function l(t){hov+=(tg-hov)*.06;x.clearRect(0,0,c.width,c.height);for(const p of P){p.x+=(.15+hov*2.2)*p.z*d;if(p.x>c.width)p.x=0;const tw=.5+.5*Math.sin(t/400+p.p);x.globalAlpha=(.25+tw*.75)*p.z*(.6+hov*.4);x.fillStyle='#ede9fe';
 const s=(.6+p.z*1.1)*d*(1+hov*.4);x.fillRect(p.x,p.y,s,s);if(hov>.2&&p.z>.8){x.globalAlpha*=.4;x.fillRect(p.x-s*4*hov,p.y+s*.25,s*4*hov,s*.5)}}x.globalAlpha=1;if(!RM)requestAnimationFrame(l)})(0);
</script>
```
