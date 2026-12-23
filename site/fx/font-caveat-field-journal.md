# Field Journal Caveat (Fonts)

> Brisk Caveat handwriting heads a pencil-grid field journal page set in Lora, while a fern frond draws itself in fine line beside the notes.

Source: https://promptium-jet.vercel.app/fx/font-caveat-field-journal.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#font-caveat-field-journal · Library: https://promptium-jet.vercel.app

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
- `motif`: fern frond drawing itself in line

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&family=Lora:ital,wght@0,400;1,400&display=swap" rel="stylesheet">
<main class="sp"><header><span>Caveat</span><span>Open Font License &middot; Specimen</span></header><section class="mid"><div class="g">Fk</div><div class="tx"><small>Day 12 &middot; Wetlands</small><h1>Saw three herons at the far bank</h1><p>A natural, quick handwriting for headings and margin notes, grounded by a calm, well-built text serif.</p><ul class="wt"><li>Regular</li><li>Italic</li><li>Bold</li></ul></div></section><footer><span class="set">Aa Bb Cc Dd Ee Ff Gg &mdash; 0123456789 &amp; ?!</span><span>Display &middot; Caveat<br>Text &middot; Lora</span></footer><svg class="mo" viewBox="0 0 200 200" aria-hidden="true"><g fill="none" stroke="var(--acc)" stroke-width="1.6" stroke-linecap="round"><path pathLength="1" d="M20 190 C 60 140, 120 90, 180 20"/><path pathLength="1" d="M20 190 q -14 -18 -22 -30"/><path pathLength="1" d="M20 190 q 16 6 30.0 4"/><path pathLength="1" d="M36 173 q -13 -17 -21 -29"/><path pathLength="1" d="M36 173 q 15 5 28.5 3"/><path pathLength="1" d="M52 156 q -12 -16 -20 -28"/><path pathLength="1" d="M52 156 q 14 4 27.0 2"/><path pathLength="1" d="M68 139 q -11 -15 -19 -27"/><path pathLength="1" d="M68 139 q 13 3 25.5 1"/><path pathLength="1" d="M84 122 q -10 -14 -18 -26"/><path pathLength="1" d="M84 122 q 12 2 24.0 0"/><path pathLength="1" d="M100 105 q -9 -13 -17 -25"/><path pathLength="1" d="M100 105 q 11 1 22.5 -1"/><path pathLength="1" d="M116 88 q -8 -12 -16 -24"/><path pathLength="1" d="M116 88 q 10 0 21.0 -2"/><path pathLength="1" d="M132 71 q -7 -11 -15 -23"/><path pathLength="1" d="M132 71 q 9 -1 19.5 -3"/><path pathLength="1" d="M148 54 q -6 -10 -14 -22"/><path pathLength="1" d="M148 54 q 8 -2 18.0 -4"/></g></svg></main>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:#f7f4ea;--fg:#2b2a24;--acc:#3f6b5a;--mute:#8a8676;--df:'Caveat',cursive;--bf:'Lora',serif}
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
.mo{position:absolute;right:4vmin;bottom:8vmin;height:40vmin}.mo path{stroke-dasharray:1 1;stroke-dashoffset:1;animation:mo 9s ease-in-out infinite}@keyframes mo{0%{stroke-dashoffset:1}35%,80%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}
.sp{background:linear-gradient(#3f6b5a14 1px,transparent 1px) 0 0/100% 3.2vmin,linear-gradient(90deg,#3f6b5a14 1px,transparent 1px) 0 0/3.2vmin 100%,var(--bg)}h1{font-size:9.4vmin;transform:rotate(-1.5deg)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
```
