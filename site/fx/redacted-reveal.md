# Redacted Reveal (Text)

> Black bars slide off key words in a sentence one by one, then slide back to cover them again.

Source: https://promptium-jet.vercel.app/fx/redacted-reveal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#redacted-reveal · Library: https://promptium-jet.vercel.app

Tags: text, reveal, css-only

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `span.r`: words hidden under bars
- `--i`: reveal order
- `bar color`: #1d1d1f

## Code

```html
<p>The plan is <span class="r" style="--i:0">simple</span>: make it <span class="r" style="--i:1">clear</span>, make it <span class="r" style="--i:2">kind</span>.</p>
<style>
html,body{margin:0;height:100%;overflow:hidden;display:grid;place-items:center;background:#fff;color:#1d1d1f;font-family:-apple-system,BlinkMacSystemFont,system-ui,sans-serif}
p{margin:0 8vw;font-size:7.5vmin;font-weight:700;letter-spacing:-.03em;line-height:1.35;text-align:center}.r{position:relative;display:inline-block;color:#0a84ff}.r::after{content:'';position:absolute;inset:.1em -.06em;background:#1d1d1f;border-radius:.08em;transform-origin:right;animation:r 6s cubic-bezier(.77,0,.18,1) infinite;animation-delay:calc(var(--i)*.35s)}@keyframes r{0%,15%{transform:scaleX(1);transform-origin:right}35%,75%{transform:scaleX(0);transform-origin:right}76%{transform:scaleX(0);transform-origin:left}95%,100%{transform:scaleX(1);transform-origin:left}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
