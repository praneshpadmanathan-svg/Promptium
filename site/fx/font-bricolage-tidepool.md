# Tidepool Bricolage (Fonts)

> Expressive, ink-trapped Bricolage Grotesque in deep sea blue over a Newsreader text column, with tide lines gently rocking along the foot of the card.

Source: https://promptium-jet.vercel.app/fx/font-bricolage-tidepool.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#font-bricolage-tidepool · Library: https://promptium-jet.vercel.app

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
- `motif`: tide lines rocking along the bottom

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700&family=Newsreader:ital,opsz,wght@0,6..72,400;1,6..72,400&display=swap" rel="stylesheet">
<main class="sp"><header><span>Bricolage Grotesque</span><span>Open Font License &middot; Specimen</span></header><section class="mid"><div class="g">Sw</div><div class="tx"><small>Coastal survey</small><h1>What the tide leaves behind</h1><p>A quirky contemporary grotesk with optical sizes and ink traps for headlines, set over a calm editorial serif for long reads.</p><ul class="wt"><li>Bold</li><li>Italic</li><li>Display</li></ul></div></section><footer><span class="set">Aa Bb Cc Dd Ee Ff Gg &mdash; 0123456789 &amp; ?!</span><span>Display &middot; Bricolage Grotesque<br>Text &middot; Newsreader</span></footer><div class="mo" aria-hidden="true"><i style="--k:0"></i><i style="--k:1"></i><i style="--k:2"></i><i style="--k:3"></i></div></main>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:#0f2c3a;--fg:#e9f1ee;--acc:#7cc9c0;--mute:#8fb0b2;--df:'Bricolage Grotesque',sans-serif;--bf:'Newsreader',serif}
.sp{position:fixed;inset:0;box-sizing:border-box;padding:6vmin 7vmin;display:grid;grid-template-rows:auto 1fr auto;gap:3vmin;background:var(--bg);color:var(--fg);overflow:hidden}
header,footer{position:relative;z-index:1;display:flex;justify-content:space-between;gap:4vmin;font:400 1.5vmin/1.5 var(--bf);letter-spacing:.24em;text-transform:uppercase;color:var(--mute)}
header{border-bottom:1px solid color-mix(in srgb,var(--acc) 40%,transparent);padding-bottom:1.6vmin}
footer{border-top:1px solid color-mix(in srgb,var(--acc) 40%,transparent);padding-top:1.6vmin;letter-spacing:.08em;text-transform:none;align-items:flex-end}footer span:last-child{text-align:right}
.set{font-family:var(--df);font-size:2.3vmin;color:var(--fg);opacity:.75}
.mid{position:relative;z-index:1;display:grid;grid-template-columns:auto minmax(0,1fr);gap:6vmin;align-items:center;animation:in 1.2s cubic-bezier(.2,.8,.2,1) backwards .1s}
.g{font:700 30vmin/.9 var(--df);color:var(--acc)}
small{display:block;font:400 1.6vmin var(--bf);letter-spacing:.38em;text-transform:uppercase;color:var(--acc);margin-bottom:2vmin}
h1{margin:0;font:700 8.4vmin/1.04 var(--df);letter-spacing:-.005em;max-width:15ch}
p{margin:2.4vmin 0 0;max-width:44ch;font:400 2.1vmin/1.65 var(--bf);opacity:.8}
.wt{display:flex;gap:3vmin;margin:2.6vmin 0 0;padding:0;list-style:none;font:400 1.5vmin var(--bf);letter-spacing:.18em;text-transform:uppercase;color:var(--mute)}
.wt li:nth-child(2){font-style:italic}.wt li:nth-child(3){font-weight:700}
@keyframes in{from{opacity:0;transform:translateY(14px)}}
.mo{position:absolute;left:0;right:0;bottom:0;height:22vmin;overflow:hidden;pointer-events:none}.mo i{position:absolute;left:-50%;width:200%;bottom:calc(var(--k)*4vmin - 4vmin);height:12vmin;border-radius:45%;border-top:1.5px solid var(--acc);opacity:calc(.7 - var(--k)*.14);animation:mo calc(9s + var(--k)*3s) ease-in-out infinite alternate}@keyframes mo{from{transform:translateX(-6%) rotate(-1deg)}to{transform:translateX(6%) rotate(1deg)}}

@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
