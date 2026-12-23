# Valley Mist (Backgrounds)

> Dawn over layered blue hills, with long banks of mist drifting between the ridges at different speeds.

Source: https://promptium-jet.vercel.app/fx/valley-mist.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#valley-mist · Library: https://promptium-jet.vercel.app

Tags: css, background, landscape, atmosphere, calm

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `hill fills`: ridge colours
- `.mi duration`: mist speed per layer
- `.sun`: sun position

## Code

```html
<i class="sun"></i><svg class="hl" style="height:46vh" viewBox="0 0 1000 300" preserveAspectRatio="none"><path fill="#9aa6b6" d="M0 300L0 95Q18 -1 111 45Q137 9 222 146Q287 88 333 116Q426 18 444 35Q508 20 556 70Q648 54 667 135Q723 65 778 108Q864 31 889 44Q975 1 1000 97L1000 300Z"/></svg><i class="mi" style="bottom:34vh;animation-duration:38s;animation-delay:-0s;opacity:0.80"></i><svg class="hl" style="height:36vh" viewBox="0 0 1000 300" preserveAspectRatio="none"><path fill="#7a879a" d="M0 300L0 104Q78 68 111 122Q194 95 222 130Q250 24 333 40Q407 24 444 81Q512 32 556 67Q576 26 667 84Q685 39 778 104Q861 44 889 62Q963 23 1000 81L1000 300Z"/></svg><i class="mi" style="bottom:24vh;animation-duration:29s;animation-delay:-7s;opacity:0.68"></i><svg class="hl" style="height:26vh" viewBox="0 0 1000 300" preserveAspectRatio="none"><path fill="#56627a" d="M0 300L0 73Q33 43 111 147Q129 99 222 117Q290 85 333 123Q367 28 444 62Q525 51 556 69Q636 5 667 43Q709 27 778 140Q870 76 889 99Q912 86 1000 146L1000 300Z"/></svg><i class="mi" style="bottom:14vh;animation-duration:20s;animation-delay:-14s;opacity:0.56"></i>
<style>
html,body{margin:0;height:100%;overflow:hidden}
body{background:linear-gradient(#b7c6d5,#e8dbcd 58%,#f4e2cd)}.sun{position:fixed;left:62%;top:28vh;width:16vmin;height:16vmin;border-radius:50%;background:radial-gradient(closest-side,#fffaf0,#fff1dc 60%,#fff1dc00)}.hl{position:fixed;left:0;bottom:0;width:100%}.mi{position:fixed;left:-60vw;width:220vw;height:16vh;border-radius:50%;background:radial-gradient(closest-side,#fffffff0,#fff0);filter:blur(16px);animation:m linear infinite alternate}@keyframes m{to{transform:translateX(40vw)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
```
