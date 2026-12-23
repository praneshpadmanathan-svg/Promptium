# Terminal Session (Text)

> A terminal window types a deploy command, then streams resolved packages, braille spinners, a block progress bar and green checks until the build is live.

Source: https://promptium-jet.vercel.app/fx/terminal-session.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#terminal-session · Library: https://promptium-jet.vercel.app

Tags: text, terminal, typing, cli, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `run()`: the scripted session: commands, spinners and outputs
- `SP`: braille spinner frames
- `14`: lines kept before old ones scroll off

## Code

```html
<div class="tm"><header><i></i><i></i><i></i><span>deploy &mdash; zsh</span></header><div class="o" id="o"></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.tm{width:min(92vw,620px);border-radius:14px;background:#0c0c12;box-shadow:inset 0 0 0 1px #ffffff17,0 40px 80px #000a;overflow:hidden}.tm header{display:flex;align-items:center;gap:7px;padding:12px 14px;background:#13131b;border-bottom:1px solid #ffffff0f}.tm header i{width:11px;height:11px;border-radius:50%;background:#3a3a46}.tm header span{margin:0 auto;font:500 12px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;color:#7a7a8c;transform:translateX(-20px)}.o{height:min(52vh,300px);padding:16px 18px;box-sizing:border-box;font:500 clamp(11px,1.9vmin,14px)/1.75 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#d4d4de;overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end}.ln{white-space:pre;overflow:hidden;text-overflow:ellipsis}.ln b{color:#818cf8;font-weight:600}.ln i{color:#f472b6;font-style:normal}.ln em{color:#67e8f9;font-style:normal}.ln u{color:#4ade80;text-decoration:none}.ln q{color:#818cf8;quotes:none}.ln s{color:#2c2c3a;text-decoration:none}.dim,.ln .dim{color:#6b6b7e}.ok{color:#4ade80}.ok b{color:#4ade80;animation:pu 1.4s ease-in-out infinite}.cmd span::after{content:'';display:inline-block;width:.55em;height:1.1em;vertical-align:-.2em;background:#d4d4de;margin-left:1px;animation:bl 1s steps(1) infinite}.ln:not(:last-child) span::after{display:none}@keyframes bl{50%{opacity:0}}@keyframes pu{50%{opacity:.35}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const o=document.getElementById('o'),sl=ms=>new Promise(r=>setTimeout(r,RM?0:ms)),SP='\u280b\u2819\u2839\u2838\u283c\u2834\u2826\u2827\u2807\u280f';
function line(cls){const l=document.createElement('div');l.className='ln '+(cls||'');o.appendChild(l);while(o.children.length>14)o.firstChild.remove();return l}
async function type(t){const l=line('cmd');l.innerHTML='<b>~/app</b> <i>$</i> <span></span>';const s=l.querySelector('span');for(const ch of t){s.textContent+=ch;await sl(35+Math.random()*60)}await sl(350)}
async function spin(t,n,done){const l=line();for(let k=0;k<n&&!RM;k++){l.innerHTML=`<em>${SP[k%10]}</em> ${t}`;await sl(80)}l.innerHTML=`<u>\u2713</u> ${done}`}
async function bar(t){const l=line();for(let p=0;p<=100;p+=RM?100:4){const n=Math.round(p/5);l.innerHTML=`<em>\u2191</em> ${t} <q>${'\u2588'.repeat(n)}<s>${'\u2591'.repeat(20-n)}</s></q> ${p}%`;await sl(45)}}
async function run(){for(;;){o.innerHTML='';await type('ship deploy --env production');line('dim').textContent='  Resolving 214 packages\u2026';await sl(400);
 await spin('Building application',20,'Built in 2.41s');await bar('Uploading');line().innerHTML='<u>\u2713</u> 128 assets <span class="dim">(1.9 MB)</span>';await sl(300);
 await spin('Running checks',16,'12 of 12 checks passed');line('ok').innerHTML='<b>\u25cf</b> Live on production <span class="dim">\u00b7 build 7f3c2a \u00b7 eu-west</span>';if(RM)return;await sl(3800)}}
run();
</script>
```
