# Greenhouse Young Serif (Fonts)

> Soft, sturdy Young Serif headlines on sage green with crisp Instrument Sans text, warmed by slowly turning dashed sun rings in the corner.

Source: https://promptium-jet.vercel.app/fx/font-young-serif-greenhouse.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#font-young-serif-greenhouse · Library: https://promptium-jet.vercel.app

Tags: typography, google-fonts, pairing, specimen, organic

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `<link> tag`: Google Fonts import; both families are SIL Open Font License
- `--bg / --fg / --acc / --mute`: palette on .sp
- `font-family`: display face on h1 and .g, text face on p and labels
- `motif`: dashed sun rings turning

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Young+Serif&family=Instrument+Sans:wght@400&display=swap" rel="stylesheet">
<main class="sp"><header><span>Young Serif</span><span>Open Font License &middot; Specimen</span></header><section class="mid"><div class="g">Rt</div><div class="tx"><small>Glasshouse no. 3</small><h1>Tomatoes, ripening in glass</h1><p>A heavy, friendly old-style serif with rounded details, paired with a neat grotesk for prices, labels and timetables.</p><ul class="wt"><li>Regular</li><li>Display</li><li>Text</li></ul></div></section><footer><span class="set">Aa Bb Cc Dd Ee Ff Gg &mdash; 0123456789 &amp; ?!</span><span>Display &middot; Young Serif<br>Text &middot; Instrument Sans</span></footer><svg class="mo" viewBox="0 0 200 200" aria-hidden="true"><g fill="none" stroke="var(--acc)" stroke-width="1.4"><circle cx="100" cy="100" r="18" stroke-dasharray="2 4"/><circle cx="100" cy="100" r="31" stroke-dasharray="3 6"/><circle cx="100" cy="100" r="44" stroke-dasharray="4 8"/><circle cx="100" cy="100" r="57" stroke-dasharray="5 10"/><circle cx="100" cy="100" r="70" stroke-dasharray="6 12"/><circle cx="100" cy="100" r="83" stroke-dasharray="7 14"/></g><circle cx="100" cy="100" r="12" fill="var(--acc)"/></svg></main>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:#dfe6d3;--fg:#1f2b1c;--acc:#a2643c;--mute:#6c7563;--df:'Young Serif',serif;--bf:'Instrument Sans',sans-serif}
.sp{position:fixed;inset:0;box-sizing:border-box;padding:6vmin 7vmin;display:grid;grid-template-rows:auto 1fr auto;gap:3vmin;background:var(--bg);color:var(--fg);overflow:hidden}
header,footer{position:relative;z-index:1;display:flex;justify-content:space-between;gap:4vmin;font:400 1.5vmin/1.5 var(--bf);letter-spacing:.24em;text-transform:uppercase;color:var(--mute)}
header{border-bottom:1px solid color-mix(in srgb,var(--acc) 40%,transparent);padding-bottom:1.6vmin}
footer{border-top:1px solid color-mix(in srgb,var(--acc) 40%,transparent);padding-top:1.6vmin;letter-spacing:.08em;text-transform:none;align-items:flex-end}footer span:last-child{text-align:right}
.set{font-family:var(--df);font-size:2.3vmin;color:var(--fg);opacity:.75}
.mid{position:relative;z-index:1;display:grid;grid-template-columns:auto minmax(0,1fr);gap:6vmin;align-items:center;animation:in 1.2s cubic-bezier(.2,.8,.2,1) backwards .1s}
.g{font:400 30vmin/.9 var(--df);color:var(--acc)}
small{display:block;font:400 1.6vmin var(--bf);letter-spacing:.38em;text-transform:uppercase;color:var(--acc);margin-bottom:2vmin}
h1{margin:0;font:400 8.4vmin/1.04 var(--df);letter-spacing:-.005em;max-width:15ch}
p{margin:2.4vmin 0 0;max-width:44ch;font:400 2.1vmin/1.65 var(--bf);opacity:.8}
.wt{display:flex;gap:3vmin;margin:2.6vmin 0 0;padding:0;list-style:none;font:400 1.5vmin var(--bf);letter-spacing:.18em;text-transform:uppercase;color:var(--mute)}
.wt li:nth-child(2){font-style:italic}.wt li:nth-child(3){font-weight:700}
@keyframes in{from{opacity:0;transform:translateY(14px)}}
.mo{position:absolute;right:4vmin;top:9vmin;height:34vmin;animation:mo 60s linear infinite}@keyframes mo{to{transform:rotate(1turn)}}

@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
