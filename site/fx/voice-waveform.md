# Voice Waveform (Loaders)

> A mirrored voice waveform of rounded bars ripples with a speech-like rhythm inside a recording pill with a red dot and a running timer.

Source: https://promptium-jet.vercel.app/fx/voice-waveform.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#voice-waveform · Library: https://promptium-jet.vercel.app

Tags: loader, audio, voice, waveform, js

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `N`: number of bars
- `env()`: fake speech envelope; replace with an AnalyserNode level
- `bar gradient`: bar colours

## Code

```html
<div class="vw"><i class="dot"></i><div class="bars"></div><time>0:00</time></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.vw{display:flex;align-items:center;gap:16px;padding:14px 20px;border-radius:99px;background:#0e0e17;box-shadow:inset 0 0 0 1px #ffffff14,0 20px 50px #0008}.dot{width:10px;height:10px;border-radius:50%;background:#ef4444;box-shadow:0 0 12px #ef4444;animation:pu 1.2s ease-in-out infinite}.bars{display:flex;align-items:center;gap:3px;height:44px}.bars i{width:3px;height:100%;border-radius:3px;background:linear-gradient(#a5b4fc,#818cf8,#a5b4fc);transform:scaleY(.08);transition:transform .09s linear}time{font:500 13px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#9a9ab0;min-width:4ch}@keyframes pu{50%{opacity:.35}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const B=document.querySelector('.bars'),tm=document.querySelector('time'),N=34;B.innerHTML='<i></i>'.repeat(N);const I=[...B.children];let lv=Array(N).fill(.08);
function env(t){const s=Math.max(0,Math.sin(t*6.1))*Math.max(0,Math.sin(t*1.7+.5))*(.6+.4*Math.sin(t*11.3));return Math.sin(t*.5)>-.4?s:0}
(function l(ms){const t=ms/1000,e=env(t);lv.pop();lv.unshift(.08+e*(.6+.4*Math.random()));I.forEach((b,i)=>{const j=Math.abs(i-N/2)/(N/2),v=lv[Math.round(j*(N-1)*.5)]*(1-j*.35);b.style.transform=`scaleY(${v.toFixed(3)})`});
 tm.textContent=`${Math.floor(t/60)}:${String(Math.floor(t%60)).padStart(2,'0')}`;if(!RM)requestAnimationFrame(l)})(0);
</script>
```
