# Thinking Orb (Loaders)

> A small iridescent orb wobbles and swirls like liquid while it works, above a Thinking label whose letters shimmer in a travelling wave.

Source: https://promptium-jet.vercel.app/fx/thinking-orb.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#thinking-orb · Library: https://promptium-jet.vercel.app

Tags: loader, ai, orb, gradient, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `.orb i backgrounds`: the three swirling colours
- `sp durations`: swirl speeds
- `wv`: label shimmer timing

## Code

```html
<div class="th"><div class="orb"><i></i><i></i><i></i></div><p><span style="--i:0">T</span><span style="--i:1">h</span><span style="--i:2">i</span><span style="--i:3">n</span><span style="--i:4">k</span><span style="--i:5">i</span><span style="--i:6">n</span><span style="--i:7">g</span></p></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#07070b;color:#ededf2;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.th{display:grid;justify-items:center;gap:22px}.orb{position:relative;width:84px;height:84px;filter:saturate(1.3);animation:wb 6s ease-in-out infinite}.orb i{position:absolute;inset:0;border-radius:50%;mix-blend-mode:screen;filter:blur(6px);animation:sp 3.6s linear infinite}.orb i:nth-child(1){background:radial-gradient(circle at 30% 30%,#818cf8,transparent 60%)}.orb i:nth-child(2){background:radial-gradient(circle at 70% 40%,#22d3ee,transparent 60%);animation-duration:4.4s;animation-direction:reverse}.orb i:nth-child(3){background:radial-gradient(circle at 50% 75%,#f472b6,transparent 60%);animation-duration:5.2s}.orb::after{content:'';position:absolute;inset:12%;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffffffcc,transparent 30%);mix-blend-mode:overlay}.th p{margin:0;font:500 15px -apple-system,BlinkMacSystemFont,'Segoe UI',system-ui,sans-serif;letter-spacing:.02em}.th span{display:inline-block;color:#6b6b80;animation:wv 1.8s ease-in-out infinite;animation-delay:calc(var(--i)*.09s)}@keyframes sp{to{transform:rotate(1turn)}}@keyframes wb{0%,100%{border-radius:50%;transform:scale(1)}33%{transform:scale(1.06,.95)}66%{transform:scale(.95,1.05)}}@keyframes wv{0%,60%,100%{color:#6b6b80;transform:none}25%{color:#e0e7ff;transform:translateY(-2px)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
