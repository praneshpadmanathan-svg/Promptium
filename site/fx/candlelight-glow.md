# Candlelight Glow (Text)

> A small flame sways above a warm italic title whose glow and pool of light waver softly, like a single candle on a dinner table.

Source: https://promptium-jet.vercel.app/fx/candlelight-glow.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#candlelight-glow · Library: https://promptium-jet.vercel.app

Tags: text, glow, warm, js, ambient

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `sine terms`: gentle flicker; keep amplitudes small
- `#ffb45e`: glow color
- `flame gradient`: color of the flame

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@1,400&family=Jost:wght@400&display=swap" rel="stylesheet">

<div class="w"><i class="fl" id="fl"></i><h1 id="h">By candlelight</h1><p>A dinner for two &middot; Eight o'clock</p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#080504;color:#ffe9c7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
body{background:radial-gradient(calc(40vmin + var(--g,.5)*8vmin) calc(34vmin + var(--g,.5)*6vmin) at 50% 40%,#3a2314,#120b07 70%,#080504)}
.w{text-align:center;display:grid;justify-items:center}
.fl{width:3.2vmin;height:6vmin;margin-bottom:3vmin;border-radius:50% 50% 50% 50%/62% 62% 38% 38%;background:radial-gradient(60% 50% at 50% 75%,#fff7e0,#ffd27a 40%,#ff9a3c 70%,#ff6a2a00 100%);filter:blur(.4px) drop-shadow(0 0 14px #ffae5a);transform-origin:50% 100%}
h1{margin:0;font:italic 400 12vmin/1.05 'Cormorant Garamond',serif;color:#ffe9c7;text-shadow:0 0 14px #ffb45e99,0 0 50px #ff8a2a44}
p{margin:2.4vmin 0 0;font:400 1.7vmin 'Jost',sans-serif;letter-spacing:.42em;padding-left:.42em;text-transform:uppercase;color:#b38f6a}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const fl=document.getElementById('fl'),h=document.getElementById('h'),B=document.body.style;
function f(t){const v=.55+.22*Math.sin(t/430)+.14*Math.sin(t/1170+1.3)+.09*Math.sin(t/2310+2.1);
 h.style.textShadow=`0 0 ${(10+v*10).toFixed(1)}px rgba(255,180,94,${(.45+v*.35).toFixed(2)}),0 0 ${(36+v*30).toFixed(1)}px rgba(255,138,42,${(.2+v*.2).toFixed(2)})`;
 fl.style.transform=`rotate(${(Math.sin(t/610)*4+Math.sin(t/270)*1.2).toFixed(2)}deg) scale(${(.94+v*.1).toFixed(3)},${(.9+v*.16).toFixed(3)})`;
 B.setProperty('--g',v.toFixed(3));requestAnimationFrame(f)}
if(!RM)requestAnimationFrame(f);
</script>
```
