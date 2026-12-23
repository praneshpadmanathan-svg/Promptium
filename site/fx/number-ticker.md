# Number Ticker (Text)

> Digits roll vertically like a mechanical counter to show a changing price.

Source: https://promptium-jet.vercel.app/fx/number-ticker.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#number-ticker · Library: https://promptium-jet.vercel.app

Tags: text, typography

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `text`: edit the words in the HTML
- `font-size`: headline size
- `colors`: hex values in the CSS

## Code

```html
<div class="tk" id="k"></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#fff;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.tk{display:flex;font-size:16vmin;font-weight:700;letter-spacing:-.04em;height:1.1em;overflow:hidden;font-variant-numeric:tabular-nums}.tk .col{display:flex;flex-direction:column;transition:transform 1s cubic-bezier(.3,1.1,.4,1)}.tk .col span{height:1.1em;line-height:1.1em}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const k=document.getElementById('k');function show(v){const s='$'+v.toLocaleString();k.innerHTML=[...s].map(ch=>/\d/.test(ch)?`<div class=col style="transform:translateY(-${ch*1.1}em)">${[...'0123456789'].map(d=>`<span>${d}</span>`).join('')}</div>`:`<span>${ch}</span>`).join('')}let v=1299;show(v);setInterval(()=>{v=1000+Math.random()*8999|0;const cols=k.querySelectorAll('.col'),s=String(v).padStart(4,'0');if(cols.length===4)cols.forEach((c,i)=>c.style.transform=`translateY(-${s[i]*1.1}em)`);else show(v)},2000)</script>
```
