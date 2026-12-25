"""Loads community effects: one self-contained file per effect in community/<slug>.html.

Each file starts with an HTML comment holding its details (see community/_template.html).
Files whose name starts with "_" are ignored.
"""
import glob, os, re

DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "community")
HEAD = re.compile(r"\A\s*<!--\n(.*?)\n-->\n?(.*)\Z", re.S)
FIELDS = ("slug", "name", "category", "summary", "tags", "author")


def files():
    return [p for p in sorted(glob.glob(os.path.join(DIR, "*.html"))) if not os.path.basename(p).startswith("_")]


def parse(path):
    """Returns an effect dict, or raises ValueError saying what to fix."""
    with open(path, encoding="utf-8") as fh:
        m = HEAD.match(fh.read().replace("\r\n", "\n"))
    if not m:
        raise ValueError("start the file with the <!-- ... --> details block from community/_template.html")
    meta, params, in_params = {}, [], False
    for line in m.group(1).split("\n"):
        if not line.strip():
            continue
        key, sep, val = line.strip().partition(": ")
        if line.strip() == "params:":
            in_params = True
        elif not sep:
            raise ValueError(f'could not read this line, expected "key: value": {line.strip()}')
        elif in_params and line[0] in " \t":
            params.append((key.strip(), val.strip()))
        elif key in FIELDS:
            in_params = False
            meta[key] = val.strip()
        else:
            raise ValueError(f'unknown field "{key}" (use {", ".join(FIELDS)} and params)')
    missing = [k for k in FIELDS if not meta.get(k)] + ([] if params else ["params"])
    if missing:
        raise ValueError("missing: " + ", ".join(missing))
    return dict(slug=meta["slug"], name=meta["name"], cat=meta["category"], summary=meta["summary"],
                tags=[t.strip() for t in meta["tags"].split(",") if t.strip()], params=params,
                code=m.group(2).strip() + "\n", author=meta["author"].lstrip("@"))


def load(FX):
    for path in files():
        try:
            FX.append(parse(path))
        except ValueError as e:
            raise SystemExit(f"community/{os.path.basename(path)}: {e}")
