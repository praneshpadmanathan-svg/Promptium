# Decode Text (Text)

> Letters scramble through random characters and lock into place one by one, cycling through phrases.

Source: https://promptium-jet.vercel.app/fx/scramble-text.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#scramble-text · Library: https://promptium-jet.vercel.app

Tags: text, js, cyber, hero

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `PHRASES`: list of lines to cycle
- `CHARS`: scramble alphabet
- `hold time`: pause between phrases (ms)

## Code

```html
<h1 id="t"></h1>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display',system-ui,sans-serif}
body{background:#0a0a0a;color:#f5f5f7}h1{font:600 8vmin/1 ui-monospace,SFMono-Regular,Menlo,monospace;letter-spacing:-.02em;margin:0}
h1 span{color:#4ade80}
</style>
<script>
const PHRASES=['Design is how it works.','Ship it today.','Make it feel alive.'],CHARS='!<>-_\\/[]{}=+*^?#ABCDEF0123';const el=document.getElementById('t');
function run(to){return new Promise(res=>{const q=[...to].map((ch,i)=>({ch,start:Math.random()*20|0,end:20+i*1.5+Math.random()*10|0}));let f=0;
 (function step(){let out='',done=0;for(const o of q){if(f>=o.end){done++;out+=o.ch}else if(f>=o.start)out+=`<span>${CHARS[Math.random()*CHARS.length|0]}</span>`;else out+='&nbsp;'}
  el.innerHTML=out;f++;done===q.length?res():requestAnimationFrame(step)})()})}
(async()=>{let i=0;for(;;){await run(PHRASES[i++%PHRASES.length]);await new Promise(r=>setTimeout(r,1600))}})();
</script>
```
