# Streaming Answer (Text)

> A chat assistant thinks for a beat, then streams its answer token by token, each word resolving from a soft blur with a pulsing caret leading.

Source: https://promptium-jet.vercel.app/fx/streaming-answer.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#streaming-answer · Library: https://promptium-jet.vercel.app

Tags: text, ai, chat, streaming, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `QA`: question and answer pairs; wrap code in backticks
- `45 + rand*70 (ms)`: delay between tokens
- `@keyframes tk`: how each token resolves

## Code

```html
<div class="cv"><div class="u"></div><div class="a"><i class="av"></i><div class="bd"><span class="th"><i></i><i></i><i></i></span><p></p></div></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.cv{width:min(92vw,560px);display:grid;gap:16px;font:400 clamp(13px,2.1vmin,16px)/1.6 -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif}.u{justify-self:end;max-width:80%;padding:11px 15px;border-radius:16px 16px 4px 16px;background:#22223a;color:#f2f2fa;animation:in .4s cubic-bezier(.2,.8,.2,1)}.a{display:flex;gap:12px;align-items:flex-start}.av{flex:none;width:28px;height:28px;border-radius:9px;background:conic-gradient(from 200deg,#818cf8,#22d3ee,#f472b6,#818cf8);box-shadow:0 0 18px #818cf866}.bd{min-height:28px;color:#d6d6e2}.bd p{margin:4px 0 0}.bd code{font:500 .9em ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;padding:2px 6px;border-radius:5px;background:#ffffff12;color:#a5f3fc}.bd .t{animation:tk .5s ease-out both}.bd p.on::after{content:'';display:inline-block;width:8px;height:8px;margin-left:4px;border-radius:50%;background:#a5b4fc;animation:pl .8s ease-in-out infinite}.th{display:none;gap:5px;padding-top:10px}.th.on{display:flex}.th i{width:6px;height:6px;border-radius:50%;background:#8b8ba3;animation:bo 1s ease-in-out infinite}.th i:nth-child(2){animation-delay:.15s}.th i:nth-child(3){animation-delay:.3s}@keyframes tk{from{opacity:0;filter:blur(4px)}}@keyframes pl{50%{transform:scale(.6);opacity:.5}}@keyframes bo{50%{transform:translateY(-4px);opacity:.4}}@keyframes in{from{opacity:0;transform:translateY(8px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const QA=[["How do I rotate an API key?","Open Settings, choose `Keys` and press `Rotate` . The old key keeps working for 24 hours so you can update your services without downtime ."],
 ["Can I limit a key to one project?","Yes . When you create a key , pick a project under `Scope` . Requests from other projects will be rejected with a clear error ."],
 ["What happens if a key leaks?","Revoke it right away from the `Keys` page . We also scan public code and will alert you if a key shows up somewhere it should not ."]];
const u=document.querySelector('.u'),p=document.querySelector('.bd p'),th=document.querySelector('.th'),sl=ms=>new Promise(r=>setTimeout(r,ms));let k=0;
async function run(){for(;;){const [q,a]=QA[k++%QA.length];u.style.animation='none';void u.offsetWidth;u.style.animation='';u.textContent=q;p.innerHTML='';p.classList.remove('on');
 if(RM){p.innerHTML=a.replace(/ ([.,])/g,'$1').replace(/`([^`]+)`/g,'<code>$1</code>');return}
 th.classList.add('on');await sl(1100);th.classList.remove('on');p.classList.add('on');
 for(const tk of a.split(' ')){const s=document.createElement('span');s.className='t';if(/^`.+`$/.test(tk)){const c=document.createElement('code');c.textContent=tk.slice(1,-1);s.appendChild(c)}else s.textContent=tk;
  if(!/^[.,]$/.test(tk))p.appendChild(document.createTextNode(' '));p.appendChild(s);await sl(45+Math.random()*70)}
 p.classList.remove('on');await sl(3200)}}
run();
</script>
```
