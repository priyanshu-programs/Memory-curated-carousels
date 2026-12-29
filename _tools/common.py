"""Shared helpers: paths, frontmatter, the copy.md reader."""
import datetime
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMAGES = {".png", ".jpg", ".jpeg", ".webp"}
VIDEOS = {".mp4", ".mov", ".mkv", ".webm", ".avi"}


def stop(msg):
    sys.exit(f"STOP: {msg}")


def today():
    return datetime.date.today().isoformat()


def rel(p):
    p = Path(p)
    try:
        return p.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return p.as_posix()


def inside(path, must=True):
    """A path given by the agent. It must be in the kit; `import` is the only door from outside."""
    p = Path(path)
    p = (p if p.is_absolute() else ROOT / p).resolve()
    if p != ROOT and ROOT not in p.parents:
        stop(f"{path} is outside this folder. Ask the owner, then use: kit import \"{path}\"")
    if must and not p.exists():
        stop(f"{path} does not exist")
    return p


def slug(text, n=40):
    s = re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")
    return (s[:n].rsplit("-", 1)[0] if len(s) > n and "-" in s[:n] else s[:n]) or "untitled"


def read(p):
    return Path(p).read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def write(p, text):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")


def read_json(p, default=None):
    try:
        return json.loads(read(p))
    except FileNotFoundError:
        return default
    except json.JSONDecodeError as e:
        stop(f"{rel(p)} is not valid JSON: {e}")


def fm(p):
    """Frontmatter as a dict of strings, and the body. A missing file gives an empty dict."""
    try:
        t = read(p)
    except FileNotFoundError:
        return {}, ""
    m = re.match(r"---\n(.*?)\n---\n?(.*)", t, re.S)
    if not m:
        return {}, t
    d = {}
    for line in m[1].split("\n"):
        k, sep, v = line.partition(":")
        if sep and re.fullmatch(r"[A-Za-z_][\w-]*", k.strip()):
            d[k.strip()] = v.strip().strip("\"'") if not v.strip().startswith("[") else v.strip()
    return d, m[2]


def set_fm(p, **kw):
    """Change or add frontmatter lines; everything else stays as it is."""
    t = read(p)
    m = re.match(r"---\n(.*?)\n---\n?", t, re.S)
    head, body = (m[1].split("\n"), t[m.end():]) if m else ([], t)
    for k, v in kw.items():
        line = f"{k}: {v}".rstrip()
        for i, old in enumerate(head):
            if old.split(":")[0].strip() == k:
                head[i] = line
                break
        else:
            head.append(line)
    write(p, "---\n" + "\n".join(head) + "\n---\n" + body)


KEY = re.compile(r"^([a-z][a-z0-9_]*):\s?(.*)$")


def parse_copy(path):
    """copy.md or _sample.md -> ([{n, layout, items, key: value}], caption)."""
    slides, caption, cur, last = [], None, None, None
    text = re.sub(r"^---\n.*?\n---\n", "", read(path), flags=re.S)
    for no, line in enumerate(text.split("\n"), 1):
        h = re.match(r"^##\s+(\d+)\s+([a-z][\w-]*)\s*$", line)
        if h:
            cur, last = {"n": int(h[1]), "layout": h[2], "items": []}, None
            slides.append(cur)
            continue
        if re.match(r"^##\s+caption\s*$", line, re.I):
            caption, cur = [], None
            continue
        if line.startswith("## "):
            stop(f"{rel(path)}: \"{line}\" should look like \"## 1 hook\" or \"## caption\"")
        if caption is not None:
            caption.append(line)
            continue
        if cur is None or not line.strip():
            continue
        b = re.match(r"^\s*-\s*(.*)$", line)
        k = KEY.match(line)
        if b:
            if b[1].strip():
                cur["items"].append(b[1].strip())
        elif k:
            last = k[1]
            if last in ("n", "layout", "items", "total", "handle"):
                stop(f"{rel(path)}: slide {cur['n']}: \"{last}\" is a reserved name")
            if last in cur:
                stop(f"{rel(path)}: slide {cur['n']} has \"{last}\" twice")
            cur[last] = k[2].strip()
        elif last:
            cur[last] = (cur[last] + " " + line.strip()).strip()
        else:
            stop(f"{rel(path)}: slide {cur['n']}: cannot read this line: {line.strip()[:60]}")
    if not slides:
        stop(f"{rel(path)} has no slides. A slide starts with a line like \"## 1 hook\".")
    if [s["n"] for s in slides] != list(range(1, len(slides) + 1)):
        stop(f"{rel(path)}: slide numbers must be 1, 2, 3 … in order")
    for s in slides:
        for k in [k for k, v in s.items() if v == ""]:
            del s[k]
    return slides, "\n".join(caption or []).strip()


def words_hash(path):
    """The approved words. Art, alt text and drawing labels are made after the lock, so they do not count."""
    import hashlib
    slides, caption = parse_copy(path)
    keep = [{k: v for k, v in s.items() if k not in ("art", "alt") and not k.startswith("label")} for s in slides]
    return hashlib.sha256(json.dumps([keep, caption], ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]


def plain(s):
    """Text without the marks for emphasis and line breaks."""
    s = s.replace("\\*", "\0").replace("\\|", "\1")
    s = re.sub(r"\s*\|\s*", " ", re.sub(r"\*(.+?)\*", r"\1", s))
    return s.replace("\0", "*").replace("\1", "|")


def presets(status=None):
    """[(folder, frontmatter)], newest name last."""
    base = ROOT / "presets"
    out = [(d, fm(d / "preset.md")[0]) for d in sorted(base.iterdir())
           if d.is_dir() and (d / "preset.md").is_file()] if base.is_dir() else []
    return [x for x in out if status is None or x[1].get("status") == status]


def jobs():
    base = ROOT / "jobs"
    return [(d, fm(d / "job.md")[0]) for d in sorted(base.iterdir())
            if d.is_dir() and (d / "job.md").is_file()] if base.is_dir() else []


INTAKE = ROOT / "library/references/intake.md"
COLS = ["#", "Link or file", "What they like", "Way", "Expected", "Saved", "Status", "Folder"]


def intake():
    """The rows of intake.md as dicts."""
    if not INTAKE.is_file():
        return []
    rows = []
    for line in read(INTAKE).split("\n"):
        if not line.startswith("|"):
            continue
        c = [x.strip().replace("\0", "|") for x in line.replace("\\|", "\0").strip().strip("|").split("|")]
        if c[0] == "#" or all(set(x) <= {"-", ":"} for x in c):
            continue
        r = dict(zip(COLS, c + [""] * (len(COLS) - len(c))))
        if r["Link or file"]:
            rows.append({**r, "Status": r["Status"] or "waiting"})
    return rows


def save_intake(rows):
    head = read(INTAKE).split("| # |")[0] if INTAKE.is_file() else read(ROOT / "_templates/library/intake.md").split("| # |")[0]
    cell = lambda v: str(v).replace("|", "\\|").replace("\n", " ")
    t = "| " + " | ".join(COLS) + " |\n|" + "---|" * len(COLS) + "\n"
    for i, r in enumerate(rows, 1):
        r["#"] = i
        t += "| " + " | ".join(cell(r.get(c, "")) for c in COLS) + " |\n"
    write(INTAKE, head + t)
