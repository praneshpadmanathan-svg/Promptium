"""Checks every community effect and says in plain words what to fix.

    python3 src/check.py                      check them all
    python3 src/check.py community/x.html     check one
"""
import glob, importlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import community

CATS = ["Backgrounds", "Shaders", "Particles", "Cursor & Trails", "Text", "Fonts", "Buttons & Hover", "Cards",
        "Navigation & Menus", "Page Transitions", "Forms & Inputs", "Image & Media", "Charts & Data", "Loaders", "3D", "Scroll"]
MAX_BYTES = 20000
HOSTS = {"fonts.googleapis.com", "fonts.gstatic.com", "www.w3.org"}
BANNED = [
    (r"<script[^>]*\ssrc\s*=", "loads an outside script; keep all code in the file"),
    (r"<(iframe|object|embed|base|form[^>]*\saction)\b", "uses an iframe, object, embed, base or a form that submits somewhere"),
    (r"\bfetch\s*\(|XMLHttpRequest|WebSocket|EventSource|sendBeacon", "makes network requests"),
    (r"\bimport\s*\(|^\s*import\s.+\sfrom\s", "imports a module"),
    (r"\beval\s*\(|new\s+Function\b", "runs code from text (eval)"),
    (r"document\.cookie|localStorage|sessionStorage|indexedDB", "reads or saves data in the visitor's browser"),
    (r"window\.(top|parent|opener)\b|\blocation\s*(\.href)?\s*=[^=]", "leaves or controls the page around it"),
    (r"navigator\.(geolocation|mediaDevices|clipboard)", "asks for location, camera, microphone or clipboard"),
]


def library():
    import fx1
    for p in glob.glob(os.path.join(HERE, "fx*.py")):
        importlib.import_module(os.path.basename(p)[:-3])
    return fx1.FX


def problems(path, f):
    code, out = f["code"], []
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", f["slug"]):
        out.append("slug must be lowercase words joined by hyphens")
    if os.path.basename(path) != f["slug"] + ".html":
        out.append(f'file name must match the slug: community/{f["slug"]}.html')
    if f["cat"] not in CATS:
        out.append(f'category "{f["cat"]}" must be one of: {", ".join(CATS)}')
    if not 30 <= len(f["summary"]) <= 250:
        out.append(f'summary is {len(f["summary"])} characters; use 30 to 250')
    if re.search(r"[<>]", " ".join([f["name"], f["summary"], *f["tags"], *(x for p in f["params"] for x in p)])):
        out.append("no < or > in the name, summary, tags or params")
    if not 2 <= len(f["tags"]) <= 6:
        out.append("use 2 to 6 tags")
    if not re.fullmatch(r"[A-Za-z0-9]+(-[A-Za-z0-9]+)*", f["author"]):
        out.append("author must be your GitHub username")
    size = len(code.encode())
    if size > MAX_BYTES:
        out.append(f"the code is {size:,} bytes; keep it under {MAX_BYTES:,}")
    if "your-effect" in code:
        out.append('rename the leftover "your-effect" class from the template')
    out += ["it " + why for pat, why in BANNED if re.search(pat, code, re.I | re.M)]
    for url in sorted(set(re.findall(r"""(?:(?:https?:)|(?<=["'(=]))//[a-z0-9-]+(?:\.[a-z0-9-]+)+[^\s"'`)<]*""", code, re.I))):
        if re.split(r"[/?#:%\\]", url.split("//", 1)[1])[0].lower() not in HOSTS:
            out.append(f"it points to an outside address: {url[:80]}")
    if re.search(r"requestAnimationFrame|@keyframes|setInterval|\btransition\s*:", code) and "prefers-reduced-motion" not in code:
        out.append("it moves but does not handle prefers-reduced-motion")
    if "devicePixelRatio" in code and not re.search(r"Math\.min\([^)]*devicePixelRatio", code):
        out.append("cap the pixel ratio: Math.min(devicePixelRatio, 2)")
    return out


def main(args):
    paths = args or community.files()
    lib = library()
    slugs = {f["slug"]: "the library" for f in lib}
    names = {f["name"].lower(): "the library" for f in lib}
    mine = {os.path.abspath(p) for p in paths}
    for p in community.files():
        if os.path.abspath(p) not in mine:
            try:
                o = community.parse(p)
            except ValueError:
                continue
            slugs[o["slug"]] = names[o["name"].lower()] = "community/" + os.path.basename(p)
    bad = 0
    for p in paths:
        try:
            f = community.parse(p)
            found = problems(p, f)
            if f["slug"] in slugs:
                found.append(f'the slug "{f["slug"]}" is already used in {slugs[f["slug"]]}')
            if f["name"].lower() in names:
                found.append(f'the name "{f["name"]}" is already used in {names[f["name"].lower()]}')
            slugs[f["slug"]] = names[f["name"].lower()] = "community/" + os.path.basename(p)
        except (ValueError, OSError) as e:
            found = [str(e)]
        print(("FIX   " if found else "OK    ") + os.path.relpath(p))
        for x in found:
            print("      - " + x)
        bad += bool(found)
    print(f"\n{len(paths) - bad} of {len(paths)} community effects pass." if paths else "No community effects yet.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
