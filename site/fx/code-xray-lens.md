# Code X-Ray Lens (Cursor & Trails)

> A circular lens follows the pointer over a pricing card and shows the syntax-highlighted code that builds it, as if seeing through the UI.

Source: https://promptium-jet.vercel.app/fx/code-xray-lens.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#code-xray-lens · Library: https://promptium-jet.vercel.app

Tags: cursor, lens, code, clip-path, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--r`: lens radius (keep .rg size at twice it)
- `CODE`: the code shown inside the lens
- `syntax colours`: .k .a .s .p .n .c

## Code

```html
<div class="ui"><div class="pc"><h3>Pro</h3><p class="pr">$24<small>/mo</small></p><ul><li>Unlimited projects</li><li>Priority builds</li><li>Team roles</li></ul><button>Upgrade</button></div></div><pre class="cd"><span class="k">&lt;section</span> <span class="a">class</span>=<span class="s">"plan pro"</span><span class="k">&gt;</span>
  <span class="k">&lt;h3&gt;</span>Pro<span class="k">&lt;/h3&gt;</span>
  <span class="k">&lt;p</span> <span class="a">class</span>=<span class="s">"price"</span><span class="k">&gt;</span>$24<span class="k">&lt;/p&gt;</span>
  <span class="k">&lt;ul&gt;</span>
    <span class="k">&lt;li&gt;</span>Unlimited projects<span class="k">&lt;/li&gt;</span>
    <span class="k">&lt;li&gt;</span>Priority builds<span class="k">&lt;/li&gt;</span>
  <span class="k">&lt;/ul&gt;</span>
  <span class="k">&lt;button&gt;</span>Upgrade<span class="k">&lt;/button&gt;</span>
<span class="k">&lt;/section&gt;</span>

<span class="c">/* styles */</span>
<span class="a">.plan</span> { <span class="p">border-radius</span>: <span class="n">20px</span>; }
<span class="a">.price</span> { <span class="p">font-size</span>: <span class="n">48px</span>; }
<span class="a">button</span> { <span class="p">background</span>: <span class="s">#ededf2</span>; }
<span class="k">&lt;section</span> <span class="a">class</span>=<span class="s">"plan pro"</span><span class="k">&gt;</span>
  <span class="k">&lt;h3&gt;</span>Pro<span class="k">&lt;/h3&gt;</span>
  <span class="k">&lt;p</span> <span class="a">class</span>=<span class="s">"price"</span><span class="k">&gt;</span>$24<span class="k">&lt;/p&gt;</span>
  <span class="k">&lt;ul&gt;</span>
    <span class="k">&lt;li&gt;</span>Unlimited projects<span class="k">&lt;/li&gt;</span>
    <span class="k">&lt;li&gt;</span>Priority builds<span class="k">&lt;/li&gt;</span>
  <span class="k">&lt;/ul&gt;</span>
  <span class="k">&lt;button&gt;</span>Upgrade<span class="k">&lt;/button&gt;</span>
<span class="k">&lt;/section&gt;</span>

<span class="c">/* styles */</span>
<span class="a">.plan</span> { <span class="p">border-radius</span>: <span class="n">20px</span>; }
<span class="a">.price</span> { <span class="p">font-size</span>: <span class="n">48px</span>; }
<span class="a">button</span> { <span class="p">background</span>: <span class="s">#ededf2</span>; }
<span class="k">&lt;section</span> <span class="a">class</span>=<span class="s">"plan pro"</span><span class="k">&gt;</span>
  <span class="k">&lt;h3&gt;</span>Pro<span class="k">&lt;/h3&gt;</span>
  <span class="k">&lt;p</span> <span class="a">class</span>=<span class="s">"price"</span><span class="k">&gt;</span>$24<span class="k">&lt;/p&gt;</span>
  <span class="k">&lt;ul&gt;</span>
    <span class="k">&lt;li&gt;</span>Unlimited projects<span class="k">&lt;/li&gt;</span>
    <span class="k">&lt;li&gt;</span>Priority builds<span class="k">&lt;/li&gt;</span>
  <span class="k">&lt;/ul&gt;</span>
  <span class="k">&lt;button&gt;</span>Upgrade<span class="k">&lt;/button&gt;</span>
<span class="k">&lt;/section&gt;</span>

<span class="c">/* styles */</span>
<span class="a">.plan</span> { <span class="p">border-radius</span>: <span class="n">20px</span>; }
<span class="a">.price</span> { <span class="p">font-size</span>: <span class="n">48px</span>; }
<span class="a">button</span> { <span class="p">background</span>: <span class="s">#ededf2</span>; }</pre><i class="rg"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;-webkit-font-smoothing:antialiased}.ui{position:fixed;inset:0;display:grid;place-items:center;background:radial-gradient(circle at 50% 30%,#1b1840,#07070b 70%)}.pc{width:min(78vw,280px);padding:28px;border-radius:20px;background:linear-gradient(160deg,#17172a,#0e0e18);box-shadow:inset 0 0 0 1px #ffffff1a,0 30px 70px #0009}.pc h3{margin:0;font-size:15px;color:#a5b4fc}.pr{margin:10px 0 18px;font-size:48px;font-weight:700;letter-spacing:-.04em}.pr small{font-size:14px;color:#8a8aa0;font-weight:500}.pc ul{margin:0 0 22px;padding:0;list-style:none;display:grid;gap:10px;font-size:14px;color:#c8c8d8}.pc li::before{content:'\2713';color:#67e8f9;margin-right:8px}.pc button{width:100%;padding:12px;border:0;border-radius:10px;background:#ededf2;color:#000;font:600 14px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif}.cd{position:fixed;inset:0;margin:0;padding:6vh 8vw;background:#05050a;color:#c9c9d6;font:500 clamp(11px,1.8vmin,14px)/1.7 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;white-space:pre;overflow:hidden;clip-path:circle(var(--r,110px) at var(--x,50%) var(--y,50%))}.cd .k{color:#f472b6}.cd .a{color:#a5b4fc}.cd .s{color:#86efac}.cd .p{color:#67e8f9}.cd .n{color:#fdba74}.cd .c{color:#6b6b80}.rg{position:fixed;left:0;top:0;width:220px;height:220px;margin:-110px;border-radius:50%;box-shadow:0 0 0 1px #a5b4fc88,0 0 40px #6366f155,inset 0 0 30px #6366f133;pointer-events:none}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
let mx=innerWidth/2,my=innerHeight/2,auto=true;addEventListener('pointermove',e=>{auto=false;mx=e.clientX;my=e.clientY});
function pt(t){if(!auto||RM)return;const s=1,W=innerWidth,H=innerHeight;mx=W/2+Math.sin(t*.0009*s)*W*.3+Math.sin(t*.0023*s)*W*.05;my=H/2+Math.sin(t*.0014*s+1)*H*.26}
const b=document.body.style,rg=document.querySelector('.rg');function set(){b.setProperty('--x',mx+'px');b.setProperty('--y',my+'px');rg.style.transform=`translate(${mx}px,${my}px)`}
if(RM){set();addEventListener('pointermove',set)}else(function l(t){pt(t);set();requestAnimationFrame(l)})(0);
</script>
```
