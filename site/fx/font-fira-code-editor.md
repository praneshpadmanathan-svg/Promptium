# Ligature Fira Code (Fonts)

> Fira Code shown in a code editor card with a stepping line highlight, beside a ligature sample that toggles its programming ligatures on and off.

Source: https://promptium-jet.vercel.app/fx/font-fira-code-editor.md · Live demo: https://promptium-jet.vercel.app/fx/run.html#font-fira-code-editor · Library: https://promptium-jet.vercel.app

Tags: typography, google-fonts, specimen, product, monospace

License: MIT (free for personal and commercial use). See https://promptium-jet.vercel.app/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

- `<link> tag`: Google Fonts import (both families are SIL Open Font License)
- `--df / --bf`: display and text font stacks
- `--bg / --fg / --acc`: palette
- `pre.code`: sample code (wrap tokens in .k .s .c .n)
- `2200 (ms)`: ligature on/off toggle interval

## Code

```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fira+Code:wght@300..700&family=Fira+Sans:wght@400;500&display=swap" rel="stylesheet">
<main class="sp"><header><b>Fira Code</b><em>Code editor</em><span>Text &middot; Fira Sans</span></header><div class="mid ed"><div class="win"><div class="bar"><i></i><i></i><i></i><span>pipeline.ts</span></div><pre class="code"><span class="c">// retry failed jobs with backoff</span>
<span class="k">export const</span> run = <span class="k">async</span> (job) =&gt; {
  <span class="k">for</span> (<span class="k">let</span> i = <span class="n">0</span>; i &lt;= <span class="n">3</span>; i++) {
    <span class="k">const</span> res = <span class="k">await</span> job.exec();
    <span class="k">if</span> (res.ok !== <span class="k">false</span>) <span class="k">return</span> res;
    <span class="k">await</span> sleep(<span class="n">2</span> ** i * <span class="n">250</span>);
  }
  <span class="k">throw new</span> Error(<span class="s">"gave up"</span>);
};</pre></div><div class="lg"><small>Ligatures</small><b class="lig">=&gt; != === &lt;= &gt;= -&gt; ::</b><u>on</u></div></div><footer><p>A monospace with ligatures for common operators, paired with its humanist sans sibling for docs and UI.</p><span>OFL &middot; Google Fonts</span></footer></main>
<style>
html,body{margin:0;height:100%;overflow:hidden;background:var(--bg)}
:root{--bg:#0f1117;--fg:#e6e8ef;--acc:#82aaff;--mute:#6b7280;--df:'Fira Code',monospace;--bf:'Fira Sans',sans-serif}
.sp{position:fixed;inset:0;box-sizing:border-box;padding:6vmin 7vmin;display:grid;grid-template-rows:auto 1fr auto;gap:3vmin;background:var(--bg);color:var(--fg);font-family:var(--bf)}
.sp header{display:flex;justify-content:space-between;align-items:center;gap:3vmin;font:500 1.6vmin/1 var(--bf);letter-spacing:.06em;color:var(--mute);text-transform:uppercase}
.sp header b{font:600 2.4vmin/1 var(--df);letter-spacing:-.02em;color:var(--fg);text-transform:none}.sp header em{font-style:normal;padding:.6vmin 1.2vmin;border-radius:99px;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--acc) 50%,transparent);color:var(--acc)}
.sp footer{display:flex;justify-content:space-between;align-items:flex-end;gap:4vmin;border-top:1px solid color-mix(in srgb,var(--fg) 12%,transparent);padding-top:2vmin}
.sp footer p{margin:0;max-width:46ch;font:400 2vmin/1.6 var(--bf);color:var(--mute)}.sp footer span{font:500 1.6vmin var(--bf);color:var(--acc);white-space:nowrap}
.mid{align-self:center;animation:in 1.1s cubic-bezier(.2,.8,.2,1) backwards .1s}@keyframes in{from{opacity:0;transform:translateY(14px)}}
.ed{display:grid;grid-template-columns:1fr auto;gap:5vmin;align-items:center}.win{border-radius:1.6vmin;background:color-mix(in srgb,var(--fg) 5%,var(--bg));box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--fg) 12%,transparent);overflow:hidden}
.bar{display:flex;gap:.8vmin;align-items:center;padding:1.4vmin 1.8vmin;border-bottom:1px solid color-mix(in srgb,var(--fg) 8%,transparent)}.bar i{width:1.2vmin;height:1.2vmin;border-radius:50%;background:color-mix(in srgb,var(--fg) 22%,transparent)}.bar span{margin-left:1.2vmin;font:500 1.5vmin var(--df);color:var(--mute)}
.code{position:relative;margin:0;padding:2.4vmin 2.8vmin;font:400 2.3vmin/1.75 var(--df);white-space:pre;color:var(--fg)}.code::before{content:'';position:absolute;left:0;right:0;height:1.75em;top:2.4vmin;background:color-mix(in srgb,var(--acc) 12%,transparent);box-shadow:inset 2px 0 0 var(--acc);animation:ln 9s steps(1) infinite}
.code .k{color:var(--acc)}.code .s{color:color-mix(in srgb,var(--acc) 40%,#9be7a8)}.code .c{color:var(--mute)}.code .n{color:color-mix(in srgb,var(--acc) 30%,#f5b97a)}
.lg{display:grid;gap:1.4vmin;justify-items:start}.lg small{font:500 1.5vmin var(--bf);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}.lig{font:500 4.4vmin/1.2 var(--df);color:var(--fg);transition:opacity .3s}
.lg u{text-decoration:none;font:600 1.4vmin var(--bf);padding:.6vmin 1.2vmin;border-radius:99px;background:var(--acc);color:var(--bg)}.lg.off .lig{font-variant-ligatures:none}.lg.off u{background:transparent;color:var(--mute);box-shadow:inset 0 0 0 1px var(--mute)}
@keyframes ln{0%{transform:translateY(0)}14%{transform:translateY(1.75em)}28%{transform:translateY(3.5em)}42%{transform:translateY(5.25em)}57%{transform:translateY(7em)}71%{transform:translateY(8.75em)}85%{transform:translateY(10.5em)}}
@media (max-width:600px){.ed{grid-template-columns:1fr}}

@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
<script>
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const lg=document.querySelector('.lg'),u=lg.querySelector('u');if(!RM)setInterval(()=>{lg.classList.toggle('off');u.textContent=lg.classList.contains('off')?'off':'on'},2200);
</script>
```
