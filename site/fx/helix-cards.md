# Helix Cards (3D)

> Sixteen colored cards spiral around a vertical axis in a double-turn helix that rotates slowly.

Source: https://promptium-jet.vercel.app/fx/helix-cards.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#helix-cards · Library: https://promptium-jet.vercel.app

Tags: css, 3d, helix, cards

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `45deg step`: cards per turn (360 / 45 = 8)
- `translateZ(27vmin)`: helix radius
- `4vmin`: vertical rise per card

## Code

```html
<div class="sc"><div class="hx"><i style="--i:0;--h:200"></i><i style="--i:1;--h:211"></i><i style="--i:2;--h:222"></i><i style="--i:3;--h:233"></i><i style="--i:4;--h:244"></i><i style="--i:5;--h:255"></i><i style="--i:6;--h:266"></i><i style="--i:7;--h:277"></i><i style="--i:8;--h:288"></i><i style="--i:9;--h:299"></i><i style="--i:10;--h:310"></i><i style="--i:11;--h:321"></i><i style="--i:12;--h:332"></i><i style="--i:13;--h:343"></i><i style="--i:14;--h:354"></i><i style="--i:15;--h:365"></i></div></div>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#0b0b0d;color:#f5f5f7;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
.sc{perspective:1000px}.hx{position:relative;width:0;height:0;transform-style:preserve-3d;animation:sp 16s linear infinite}
@keyframes sp{from{transform:rotateX(-10deg) rotateY(0)}to{transform:rotateX(-10deg) rotateY(-360deg)}}
.hx i{position:absolute;left:-7vmin;top:-4.5vmin;width:14vmin;height:9vmin;border-radius:1.6vmin;background:linear-gradient(135deg,hsl(var(--h) 85% 64%),hsl(calc(var(--h) + 40) 80% 46%));box-shadow:inset 0 0 0 1px #ffffff40;
 transform:rotateY(calc(var(--i) * 45deg)) translateZ(27vmin) translateY(calc((var(--i) - 7.5) * 4vmin))}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
