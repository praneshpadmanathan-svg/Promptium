# Rise Reveal (Text)

> Each word slides up from behind a mask in a soft stagger. The classic premium product-page entrance.

Source: https://promptium-jet.vercel.app/fx/rise-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#rise-reveal · Library: https://promptium-jet.vercel.app

Tags: text, css, stagger, entrance

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--d`: delay step between words
- `easing`: cubic-bezier of the rise
- `loop`: remove the setInterval to play once

## Code

```html
<h1 id="t">Light. Years ahead.</h1>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display',system-ui,sans-serif}
body{background:#fff;color:#1d1d1f}h1{font-size:11vmin;letter-spacing:-.05em;margin:0;font-weight:700;text-align:center}
.w{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.08em}
.w>span{display:inline-block;transform:translateY(110%);animation:up .9s cubic-bezier(.2,.8,.2,1) forwards;animation-delay:calc(var(--i)*90ms)}
@keyframes up{to{transform:none}}
</style>
<script>
const el=document.getElementById('t'),txt=el.textContent;
function play(){el.innerHTML=txt.split(' ').map((w,i)=>`<span class="w"><span style="--i:${i}">${w}</span></span>`).join(' ')}
play();setInterval(play,3500);
</script>
```
