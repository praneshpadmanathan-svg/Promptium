# Magnetic Spotlight Menu (Cursor & Trails)

> A soft spotlight follows the pointer over a dimmed menu and snaps magnetically onto the nearest line, lighting it in champagne gold.

Source: https://promptium-jet.vercel.app/fx/magnetic-spotlight-menu.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#magnetic-spotlight-menu · Library: https://promptium-jet.vercel.app

Tags: cursor, spotlight, menu, magnetic

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.35`: magnetic pull toward a line's centre
- `100 / 150 (px)`: spotlight radius on a line and between lines
- `#ead3a2`: lit text color

## Code

```html
<i class="glow"></i><div class="st"><ul class="m b"><li><span>01</span>Collections</li><li><span>02</span>High Jewellery</li><li><span>03</span>Watchmaking</li><li><span>04</span>Heritage</li><li><span>05</span>Boutiques</li></ul><ul class="m g" aria-hidden="true"><li><span>01</span>Collections</li><li><span>02</span>High Jewellery</li><li><span>03</span>Watchmaking</li><li><span>04</span>Heritage</li><li><span>05</span>Boutiques</li></ul></div><p class="ft">Maison · by appointment</p>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#0a0a0b;color:#f3eee4;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}.st{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);display:grid}.m{grid-area:1/1;list-style:none;margin:0;padding:0}.m li{font:400 clamp(26px,7vmin,62px)/1.28 Georgia,Times New Roman,serif;letter-spacing:-.01em;display:flex;align-items:baseline;gap:18px;white-space:nowrap}.m span{font:500 11px system-ui;letter-spacing:.2em;opacity:.7}.b{color:#ffffff24}.g{color:#ead3a2;-webkit-mask:radial-gradient(circle var(--r,130px) at var(--x,50%) var(--y,50%),#000 0,#0009 45%,#0000 100%);mask:radial-gradient(circle var(--r,130px) at var(--x,50%) var(--y,50%),#000 0,#0009 45%,#0000 100%)}.glow{position:fixed;left:0;top:0;width:560px;height:560px;margin:-280px;border-radius:50%;background:radial-gradient(#c9a96e24,transparent 62%);pointer-events:none}.ft{position:fixed;left:0;right:0;bottom:5vh;margin:0;text-align:center;font-size:11px;letter-spacing:.35em;text-transform:uppercase;color:#6f695f}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let mx=innerWidth/2,my=innerHeight/2,auto=true;
addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto)return;const s=RM?.25:1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0011*s)*W*.32+Math.sin(t*.0029*s)*W*.05;my=H/2+Math.sin(t*.0017*s+1)*H*.28}
const st=document.querySelector('.st'),g=document.querySelector('.g'),gl=document.querySelector('.glow'),li=[...document.querySelectorAll('.b li')];let sx=mx,sy=my,r=130;
(function l(t){pt(t);const R=st.getBoundingClientRect();let tx=mx,ty=my,best=null,bd=1e9,tr=150;
 li.forEach(e=>{const b=e.getBoundingClientRect(),dd=Math.abs(my-(b.top+b.height/2));if(mx>b.left-80&&mx<b.right+80&&dd<bd){bd=dd;best=b}});
 if(best&&bd<best.height*.9){ty=best.top+best.height/2;tx=mx+(best.left+best.width*.4-mx)*.35;tr=100}
 sx+=(tx-sx)*.12;sy+=(ty-sy)*.12;r+=(tr-r)*.1;g.style.setProperty('--x',(sx-R.left).toFixed(1)+'px');g.style.setProperty('--y',(sy-R.top).toFixed(1)+'px');g.style.setProperty('--r',r.toFixed(1)+'px');
 gl.style.transform=`translate(${sx}px,${sy}px)`;requestAnimationFrame(l)})(0);
</script>
```
