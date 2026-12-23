# Pigment Drop Loader (Loaders)

> A drop of rose pigment falls into a bowl of clear water, splashes, sends out rings and blooms into a soft cloud of colour that clears before the next drop.

Source: https://promptium-jet.vercel.app/fx/pigment-drop-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#pigment-drop-loader · Library: https://promptium-jet.vercel.app

Tags: loader, css, water, watercolor

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `--s`: overall size
- `colours`: hex values in the CSS
- `animation duration`: loop length
- `#c4456c`: pigment colour
- `2.6s`: drop cycle

## Code

```html
<div class="l"><i class="dp"></i><i class="cl"></i><i class="rg"></i><i class="rg b"></i></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#e9eef0;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.l{--s:110px;position:relative;width:var(--s);height:var(--s);border-radius:50%;background:radial-gradient(circle at 50% 45%,#f4f8f8,#d7e6e8 70%);box-shadow:inset 0 -6px 14px #9fb8bd66,0 10px 24px #0002;overflow:hidden}.dp{position:absolute;left:50%;top:-14%;width:10%;height:14%;margin-left:-5%;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:#c4456c;animation:dp 2.6s cubic-bezier(.5,0,.9,.5) infinite}.cl{position:absolute;left:50%;top:50%;width:60%;height:60%;margin:-30%;border-radius:50%;background:radial-gradient(closest-side,#c4456caa,#c4456c55 60%,#c4456c00);filter:blur(4px);transform:scale(0);animation:cl 2.6s ease-out infinite}.rg{position:absolute;left:50%;top:50%;width:30%;height:30%;margin:-15%;border-radius:50%;border:1.5px solid #ffffffcc;opacity:0;animation:rg 2.6s ease-out infinite}.rg.b{animation-delay:.18s}@keyframes dp{0%{transform:translateY(0)}34%{transform:translateY(470%)}35%,100%{transform:translateY(470%) scale(0)}}@keyframes cl{0%,34%{transform:scale(0);opacity:1}70%{transform:scale(1.3) rotate(40deg);opacity:.9}100%{transform:scale(1.6) rotate(70deg);opacity:0}}@keyframes rg{0%,34%{transform:scale(.2);opacity:0}36%{opacity:.9}80%,100%{transform:scale(3);opacity:0}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
