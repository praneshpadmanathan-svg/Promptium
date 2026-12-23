# Ripple Distort Hover (Buttons & Hover)

> Hovering an image card sends a liquid ripple through it: an SVG displacement swells mid-transition and settles as the picture eases into a slight zoom.

Source: https://promptium-jet.vercel.app/fx/ripple-distort-card.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#ripple-distort-card · Library: https://promptium-jet.vercel.app

Tags: svg-filter, hover, image, distortion

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `42`: peak displacement during the transition
- `baseFrequency`: ripple grain
- `.08`: hover zoom

## Code

```html
<figure class="cd" id="cd"><svg viewBox="0 0 300 400"><defs><filter id="dz" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence id="tb" type="fractalNoise" baseFrequency=".012 .03" numOctaves="2" seed="3"/><feDisplacementMap id="dm" in="SourceGraphic" scale="0" xChannelSelector="R" yChannelSelector="G"/></filter><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2440"/><stop offset=".6" stop-color="#d98f62"/><stop offset="1" stop-color="#f4d6a6"/></linearGradient><clipPath id="cl"><rect width="300" height="400"/></clipPath></defs><g clip-path="url(#cl)"><g id="im" filter="url(#dz)"><rect x="-30" y="-30" width="360" height="300" fill="url(#sk)"/><circle cx="190" cy="230" r="34" fill="#fff1d2"/><path d="M-30 262 L60 200 L130 250 L200 215 L330 262 Z" fill="#3e3550"/><rect x="-30" y="262" width="360" height="170" fill="#15182c"/><rect x="145" y="272" width="90" height="2" fill="#fff1d2" opacity="0.70"/><rect x="155" y="286" width="70" height="2" fill="#fff1d2" opacity="0.63"/><rect x="150" y="300" width="80" height="2" fill="#fff1d2" opacity="0.56"/><rect x="165" y="314" width="50" height="2" fill="#fff1d2" opacity="0.49"/><rect x="160" y="328" width="60" height="2" fill="#fff1d2" opacity="0.42"/><rect x="175" y="342" width="30" height="2" fill="#fff1d2" opacity="0.35"/></g></g></svg><figcaption><small>Nº 04</small>Couchant</figcaption></figure>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.cd{margin:0;width:min(62vw,300px);position:relative;cursor:pointer}.cd svg{display:block;width:100%;height:auto;box-shadow:0 30px 60px #0008}.cd figcaption{margin-top:14px;font:italic 400 20px Georgia,serif;color:#efe6d4}.cd small{display:block;font:500 9px system-ui;font-style:normal;letter-spacing:.3em;color:#c9a96e;margin-bottom:4px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cd=document.getElementById('cd'),dm=document.getElementById('dm'),tb=document.getElementById('tb'),im=document.getElementById('im');let on=false,p=0,auto=true;
cd.addEventListener('pointerenter',()=>on=true);cd.addEventListener('pointerleave',()=>on=false);const it=setInterval(()=>{if(auto)on=!on},2300);
addEventListener('pointermove',()=>{if(auto){auto=false;clearInterval(it);on=cd.matches(':hover')}},{once:true});
(function l(t){p+=((on?1:0)-p)*.05;if(p>.001||on){const amp=RM?0:p*(1-p)*4*42+p*4;dm.setAttribute('scale',amp.toFixed(2));tb.setAttribute('baseFrequency',(.012+Math.sin(t*.0007)*.002).toFixed(4)+' '+(.03+Math.cos(t*.0009)*.006).toFixed(4))}
 im.setAttribute('transform',`translate(150 200) scale(${(1+p*.08).toFixed(4)}) translate(-150 -200)`);requestAnimationFrame(l)})(0);
</script>
```
