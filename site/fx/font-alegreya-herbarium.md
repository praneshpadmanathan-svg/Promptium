# Herbarium Alegreya (Fonts)

> Calligraphic Alegreya italics over Alegreya Sans notes on an herbarium-sheet cream, with a leafy sprig swaying gently at the edge of the card.

Source: https://promptium-jet.vercel.app/fx/font-alegreya-herbarium.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#font-alegreya-herbarium · Library: https://promptium-jet.vercel.app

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
- `motif`: leafy sprig swaying from its base

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,500;0,700;1,500&family=Alegreya+Sans:wght@400&display=swap" rel="stylesheet">
<main class="sp"><header><span>Alegreya</span><span>Open Font License &middot; Specimen</span></header><section class="mid"><div class="g">Ag</div><div class="tx"><small>Specimen no. 214</small><h1>Collected on the <em>north slope.</em></h1><p>A calligraphic serif with a lively, pen-made rhythm and its matching sans for labels, ideal for botanical journals and garden studios.</p><ul class="wt"><li>Regular</li><li>Italic</li><li>Bold</li></ul></div></section><footer><span class="set">Aa Bb Cc Dd Ee Ff Gg &mdash; 0123456789 &amp; ?!</span><span>Display &middot; Alegreya<br>Text &middot; Alegreya Sans</span></footer><svg class="mo" viewBox="0 0 120 220" aria-hidden="true"><g fill="none" stroke="var(--acc)" stroke-width="2" stroke-linecap="round"><path d="M60 215 C 58 150, 66 90, 60 10"/></g><g fill="var(--acc)" opacity=".85"><path transform="translate(60 200) rotate(55)" d="M0 0 C 10 -8, 30 -8, 40 0 C 30 8, 10 8, 0 0Z"/><path transform="translate(60 174) rotate(-55)" d="M0 0 C 10 -8, 30 -8, 40 0 C 30 8, 10 8, 0 0Z"/><path transform="translate(60 148) rotate(55)" d="M0 0 C 10 -8, 30 -8, 40 0 C 30 8, 10 8, 0 0Z"/><path transform="translate(60 122) rotate(-55)" d="M0 0 C 10 -8, 30 -8, 40 0 C 30 8, 10 8, 0 0Z"/><path transform="translate(60 96) rotate(55)" d="M0 0 C 10 -8, 30 -8, 40 0 C 30 8, 10 8, 0 0Z"/><path transform="translate(60 70) rotate(-55)" d="M0 0 C 10 -8, 30 -8, 40 0 C 30 8, 10 8, 0 0Z"/><path transform="translate(60 44) rotate(55)" d="M0 0 C 10 -8, 30 -8, 40 0 C 30 8, 10 8, 0 0Z"/></g></svg></main>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:#f3eedf;--fg:#22301f;--acc:#5d7a45;--mute:#7b7d68;--df:'Alegreya',serif;--bf:'Alegreya Sans',sans-serif}
.sp{position:fixed;inset:0;box-sizing:border-box;padding:6vmin 7vmin;display:grid;grid-template-rows:auto 1fr auto;gap:3vmin;background:var(--bg);color:var(--fg);overflow:hidden}
header,footer{position:relative;z-index:1;display:flex;justify-content:space-between;gap:4vmin;font:400 1.5vmin/1.5 var(--bf);letter-spacing:.24em;text-transform:uppercase;color:var(--mute)}
header{border-bottom:1px solid color-mix(in srgb,var(--acc) 40%,transparent);padding-bottom:1.6vmin}
footer{border-top:1px solid color-mix(in srgb,var(--acc) 40%,transparent);padding-top:1.6vmin;letter-spacing:.08em;text-transform:none;align-items:flex-end}footer span:last-child{text-align:right}
.set{font-family:var(--df);font-size:2.3vmin;color:var(--fg);opacity:.75}
.mid{position:relative;z-index:1;display:grid;grid-template-columns:auto minmax(0,1fr);gap:6vmin;align-items:center;animation:in 1.2s cubic-bezier(.2,.8,.2,1) backwards .1s}
.g{font:500 30vmin/.9 var(--df);color:var(--acc)}
small{display:block;font:400 1.6vmin var(--bf);letter-spacing:.38em;text-transform:uppercase;color:var(--acc);margin-bottom:2vmin}
h1{margin:0;font:500 8.4vmin/1.04 var(--df);letter-spacing:-.005em;max-width:15ch}
p{margin:2.4vmin 0 0;max-width:44ch;font:400 2.1vmin/1.65 var(--bf);opacity:.8}
.wt{display:flex;gap:3vmin;margin:2.6vmin 0 0;padding:0;list-style:none;font:400 1.5vmin var(--bf);letter-spacing:.18em;text-transform:uppercase;color:var(--mute)}
.wt li:nth-child(2){font-style:italic}.wt li:nth-child(3){font-weight:700}
@keyframes in{from{opacity:0;transform:translateY(14px)}}
.mo{position:absolute;right:5vmin;bottom:9vmin;height:46vmin;transform-origin:50% 100%;animation:mo 6s ease-in-out infinite alternate}@keyframes mo{from{transform:rotate(-4deg)}to{transform:rotate(5deg)}}

@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
