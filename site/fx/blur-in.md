# Blur In (Text)

> Words come into focus one by one, from blurry to sharp.

Source: https://promptium-jet.vercel.app/fx/blur-in.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#blur-in · Library: https://promptium-jet.vercel.app

Tags: text, typography, css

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
<h1 id="t">Focus on what matters</h1>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#fff;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
h1{margin:0;font-size:12vmin;letter-spacing:-.045em;font-weight:700;text-align:center}h1{font-size:9vmin;color:#1d1d1f}.wd{display:inline-block;filter:blur(12px);opacity:0;animation:b 1s forwards;animation-delay:calc(var(--i)*.15s)}@keyframes b{to{filter:none;opacity:1}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>const el=document.getElementById('t'),s=el.textContent;function p(){el.innerHTML=s.split(' ').map((w,i)=>`<span class="wd" style="--i:${i}">${w}</span>`).join(' ')}p();setInterval(p,3600)</script>
```
