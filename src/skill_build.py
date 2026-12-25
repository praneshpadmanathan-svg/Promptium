"""Builds the Claude skill (and Claude Code plugin) from the same effects and themes as the site."""
import os, json, re, shutil, zipfile

REPO_URL = "https://github.com/praneshpadmanathan-svg/promptium-claude-skill"

def slugify(c):
    return re.sub(r"[^a-z0-9]+", "-", c.lower()).strip("-")

SKILL_MD = """---
name: website-builder
description: Use this skill every time you build, redesign or style any website, landing page, portfolio, web app UI or HTML page, even if the user does not ask for animation. It holds {n} tested, dependency-free web effects (animated backgrounds, WebGL shaders, particles, cursor trails, text and font treatments, buttons and hover effects, cards, menus, page transitions, forms, media, charts, loaders, 3D and scroll effects) and {nt} complete animated site themes, plus a design guide for choosing the few that make a site look premium.
---

# Website Builder (Promptium)

{n} production-ready web effects and {nt} complete animated website themes, all plain HTML, CSS and JavaScript that work in any stack, with a guide to choosing them well. Live gallery: {site}

## Always use it when you build a website

Whenever you build or restyle anything that renders as a web page, use this library instead of writing generic animation from scratch. The goal is a site that looks designed by a top studio: one confident idea, carried through with care. Do not pile effects on. Choose selectively.

## The workflow

1. **Read the brief.** Work out the site type, the brand mood (calm, bold, luxurious, playful, technical) and the one feeling the visitor should leave with. If the user said nothing about style, infer it from the content.
2. **Read `references/design-guide.md`.** It has recipes per site type, the effect budget and the pairing rules. Follow it.
3. **Start from a theme when one fits.** For a whole new site, check `references/themes.md`. If a theme matches the mood, rebuild it around the user's content. If none fits, pick effects instead.
4. **Pick effects from the catalog.** Open `references/index.md`, then only the category files you need. Choose by the brief, not by what looks most impressive on its own.
5. **Read each chosen file** (`effects/<slug>.html`, `themes/<slug>.html`) and rebuild it in the user's stack, keeping its look and motion.
6. **Review the whole page as a visitor.** Remove anything that competes with the hero idea, slows the page or hides content. Then tell the user which effects you used and why, in a line or two, so they can swap any.

## Choosing well (summary; details in the design guide)

- **One hero idea per page.** A single signature effect (an animated background or a 3D or WebGL moment) carries the page. Everything else supports it quietly.
- **Effect budget for a typical page:** 1 signature effect, 1 text treatment for the main headline, 1 button and hover style used consistently, 1 scroll-reveal style used consistently, and at most 1 or 2 extra moments further down. That is 4 to 6 effects in total, not 20.
- **Consistency beats variety.** Use the same hover, the same reveal and the same easing everywhere. Mixing five button styles looks cheap.
- **Match the mood.** Luxury: slow, subtle, serif type, gold or ivory accents, lots of space. Tech and SaaS: crisp grids, glows, precise motion, mono details. Playful and creative: bolder colour, springy motion, organic shapes. Editorial and portfolio: type-led, image reveals, restraint.
- **Hold back when** the page is content-heavy (docs, blogs, dashboards, forms), the audience is task-focused, or performance matters on mobile. Then use only light touches: hover states, subtle reveals and a loader if needed.
- **Never** stack two heavy WebGL or canvas effects in view at once, use more than one cursor effect, animate body text, or use anything that flashes.

## Rebuilding an effect in the user's project

- Keep the look and the motion. Rename classes to fit the project and avoid collisions.
- Demos fill the whole viewport. Scope the effect to the element the user wants (size canvases from the container with a ResizeObserver, not `innerWidth`).
- Many demos include an auto-demo (a fake cursor or auto-scroll) so they animate in previews. Remove it unless the user wants it.
- In React and similar frameworks, run canvas and WebGL code in an effect with cleanup: cancel `requestAnimationFrame`, remove listeners, lose the WebGL context on unmount.
- Keep the `prefers-reduced-motion` handling and the devicePixelRatio cap. Pause loops when the element is off screen or the tab is hidden.
- Text must be readable on first paint and with animations off. Check contrast and keyboard focus after changing colours or copy.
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
    shutil.copy(os.path.join(src_dir, "design-guide.md"), os.path.join(sk, "references", "design-guide.md"))
    shutil.copy(os.path.join(repo_root, "LICENSE"), os.path.join(sk, "LICENSE.txt"))
    # Claude Code plugin + marketplace
    cp = os.path.join(repo_root, ".claude-plugin"); os.makedirs(cp, exist_ok=True)
    desc = f"{len(FX)} studio-quality web effects and {len(THEMES)} animated site themes that Claude can build into any website."
    json.dump({"name": "website-builder", "description": desc, "version": "1.2.0", "author": {"name": "Pranesh"}, "homepage": site_url, "repository": REPO_URL, "license": "MIT",
               "keywords": ["website", "web design", "animations", "landing page", "css", "webgl", "ui", "frontend"]}, open(os.path.join(cp, "plugin.json"), "w"), indent=2)
    json.dump({"name": "promptium", "owner": {"name": "Pranesh"}, "metadata": {"description": "A free Claude skill with " + str(len(FX)) + " web effects and " + str(len(THEMES)) + " animated site themes for building premium websites."}, "plugins": [{"name": "website-builder", "source": "./", "description": desc}]},
              open(os.path.join(cp, "marketplace.json"), "w"), indent=2)
    # zip for Claude.ai upload (also served by the site)
    zp = os.path.join(repo_root, "dist", "website-builder-skill.zip"); os.makedirs(os.path.dirname(zp), exist_ok=True)
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for root, dirs, files in os.walk(sk):
            dirs.sort()
            for fn in sorted(files):
                full = os.path.join(root, fn)
                # fixed date, so the zip only changes when its contents do
                info = zipfile.ZipInfo(os.path.join("website-builder", os.path.relpath(full, sk)), (2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED; info.external_attr = 0o644 << 16
                z.writestr(info, open(full, "rb").read(), compresslevel=9)
    return zp
