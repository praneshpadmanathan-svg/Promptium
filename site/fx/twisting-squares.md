# Twisting Squares (Backgrounds)

> Nested rounded squares that twist in sequence, making a soft spiral tunnel.

Source: https://promptium-jet.vercel.app/fx/twisting-squares.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#twisting-squares · Library: https://promptium-jet.vercel.app

Tags: css, background

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `colors`: hex values in the CSS
- `size`: background-size / dimensions
- `duration`: animation speed

## Code

```html
<i class="q" style="--i:1"></i><i class="q" style="--i:2"></i><i class="q" style="--i:3"></i><i class="q" style="--i:4"></i><i class="q" style="--i:5"></i><i class="q" style="--i:6"></i><i class="q" style="--i:7"></i><i class="q" style="--i:8"></i><i class="q" style="--i:9"></i><i class="q" style="--i:10"></i><i class="q" style="--i:11"></i><i class="q" style="--i:12"></i><i class="q" style="--i:13"></i><i class="q" style="--i:14"></i><i class="q" style="--i:15"></i><i class="q" style="--i:16"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:#0c0b12}.q{position:fixed;left:50%;top:50%;width:calc(var(--i) * 7vmin);height:calc(var(--i) * 7vmin);border:1px solid hsl(calc(250 + var(--i) * 8) 70% 70% / .55);border-radius:14%;transform:translate(-50%,-50%);animation:tw 8s cubic-bezier(.65,0,.35,1) infinite;animation-delay:calc(var(--i) * -.12s)}@keyframes tw{0%,100%{transform:translate(-50%,-50%) rotate(0)}50%{transform:translate(-50%,-50%) rotate(90deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
