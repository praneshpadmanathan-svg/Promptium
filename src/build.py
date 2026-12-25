import hashlib, json, os, shutil, html, sys
sys.path.insert(0, os.path.dirname(__file__))
import fx1, fx2, fx3, fx4, fx5, fx6, fx7, fx8, fx9, fx10, fx11, fx12, fx13, fx14
from fx1 import FX
_N = len(FX)
import fx16, fx17  # the Luxury collection: Premium
_N2 = len(FX)
PREMIUM = set()  # everything is free (Dec 24, 2026)
import fx15  # lighting batch (free)
import fx18, fx19, fx20  # tech, nature and new-category batches (free)
import fx21, fx22  # Dec 25: cards, charts, media, nav, transitions, forms
PREMIUM_URL = os.environ.get("PREMIUM_URL", "")
import community; community.load(FX)  # one file per effect in community/
import datetime
PROMO_UNTIL = os.environ.get("PROMO_UNTIL", "")  # Premium is free for everyone until this date (inclusive)
PROMO = bool(PROMO_UNTIL) and datetime.date.today() <= datetime.date.fromisoformat(PROMO_UNTIL)
PROMO_LABEL = datetime.date.fromisoformat(PROMO_UNTIL).strftime("%b %-d, %Y") if PROMO_UNTIL else ""
LOCKED = set() if PROMO else PREMIUM

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "site")
SITE = "Promptium"
ORIGIN = os.environ.get("ORIGIN", "https://promptium-jet.vercel.app")  # replaced at deploy time

seen = set()
for f in FX:
    assert f["slug"] not in seen, f["slug"]; seen.add(f["slug"])

CATS = ["Backgrounds","Shaders","Particles","Cursor & Trails","Text","Fonts","Buttons & Hover","Cards","Navigation & Menus","Page Transitions","Forms & Inputs","Image & Media","Charts & Data","Loaders","3D","Scroll"]
FX.sort(key=lambda f: CATS.index(f["cat"]))

if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, "fx"))

def standalone(f):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(f['name'])} · {SITE}</title><meta name="robots" content="noindex"></head>
<body>
{f['code']}{GLFB if 'webgl' in f['code'] else ''}{RMFB if ('requestAnimationFrame' in f['code'] and 'prefers-reduced-motion' not in f['code']) else ''}</body></html>
"""

# gallery-only helpers (not part of the code handed to an AI)
GLFB = """<script>(function(){var t=document.createElement('canvas');if(t.getContext('webgl')||t.getContext('experimental-webgl'))return;var s=document.createElement('style');s.textContent='canvas{opacity:0}body{background:radial-gradient(60% 80% at 30% 30%,#5e5ce6aa,transparent),radial-gradient(60% 80% at 75% 70%,#ff375f88,transparent),#07070a!important;animation:fbg 8s ease-in-out infinite alternate}@keyframes fbg{to{background-position:40px 30px,-40px -20px,0 0}}body::after{content:"Live preview needs WebGL";position:fixed;left:50%;bottom:18px;transform:translateX(-50%);font:500 12px system-ui;color:#fff9;letter-spacing:.02em}';document.head.appendChild(s)})()</script>"""
RMFB = """<script>(function(){if(!matchMedia('(prefers-reduced-motion: reduce)').matches)return;var r=window.requestAnimationFrame.bind(window),n=0;window.requestAnimationFrame=function(cb){return n++<90?r(cb):setTimeout(function(){r(cb)},120)}})()</script>"""

def credit(f):
    return f"Contributed by: https://github.com/{f['author']}\n\n" if f.get("author") else ""

def spec(f):
    params = "\n".join(f"- `{k}`: {v}" for k, v in f["params"])
    return f"""# {f['name']} ({f['cat']})

> {f['summary']}

Source: {ORIGIN}/fx/{f['slug']}.md · Live demo: {ORIGIN}/fx/run.html#{f['slug']} · Library: {ORIGIN}

Tags: {', '.join(f['tags'])}

{credit(f)}License: MIT (free for personal and commercial use). See {ORIGIN}/legal.html

## Instructions for the AI implementing this

1. The code below is a complete, working HTML snippet with no libraries (the Fonts effects only load Google Fonts). Recreate the same visual effect in the user's project.
2. Adapt it to the user's stack (plain HTML, React, Vue, Svelte, Next.js, etc.). In React, put the markup in JSX, the CSS in the component's stylesheet, and run the script in a `useEffect` with cleanup (cancel `requestAnimationFrame`, remove event listeners).
3. Scope it: the demo fills the whole viewport (`html, body` rules, `position: fixed`, `innerWidth`). If the user wants it inside a section, size it to that container instead (use the container's `getBoundingClientRect()` and a `ResizeObserver`), and prefix CSS class names to avoid collisions.
4. Keep the auto-demo behavior only if the user wants motion without interaction; otherwise remove it (scripts that animate on their own until a pointer event, or toggle a `.demo` class).
5. Respect `prefers-reduced-motion` and keep `devicePixelRatio` handling for sharp canvases. A canvas needs both its pixel size (`width`/`height` attributes, times devicePixelRatio) and a CSS size (for example `width:100%;height:100%`), or it will look cropped on high-density screens.
6. If the code loads Google Fonts, keep the `<link>` tags (or self-host the same font files, which are under the SIL Open Font License).

## Customize

{params}

## Code

```html
{f['code'].rstrip()}
```
""" if f["slug"] not in LOCKED else f"""# {f['name']} ({f['cat']}) · Premium

> {f['summary']}

This effect is part of the Promptium Premium Luxury collection. Its code and AI-ready spec come with Premium: {ORIGIN}/pricing.html

Live demo: {ORIGIN}/library.html#fx/{f['slug']}
Tags: {', '.join(f['tags'])}
"""

data = []
for f in FX:
    open(os.path.join(OUT, "fx", f["slug"] + ".md"), "w").write(spec(f))
    data.append({k: f[k] for k in ("slug","name","cat","summary","tags")} | {"params": f["params"], "code": "" if f["slug"] in LOCKED else f["code"]} | ({"premium": True} if f["slug"] in PREMIUM else {}))

# llms.txt (index) and llms-full.txt (everything)
lines = [f"# {SITE}", "", f"> {SITE} is a library of {len(FX)} copy-ready web effects (animated backgrounds, WebGL shaders, particles, cursor trails, text animations, hover effects, loaders, 3D and scroll effects). Every effect is a complete, dependency-free HTML snippet with an AI-readable spec page.", "",
         "To implement an effect, fetch its .md page: it contains integration instructions, customization options and the full source.", "", f"- [All effects in one file]({ORIGIN}/llms-full.txt)", f"- [License: MIT]({ORIGIN}/legal.html)", ""]
for c in CATS:
    lines.append(f"## {c}\n")
    for f in FX:
        if f["cat"] == c:
            lines.append(f"- [{f['name']}]({ORIGIN}/fx/{f['slug']}.md): {f['summary']}" + (((" (Premium, free until " + PROMO_LABEL + ")") if PROMO else " (Premium)") if f['slug'] in PREMIUM else ""))
    lines.append("")
open(os.path.join(OUT, "llms.txt"), "w").write("\n".join(lines) + "\n## Themes (whole prebuilt sites)\n\n" + "".join(f"- [{t['name']}]({ORIGIN}/themes/{t['slug']}.md): {t['summary']}\n" for t in json.load(open(os.path.join(os.path.dirname(__file__), "themes", "themes.json")))))
open(os.path.join(OUT, "llms-full.txt"), "w").write("\n\n---\n\n".join(spec(f) for f in FX if f["slug"] not in LOCKED))
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n")
urls = [ORIGIN + "/", ORIGIN + "/library.html", ORIGIN + "/themes.html", ORIGIN + "/llms.txt", ORIGIN + "/legal.html"] + [f"{ORIGIN}/fx/{f['slug']}.md" for f in FX]
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
CONTACT = os.environ.get("CONTACT", "ClipsareCool3@gmail.com")
shutil.copytree(os.path.join(os.path.dirname(__file__), "fonts"), os.path.join(OUT, "fonts"))
for extra in ("legal.html","LICENSE.txt"):
    t = open(os.path.join(os.path.dirname(__file__), extra)).read()
    t = t.replace('<a href="mailto:__CONTACT__">__CONTACT__</a>', f'<a href="mailto:{CONTACT}">{CONTACT}</a>' if CONTACT else 'the site owner (a contact email will be listed here before launch)')
    open(os.path.join(OUT, extra), "w").write(t)
json.dump({f["slug"]: standalone(f) for f in FX}, open(os.path.join(OUT, "fx", "index.json"), "w"), separators=(",",":"))
os.makedirs(os.path.join(OUT, "fx", "d"))
for f in FX: open(os.path.join(OUT, "fx", "d", f["slug"] + ".html"), "w").write(standalone(f))
json.dump([f["slug"] for f in FX], open(os.path.join(OUT, "fx", "slugs.json"), "w"), separators=(",",":"))
open(os.path.join(OUT, "fx", "run.html"), "w").write("""<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Promptium demo</title><style>html,body{margin:0;background:#000}</style></head><body><script>
(async()=>{const s=decodeURIComponent(location.hash.slice(1));const r=await fetch('index.json?v=__V__');const all=await r.json();const h=all[s];if(!h){document.body.style.cssText='color:#888;font:14px system-ui;display:grid;place-items:center;height:100vh';document.body.textContent='Effect not found';return}document.open();document.write(h);document.close()})();
</script></body></html>""".replace("__V__", str(len(FX)) + "-" + hashlib.sha256("".join(f["code"] for f in FX).encode()).hexdigest()[:8]))

tpl = open(os.path.join(os.path.dirname(__file__), "index.template.html")).read()
counts = {c: sum(1 for f in FX if f["cat"] == c) for c in CATS}
json.dump({d["slug"]: d["code"] for d in data if d["code"]}, open(os.path.join(OUT, "fx", "code.json"), "w"), separators=(",",":"))

lite = [{k: v for k, v in d.items() if k not in ("code", "params")} for d in data]
json.dump({d["slug"]: d["params"] for d in data}, open(os.path.join(OUT, "fx", "params.json"), "w"), separators=(",",":"))
idx = (tpl.replace("__DATA__", json.dumps(lite).replace("</", "<\\/"))
          .replace("__COUNT__", str(len(FX)))
          .replace("__CATS__", json.dumps(CATS))
          .replace("__ORIGIN__", ORIGIN).replace("__PREMIUM_URL__", PREMIUM_URL).replace("__PROMO__", PROMO_LABEL if PROMO else "")
          .replace("__STATIC__", "".join(f'<li><a href="fx/{f["slug"]}.md">{html.escape(f["name"])}</a> ({html.escape(f["cat"])})</li>' for f in FX)))
open(os.path.join(OUT, "library.html"), "w").write(idx)
home = open(os.path.join(os.path.dirname(__file__), "home.template.html")).read()
home = (home.replace("__COUNT__", str(len(FX))).replace("__ORIGIN__", ORIGIN).replace("__NCATS__", str(len(CATS)))
            .replace("__CATCOUNTS__", json.dumps(counts)).replace("__PROMO__", PROMO_LABEL if PROMO else "").replace("__SKILL_URL__", skill_build.REPO_URL if False else "https://github.com/praneshpadmanathan-svg/promptium-claude-skill"))
open(os.path.join(OUT, "index.html"), "w").write(home)
pass  # pricing page retired: everything is free
# ---- social preview image on every page ----
shutil.copy(os.path.join(os.path.dirname(__file__), "og.png"), os.path.join(OUT, "og.png"))
OG = (f'<meta property="og:image" content="{ORIGIN}/og.png">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
      f'<meta property="og:image:alt" content="Promptium: every effect, one link away. A black hole with a glowing ring on a starfield.">\n'
      f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="{ORIGIN}/og.png">\n<meta property="og:site_name" content="Promptium">\n')
def add_og(name):
    path = os.path.join(OUT, name); h = open(path).read()
    h = h.replace('<meta name="twitter:card" content="summary_large_image">\n', '')
    if 'og:image"' not in h: h = h.replace('</head>', OG + '</head>', 1)
    if 'og:title' not in h:
        t = h[h.index('<title>')+7:h.index('</title>')]
        h = h.replace('</head>', f'<meta property="og:title" content="{t}">\n<meta property="og:type" content="website">\n</head>', 1)
    open(path, 'w').write(h)
# ---- themes: whole prebuilt sites ----
_td = os.path.join(os.path.dirname(__file__), "themes")
THEMES = json.load(open(os.path.join(_td, "themes.json")))
os.makedirs(os.path.join(OUT, "themes"), exist_ok=True)
for t in THEMES:
    code = open(os.path.join(_td, t["slug"] + ".html")).read()
    open(os.path.join(OUT, "themes", t["slug"] + ".html"), "w").write(code)
    open(os.path.join(OUT, "themes", t["slug"] + ".md"), "w").write(f"""# {t['name']} · {t['kind']} (Promptium theme)

> {t['summary']}

Source: {ORIGIN}/themes/{t['slug']}.md · Live site: {ORIGIN}/themes/{t['slug']}.html

Built-in animations: {'; '.join(t['animations'])}.

Sections: {', '.join(t['sections'])}.

License: MIT (free for personal and commercial use). See {ORIGIN}/legal.html

## Instructions for the AI building this site

1. This is a complete, working one-page website with its animations built in. Rebuild it in the user's stack (plain HTML, React, Next.js, Vue, Svelte, Astro). Keep every animation listed above.
2. Replace the placeholder brand, copy and section content with the user's own. Keep the structure, spacing, typography scale and motion unless the user asks otherwise.
3. Split it into components (navigation, hero, each section, footer). Run canvas and WebGL code in an effect with cleanup (cancel requestAnimationFrame, remove listeners, lose the WebGL context on unmount).
4. Keep the prefers-reduced-motion handling, the devicePixelRatio cap and the fallbacks.
5. Check contrast and keyboard focus after changing colours or copy.

## Full source

```html
{code.rstrip()}
```
""")
th = open(os.path.join(os.path.dirname(__file__), "themes.template.html")).read()
th = th.replace("__THEMES__", json.dumps(THEMES).replace("</", "<\\/")).replace("__ORIGIN__", ORIGIN).replace("__COUNT__", str(len(FX)))
open(os.path.join(OUT, "themes.html"), "w").write(th)
for _p in ["index.html", "library.html", "themes.html", "legal.html"] + [f"themes/{t['slug']}.html" for t in THEMES]: add_og(_p)
open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls + [f"{ORIGIN}/themes/{t['slug']}.html" for t in THEMES] + [f"{ORIGIN}/themes/{t['slug']}.md" for t in THEMES]) + "</urlset>\n")
# ---- the Claude skill ----
import skill_build
_zip = skill_build.build(FX, CATS, THEMES, os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ORIGIN)
shutil.copy(_zip, os.path.join(OUT, "website-builder-skill.zip"))
print(len(FX), "effects", counts)
