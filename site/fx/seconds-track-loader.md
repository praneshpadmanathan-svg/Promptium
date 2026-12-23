# Seconds Track (Loaders)

> A railway seconds track of sixty ticks lights clockwise in a smooth sweep, each tick glowing gold then fading slowly behind the leading edge.

Source: https://promptium-jet.vercel.app/fx/seconds-track-loader.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#seconds-track-loader · Library: https://promptium-jet.vercel.app

Tags: loader, css, watchmaking, sweep

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `60 ticks / 6deg`: track resolution
- `3s`: one sweep
- `35%`: length of the fading tail

## Code

```html
<div class="tk"><i style="--i:0" class="b"></i><i style="--i:1"></i><i style="--i:2"></i><i style="--i:3"></i><i style="--i:4"></i><i style="--i:5" class="b"></i><i style="--i:6"></i><i style="--i:7"></i><i style="--i:8"></i><i style="--i:9"></i><i style="--i:10" class="b"></i><i style="--i:11"></i><i style="--i:12"></i><i style="--i:13"></i><i style="--i:14"></i><i style="--i:15" class="b"></i><i style="--i:16"></i><i style="--i:17"></i><i style="--i:18"></i><i style="--i:19"></i><i style="--i:20" class="b"></i><i style="--i:21"></i><i style="--i:22"></i><i style="--i:23"></i><i style="--i:24"></i><i style="--i:25" class="b"></i><i style="--i:26"></i><i style="--i:27"></i><i style="--i:28"></i><i style="--i:29"></i><i style="--i:30" class="b"></i><i style="--i:31"></i><i style="--i:32"></i><i style="--i:33"></i><i style="--i:34"></i><i style="--i:35" class="b"></i><i style="--i:36"></i><i style="--i:37"></i><i style="--i:38"></i><i style="--i:39"></i><i style="--i:40" class="b"></i><i style="--i:41"></i><i style="--i:42"></i><i style="--i:43"></i><i style="--i:44"></i><i style="--i:45" class="b"></i><i style="--i:46"></i><i style="--i:47"></i><i style="--i:48"></i><i style="--i:49"></i><i style="--i:50" class="b"></i><i style="--i:51"></i><i style="--i:52"></i><i style="--i:53"></i><i style="--i:54"></i><i style="--i:55" class="b"></i><i style="--i:56"></i><i style="--i:57"></i><i style="--i:58"></i><i style="--i:59"></i><b>Calibrating</b></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.tk{position:relative;width:150px;height:150px;display:grid;place-items:center}.tk i{position:absolute;left:50%;top:0;width:1.4px;height:9px;margin-left:-.7px;transform-origin:50% 75px;transform:rotate(calc(var(--i)*6deg));background:#c9a96e;opacity:.14;animation:tk 3s linear infinite;animation-delay:calc(var(--i)*.05s - 3s)}.tk i.b{width:2.4px;margin-left:-1.2px;height:15px}@keyframes tk{0%{opacity:1;box-shadow:0 0 6px #e8cf98}35%{opacity:.35;box-shadow:none}100%{opacity:.14}}.tk b{font:500 9px/1 system-ui;letter-spacing:.38em;text-indent:.38em;text-transform:uppercase;color:#8d867a}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
