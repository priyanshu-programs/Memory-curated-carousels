"""measure: numbers and ruler copies of a reference, a blank breakdown, and --verify for the finished one."""
import argparse
import json
import re

from common import IMAGES, ROOT, inside, intake, read, rel, stop, write

TAGS = {"measured", "seen", "guess", "opinion"}


def checklist():
    t = read(ROOT / "setup/03_breakdown/checklist.md")
    return [m[1].strip() for m in re.finditer(r"^\| ([^|]+) \|", t, re.M) if m[1].strip() not in ("Row", "---")]


def slides_of(d):
    f = sorted(x for x in d.iterdir() if re.fullmatch(r"\d\d\.\w+", x.name) and x.suffix.lower() in IMAGES)
    return f or stop(f"{rel(d)} has no slides")


def runs(mask, gap):
    import numpy as np
    r = np.flatnonzero(mask)
    return [(int(b[0]), int(b[-1])) for b in np.split(r, np.flatnonzero(np.diff(r) > gap) + 1)] if len(r) else []


def one(path):
    """Sizes are percent of the slide width."""
    import numpy as np
    from PIL import Image
    im = Image.open(path).convert("RGB")
    W, H = im.size
    a = np.asarray(im, float)
    pal = im.resize((200, round(200 * H / W))).quantize(8, method=Image.Quantize.MEDIANCUT)
    total, table = pal.width * pal.height, pal.getpalette()
    colours = [{"hex": "#%02x%02x%02x" % tuple(table[i * 3:i * 3 + 3]), "share": round(100 * n / total, 1)} for n, i in sorted(pal.getcolors(), reverse=True)]
    rim = np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3), a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)])
    back = np.median(rim, 0)
    flat = float(np.abs(rim - back).max(1).mean()) < 6
    ink = np.abs(a - back).max(2) > 28
    pct = lambda v: round(100 * v / W, 1)
    out = {"file": path.name, "size": [W, H], "ratio": round(H / W, 3), "background": "#%02x%02x%02x" % tuple(int(x) for x in back), "reliable": flat, "colours": colours}
    if ink.any():
        ys, xs = np.flatnonzero(ink.any(1)), np.flatnonzero(ink.any(0))
        out["margins"] = {"left": pct(xs[0]), "right": pct(W - 1 - xs[-1]), "top": pct(ys[0]), "bottom": pct(H - 1 - ys[-1])}
        out["ink_share"] = round(100 * float(ink.mean()), 1)
        bands = [(y0, y1) for y0, y1 in runs(ink.mean(1) > .002, max(H // 300, 2)) if y1 - y0 > H * .006]
        out["bands"] = []
        for i, (y0, y1) in enumerate(bands[:40]):
            x = np.flatnonzero(ink[y0:y1 + 1].any(0))
            out["bands"].append({"top": pct(y0), "height": pct(y1 - y0 + 1), "left": pct(x[0]), "right": pct(W - 1 - x[-1]),
                                 "gap_to_next": pct(bands[i + 1][0] - y1) if i + 1 < len(bands) else None})
    return out


def ruler(path, out):
    """A copy with lines at every 10 percent of the width, numbered, so that positions can be read."""
    from PIL import Image, ImageDraw, ImageFont
    im = Image.open(path).convert("RGB")
    w = 1000
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    pad = 46
    c = Image.new("RGB", (w + pad, im.height + pad), "#ffffff")
    c.paste(im, (pad, pad))
    d, f = ImageDraw.Draw(c, "RGBA"), ImageFont.load_default(20)
    for p in range(0, 101, 5):
        x = pad + p * w / 100
        d.line([x, 0 if p % 10 == 0 else pad - 12, x, c.height if p % 10 == 0 else pad], fill=(255, 0, 90, 130), width=1)
        if p % 10 == 0 and p < 100:
            d.text((x + 3, 6), str(p), font=f, fill=(200, 0, 70, 255))
    for p in range(0, int(im.height * 100 / w) + 1, 5):
        y = pad + p * w / 100
        d.line([0 if p % 10 == 0 else pad - 12, y, c.width if p % 10 == 0 else pad, y], fill=(255, 0, 90, 130), width=1)
        if p % 10 == 0:
            d.text((3, y + 2), str(p), font=f, fill=(200, 0, 70, 255))
    c.save(out)


def verify(d, f, n):
    if not f.is_file():
        stop(f"{rel(f)} does not exist. Run the command without --verify first.")
    t, bad = read(f), []
    part = lambda name: re.split(r"^## ", t.split(f"## {name}\n", 1)[1], maxsplit=1, flags=re.M)[0] if f"## {name}\n" in t else ""
    cells = lambda text: [[c.strip() for c in x.strip().strip("|").split("|")] for x in text.split("\n") if x.startswith("|") and not set(x) <= set("|- :")]
    got = {r[0]: r for r in cells(part("Slide map"))[1:]}
    bad += [f"slide map: slide {i} is not described" for i in range(1, n + 1) if len(got.get(str(i), [])) < 3 or not all(got[str(i)][1:3])]
    rows = {r[0]: r for r in cells(part("Details"))[1:]}
    for name in checklist():
        r = rows.get(name, [])
        if len(r) < 3 or not r[1]:
            bad.append(f"\"{name}\" is empty")
        elif not re.split(r"[ ,/]+", r[-1].lower())[0] in TAGS:
            bad.append(f"\"{name}\" needs a tag: measured, seen, guess or opinion")
    bad += [f"\"{x}\" is empty" for x in ("Take", "Adapt", "Leave") if not part(x).strip()]
    if bad:
        stop(f"{rel(f)} is not finished\n  " + "\n  ".join(bad))
    print(f"VERIFIED {rel(f)}")


def main(cmd, argv):
    p = argparse.ArgumentParser(prog="kit measure")
    p.add_argument("folder")
    p.add_argument("--verify", action="store_true")
    a = p.parse_args(argv)
    d = inside(a.folder)
    if d.parent != ROOT / "library/references":
        stop("give one folder of library/references")
    s, f = slides_of(d), ROOT / "library/breakdowns" / f"{d.name}.md"
    if a.verify:
        return verify(d, f, len(s))
    data = [one(x) for x in s]
    write(d / "_measure.json", json.dumps({"unit": "percent of the slide width", "slides": data}, separators=(",", ":")).replace('{"file"', '\n{"file"'))
    (d / "_ruler").mkdir(exist_ok=True)
    for x in s:
        ruler(x, d / "_ruler" / f"{x.stem}.png")
    if not f.exists():
        likes = next((r["What they like"] for r in intake() if r["Folder"] == d.name), "") or "not said"
        t = read(ROOT / "_templates/breakdown.md").replace("{{ref}}", d.name).replace("{{likes}}", likes)
        t = t.replace("{{map}}", "\n".join(f"| {i} | | |" for i in range(1, len(s) + 1))).replace("{{rows}}", "\n".join(f"| {x} | | |" for x in checklist()))
        write(f, t)
    weak = [x["file"] for x in data if not x["reliable"]]
    print(f"MEASURED {len(s)} slides.\nNumbers: {rel(d)}/_measure.json\nLook at: {rel(d)}/sheet.png, then {rel(d)}/_ruler/\nFill in: {rel(f)}")
    if weak:
        print(f"The background is not flat on {', '.join(weak)}: do not trust margins and bands there. Read the ruler and tag it \"seen\".")
