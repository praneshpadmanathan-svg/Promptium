"""Builds the Claude skill (and Claude Code plugin) from the same effects and themes as the site."""
import os, json, re, shutil, zipfile

REPO_URL = "https://github.com/praneshpadmanathan-svg/claude-website-builder"

def slugify(c):
    return re.sub(r"[^a-z0-9]+", "-", c.lower()).strip("-")

SKILL_MD = """---
name: website-builder
description: Build premium, animated websites. Use when the user asks to build or redesign a website, landing page, portfolio or web app UI, or to add animations, backgrounds, WebGL shaders, particles, cursor trails, text effects, fonts, buttons and hover effects, cards, menus, page transitions, forms, media galleries, charts, loaders, 3D or scroll effects. Contains {n} ready, dependency-free effects and {nt} complete animated site themes with full source code.
---

# Website Builder

A library of {n} production-ready web effects and {nt} complete animated website themes. Every file is plain HTML, CSS and JavaScript with no dependencies, so it works in any stack. Browse them live at {site}.

## When to use this

- The user wants a new site, landing page or portfolio that looks premium: start from a **theme**.
- The user wants a specific visual effect (an animated background, a hover effect, a loader, a scroll animation): pick an **effect**.
- The user says a site looks plain or generic: suggest two or three effects that fit its style, then add the one they pick.

## How to use it

1. Find candidates. Open `references/index.md` to see the categories, then open the one category file that fits (for example `references/buttons-hover.md`). Each line gives the effect's file, name, one-line description and tags. For whole sites, open `references/themes.md`.
2. Read the effect or theme file itself: `effects/<slug>.html` or `themes/<slug>.html`. It is a complete working demo.
3. Rebuild it in the user's stack (plain HTML, React, Next.js, Vue, Svelte, Astro, Tailwind):
   - Keep the look and the motion. Rename classes to fit the project and avoid collisions.
   - Demos fill the whole viewport. Scope the effect to the element the user wants (size canvases from the container with a ResizeObserver, not `innerWidth`).
   - Many demos include an auto-demo (a fake cursor or auto-scroll) so they animate in previews. Remove it unless the user wants it.
   - In React and similar frameworks, run canvas and WebGL code in an effect with cleanup: cancel `requestAnimationFrame`, remove listeners, lose the WebGL context on unmount.
   - Keep the `prefers-reduced-motion` handling and the devicePixelRatio cap.
4. For a theme, replace the fictional brand, copy and sections with the user's own content, but keep the structure, spacing, type scale and animations.
5. Check contrast and keyboard focus after changing colours or copy.

## Quality rules

- Prefer one strong signature effect per page over many competing ones.
- Pause animation loops when off screen or when the tab is hidden.
- Never let motion block content: text must be readable on first paint and with animations off.
- Fonts used by the Fonts effects are Google Fonts under the SIL Open Font License; self-host them for production if the user wants.

## License

MIT. Free for personal and commercial use. Source and updates: {repo}
"""

def build(FX, CATS, THEMES, src_dir, repo_root, site_url):
    sk = os.path.join(repo_root, "skills", "website-builder")
    if os.path.exists(sk): shutil.rmtree(sk)
    for d in ("references", "effects", "themes"): os.makedirs(os.path.join(sk, d))
    open(os.path.join(sk, "SKILL.md"), "w").write(SKILL_MD.format(n=len(FX), nt=len(THEMES), site=site_url, repo=REPO_URL))
    idx = ["# Effect categories", "", "Open the file for the category you need. Each line: `effects/<slug>.html` · name · what it does · tags.", ""]
    for c in CATS:
        items = [f for f in FX if f["cat"] == c]
        if not items: continue
        fn = slugify(c) + ".md"
        idx.append(f"- [{c}]({fn}): {len(items)} effects")
        lines = [f"# {c} ({len(items)} effects)", ""]
        for f in items:
            lines.append(f"- `effects/{f['slug']}.html` · **{f['name']}** · {f['summary']} · _{', '.join(f['tags'])}_")
            open(os.path.join(sk, "effects", f["slug"] + ".html"), "w").write(f["code"])
        open(os.path.join(sk, "references", fn), "w").write("\n".join(lines) + "\n")
    idx += ["", f"Whole animated sites: [themes.md](themes.md) ({len(THEMES)} themes).", ""]
    open(os.path.join(sk, "references", "index.md"), "w").write("\n".join(idx))
    tl = [f"# Themes ({len(THEMES)} complete animated sites)", "", "Each is a full one-page site in `themes/<slug>.html`.", ""]
    for t in THEMES:
        shutil.copy(os.path.join(src_dir, "themes", t["slug"] + ".html"), os.path.join(sk, "themes", t["slug"] + ".html"))
        tl.append(f"- `themes/{t['slug']}.html` · **{t['name']}** ({t['kind']}) · {t['summary']} Animations: {'; '.join(t['animations'])}. Sections: {', '.join(t['sections'])}.")
    open(os.path.join(sk, "references", "themes.md"), "w").write("\n".join(tl) + "\n")
    shutil.copy(os.path.join(repo_root, "LICENSE"), os.path.join(sk, "LICENSE.txt"))
    # Claude Code plugin + marketplace
    cp = os.path.join(repo_root, ".claude-plugin"); os.makedirs(cp, exist_ok=True)
    desc = f"{len(FX)} premium web effects and {len(THEMES)} animated site themes that Claude can build into any website."
    json.dump({"name": "website-builder", "description": desc, "version": "1.0.0", "author": {"name": "Pranesh"}, "homepage": site_url, "repository": REPO_URL, "license": "MIT",
               "keywords": ["website", "web design", "animations", "landing page", "css", "webgl", "ui", "frontend"]}, open(os.path.join(cp, "plugin.json"), "w"), indent=2)
    json.dump({"name": "claude-website-builder", "owner": {"name": "Pranesh"}, "metadata": {"description": "A free Claude skill with " + str(len(FX)) + " web effects and " + str(len(THEMES)) + " animated site themes for building premium websites."}, "plugins": [{"name": "website-builder", "source": "./", "description": desc}]},
              open(os.path.join(cp, "marketplace.json"), "w"), indent=2)
    # zip for Claude.ai upload (also served by the site)
    zp = os.path.join(repo_root, "dist", "website-builder-skill.zip"); os.makedirs(os.path.dirname(zp), exist_ok=True)
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for root, _, files in os.walk(sk):
            for fn in sorted(files):
                full = os.path.join(root, fn); z.write(full, os.path.join("website-builder", os.path.relpath(full, sk)))
    return zp
