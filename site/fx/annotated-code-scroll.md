# Annotated Code Scroll (Scroll)

> Scrolling through explanatory steps highlights the matching lines in a sticky code panel, dimming the rest and sliding a gradient marker beside them.

Source: https://promptium-jet.vercel.app/fx/annotated-code-scroll.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#annotated-code-scroll · Library: https://promptium-jet.vercel.app

Tags: scroll, code, sticky, docs, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `ACODE`: lines of code in the panel
- `ANN`: steps as (first line, end line, title, text)
- `top:18vh`: sticky position of the code panel

## Code

```html
<header class="hd"><small>Quickstart</small><h1>Read the code, step by step</h1><span>Scroll &darr;</span></header><div class="ac"><div class="nt"><section data-a="0" data-b="1"><em>Step 1</em><h2>Import</h2><p>Pull in the client factory from the SDK.</p></section><section data-a="2" data-b="6"><em>Step 2</em><h2>Configure</h2><p>Pick a region and how many times to retry.</p></section><section data-a="7" data-b="12"><em>Step 3</em><h2>Request</h2><p>Typed helpers wrap every endpoint.</p></section><section data-a="13" data-b="14"><em>Step 4</em><h2>Observe</h2><p>Route errors to your reporter.</p></section></div><div class="cp"><pre><i class="mk"></i><span class="cl"><b>1</b>import { createClient } from './sdk'</span><span class="cl"><b>2</b> </span><span class="cl"><b>3</b>const client = createClient({</span><span class="cl"><b>4</b>  region: 'eu-west',</span><span class="cl"><b>5</b>  retries: 3,</span><span class="cl"><b>6</b>})</span><span class="cl"><b>7</b> </span><span class="cl"><b>8</b>export async function getUser(id) {</span><span class="cl"><b>9</b>  const res = await client.get(`/users/${id}`)</span><span class="cl"><b>10</b>  if (!res.ok) throw new Error(res.status)</span><span class="cl"><b>11</b>  return res.json()</span><span class="cl"><b>12</b>}</span><span class="cl"><b>13</b> </span><span class="cl"><b>14</b>client.on('error', report)</span></pre></div></div><footer class="ft">You&rsquo;re ready to ship.</footer>
<style>
html,body{margin:0;height:100%;overflow:hidden}
html,body{overflow:auto!important;height:auto}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif;-webkit-font-smoothing:antialiased}body{background:#07070b;color:#ededf2}.hd{min-height:80vh;display:grid;place-content:center;justify-items:center;gap:14px;text-align:center;padding:0 6vw}.hd small{font:500 11px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.2em;text-transform:uppercase;color:#a5b4fc}.hd h1{margin:0;font-size:clamp(30px,8vmin,72px);line-height:1;letter-spacing:-.05em;font-weight:650}.hd span{font-size:12px;color:#6b6b80}.ft{min-height:60vh;display:grid;place-items:center;color:#6b6b80;font-size:14px}.ac{display:grid;grid-template-columns:1fr 1.3fr;gap:5vw;padding:0 6vw}.nt section{min-height:75vh;display:grid;align-content:center;gap:8px;opacity:.3;transition:opacity .4s}.nt section.on{opacity:1}.nt em{font:500 12px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-style:normal;color:#67e8f9}.nt h2{margin:0;font-size:clamp(22px,4.4vmin,38px);letter-spacing:-.04em}.nt p{margin:0;color:#9a9ab0;max-width:30ch}.cp{position:sticky;top:18vh;height:fit-content;border-radius:16px;background:#0c0c13;box-shadow:inset 0 0 0 1px #ffffff14}.cp pre{position:relative;margin:0;padding:18px 0;font:500 clamp(11px,1.8vmin,14px)/1.9 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;overflow:hidden}.cl{display:block;padding:0 18px 0 54px;position:relative;white-space:pre;color:#c9c9d6;opacity:.25;transition:opacity .35s,color .35s}.cl.on{opacity:1;color:#f2f2fa}.cl b{position:absolute;left:14px;width:26px;text-align:right;font-weight:400;color:#4a4a5c}.mk{position:absolute;left:0;width:3px;border-radius:0 3px 3px 0;background:linear-gradient(#818cf8,#22d3ee);box-shadow:0 0 14px #818cf8;transition:top .45s cubic-bezier(.2,.8,.2,1),height .45s cubic-bezier(.2,.8,.2,1)}@media (max-width:640px){.ac{grid-template-columns:1fr}.cp{top:8vh}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));const S=[...document.querySelectorAll('.nt section')],L=[...document.querySelectorAll('.cl')],mk=document.querySelector('.mk');let cur=-1;
function u(){const mid=innerHeight*.55;let k=0;S.forEach((s,i)=>{if(s.getBoundingClientRect().top<mid)k=i});if(k===cur)return;cur=k;S.forEach((s,i)=>s.classList.toggle('on',i===k));const a=+S[k].dataset.a,b=+S[k].dataset.b;
 if(!L[a]||!L[b-1])return;L.forEach((l,i)=>l.classList.toggle('on',i>=a&&i<b));mk.style.top=L[a].offsetTop+'px';mk.style.height=(L[b-1].offsetTop+L[b-1].offsetHeight-L[a].offsetTop)+'px'}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u();let au=true;addEventListener('wheel',()=>au=false,{once:true});addEventListener('touchstart',()=>au=false,{once:true});let dir=1;(function as(){if(!au)return;scrollBy(0,dir*1.5);if(innerHeight+scrollY>=document.body.scrollHeight-2)dir=-1;if(scrollY<=0)dir=1;requestAnimationFrame(as)})();if(matchMedia('(prefers-reduced-motion: reduce)').matches)au=false;
</script>
```
