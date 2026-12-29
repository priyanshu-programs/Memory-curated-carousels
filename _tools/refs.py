"""take-in: screen recordings and screenshots. Also the one way every reference is saved (fetch uses it too)."""
import argparse
import re
import shutil
import subprocess

from common import IMAGES, ROOT, VIDEOS, intake, inside, rel, save_intake, slug, stop, today, write

BASE = ROOT / "library/references"
RATIOS = {"4:5": 5 / 4, "3:4": 4 / 3, "1:1": 1.0}


def natural(p):
    return [int(x) if x.isdigit() else x.lower() for x in re.split(r"(\d+)", p.name)]


def save(name, pics, row, way, link="", account="", expected=None, notes=()):
    """Slides in order, one sheet, source.md, and the row in intake.md."""
    from build import make_sheet
    d = BASE / f"{today()}_{slug(name, 60)}"
    if row.get("Folder"):
        d = BASE / row["Folder"]
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    for i, im in enumerate(pics, 1):
        im.convert("RGB").save(d / f"{i:02d}.png")
    make_sheet([p.convert("RGB") for p in pics], d / "sheet.png")
    want = int(expected) if str(expected or "").isdigit() else None
    status = "saved" if want in (None, len(pics)) else "incomplete"
    write(d / "source.md", f"# {d.name}\n\n- Link or file: {link or row.get('Link or file', '')}\n- Account: {account or 'not known'}\n- Taken in: {today()}, way {way}\n"
          f"- What the owner likes: {row.get('What they like') or 'not said'}\n- Slides: {len(pics)}" + (f" of {want}" if want else "") + "\n" + "".join(f"- Note: {n}\n" for n in notes))
    rows = intake()
    mine = next((r for r in rows if r["Link or file"] == row.get("Link or file")), None)
    if mine is None:
        mine = {"Link or file": row.get("Link or file") or name, "What they like": row.get("What they like", "")}
        rows.append(mine)
    mine.update(Way=way, Expected=want or "", Saved=len(pics), Status=status, Folder=d.name)
    save_intake(rows)
    print(f"{status.upper()} {rel(d)}: {len(pics)} slides" + (f", expected {want}" if want else ""))
    return status


# ---------- recordings ----------

def ffmpeg():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def frames_small(video, fps, w=120):
    """Small grey frames of the whole recording."""
    import numpy as np
    info = subprocess.run([ffmpeg(), "-i", str(video)], capture_output=True, text=True, errors="replace").stderr
    m = re.search(r"Video:.*?(\d{2,5})x(\d{2,5})", info) or stop(f"{rel(video)} is not a video I can read")
    W, H = int(m[1]), int(m[2])
    if re.search(r"rotation of -?90|rotate\s*:\s*(90|270)", info):
        W, H = H, W
    h = round(H * w / W / 2) * 2
    raw = subprocess.run([ffmpeg(), "-v", "error", "-i", str(video), "-vf", f"fps={fps},scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype("int16")


def change(a, b):
    """How much the most different part of two frames differs. A mean would miss a small change of words."""
    import numpy as np
    d = np.abs(a - b)
    h, w = d.shape[0] // 8 * 8, d.shape[1] // 8 * 8
    return float(d[:h, :w].reshape(h // 8, 8, w // 8, 8).mean((1, 3)).max())


def still_moments(video):
    """Times, in seconds, in the middle of each moment where the picture stands still."""
    fps = 10
    f = frames_small(video, fps)
    if len(f) < 5:
        stop("the recording is too short")
    f = f[:, int(f.shape[1] * .05):]                       # the clock and the battery at the top do not count
    runs, start = [], 0
    for i in range(1, len(f) + 1):
        if i == len(f) or change(f[i - 1], f[i]) > 6:
            if i - start >= 4:
                runs.append((start, i - 1))
            start = i
    out = []
    for a, b in runs:
        mid = (a + b) // 2
        if out and change(f[out[-1][0]], f[mid]) <= 8:     # the same slide again: keep the longer moment
            if b - a > out[-1][1]:
                out[-1] = (mid, b - a)
            continue
        out.append((mid, b - a))
    return [m / fps for m, _ in out]


def grab(video, times):
    """Full-size frames. Of three frames near each time, the sharpest one."""
    import io
    import numpy as np
    from PIL import Image
    pics = []
    for t in times:
        best = None
        for dt in (0, -.1, .1):
            raw = subprocess.run([ffmpeg(), "-v", "error", "-ss", f"{max(t + dt, 0):.2f}", "-i", str(video), "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True).stdout
            if not raw:
                continue
            im = Image.open(io.BytesIO(raw)).convert("RGB")
            g = np.asarray(im.convert("L"), float)
            sharp = np.abs(np.diff(g, axis=0)).mean() + np.abs(np.diff(g, axis=1)).mean()
            if best is None or sharp > best[0] * 1.02:
                best = (sharp, im)
        if best:
            pics.append(best[1])
    return pics


# ---------- crop ----------

def find_box(pics):
    """The slide inside a phone screen: full width, between two edges that never move. None if it is not sure."""
    import numpy as np
    W, H = pics[0].size
    if any(p.size != (W, H) for p in pics):
        return None
    if any(abs(H / W - r) < .02 for r in RATIOS.values()):
        return (0, 0, W, H)
    if len(pics) < 3:
        return None
    a = np.stack([np.asarray(p, float) for p in pics])
    moving = (a.std(0).max(2) > 6).mean(1)                 # share of each row that changes from slide to slide
    moving[:int(H * .06)] = 0
    busy = moving > .08                                    # words in the app and the page dots are thinner than this
    if not busy.any():
        return None
    # strength of a full-width horizontal edge, as a mean over the pictures
    edge = np.median(np.abs(np.diff(a, axis=1)).max(3), axis=2).mean(0)
    edge = np.concatenate([[0], edge])                     # edge[y] is the line between row y-1 and row y
    found = []
    for r in RATIOS.values():
        h = round(W * r)
        for y in range(int(H * .03), H - h - int(H * .02)):
            for hh in (h - 1, h, h + 1):
                s = min(edge[y], edge[y + hh])
                if s >= 4 and busy[y:y + hh].sum() >= .97 * busy.sum():
                    found.append((float(s), y, hh))
    if not found:
        return None
    s, y, h = max(found)
    return (0, y, W, y + h)


def proposal(pics):
    from PIL import ImageDraw
    W, H = pics[0].size
    im = pics[min(1, len(pics) - 1)].copy()
    d, h = ImageDraw.Draw(im), W * 5 / 4
    y = max((H - h) / 2.4, 0)
    d.rectangle([2, y, W - 3, min(y + h, H - 3)], outline="#ff0000", width=max(W // 150, 3))
    f = BASE / "_incoming/_crop-check.png"
    f.parent.mkdir(parents=True, exist_ok=True)
    im.save(f)
    return f, f"0,{int(y)},{W},{int(min(h, H))}"


def numbers(text, what, n=None):
    if not text:
        return None
    try:
        v = [int(x) for x in text.split(",")]
    except ValueError:
        stop(f"write {what} as numbers with commas")
    return v if n is None or len(v) == n else stop(f"{what} needs {n} numbers")


def take_in(argv):
    from PIL import Image, ImageOps
    p = argparse.ArgumentParser(prog="kit take-in")
    p.add_argument("path", help="a recording, or a folder with pictures or with one folder per post")
    p.add_argument("--counts", help="slides in each post, in order: 10,9")
    p.add_argument("--names", help="a short name for each post, in order: name-topic,name-topic")
    p.add_argument("--links", help="numbers of the rows in intake.md that these posts belong to: 1,2")
    p.add_argument("--crop", help="x,y,width,height")
    p.add_argument("--drop", help="pictures to leave out, by number on the check sheet: 3,4")
    a = p.parse_args(argv)
    src, counts, crop, drop = inside(a.path), numbers(a.counts, "--counts"), numbers(a.crop, "--crop", 4), numbers(a.drop, "--drop") or []
    way, groups = "D", []
    if src.is_file() and src.suffix.lower() in VIDEOS:
        way = "C"
        if not counts:
            stop("ask the owner how many slides each post has, then add --counts 10,9")
        groups = [(src.stem, grab(src, still_moments(src)))]
    elif src.is_dir():
        load = lambda d: [ImageOps.exif_transpose(Image.open(f)).convert("RGB") for f in sorted((x for x in d.iterdir() if x.suffix.lower() in IMAGES and not x.name.startswith("_")), key=natural)]
        subs = [d for d in sorted(src.iterdir(), key=natural) if d.is_dir() and load(d)]
        groups = [(d.name, load(d)) for d in subs] or [(src.name if src.name != "_incoming" else "post", load(src))]
    else:
        stop("give a video, or a folder with pictures")
    if not groups[0][1]:
        stop(f"no pictures found in {a.path}")
    if len(groups) == 1:                                   # one pile: divide it by the counts
        name, pics = groups[0]
        pics = [x for i, x in enumerate(pics, 1) if i not in drop]
        if counts and sum(counts) != len(pics):
            from build import make_sheet
            f = BASE / "_incoming/_check.png"
            make_sheet(pics, f, width=240, cols=8)
            stop(f"I found {len(pics)} different pictures, but the owner counted {sum(counts)}. Nothing was saved. Look at {rel(f)}, numbered from the top left. "
                 "Extra ones: run again with --drop. Missing ones: ask the owner to record or screenshot them again.")
        counts = counts or [len(pics)]
        cut, groups = 0, []
        for i, n in enumerate(counts, 1):
            groups.append((name if len(counts) == 1 else f"{name}-{i}", pics[cut:cut + n]))
            cut += n
    elif counts and len(counts) != len(groups):
        stop(f"there are {len(groups)} folders, but {len(counts)} counts")
    names, links = a.names.split(",") if a.names else None, numbers(a.links, "--links")
    for what, v in (("--names", names), ("--links", links)):
        if v and len(v) != len(groups):
            stop(f"there are {len(groups)} posts, but {len(v)} in {what}")
    rows = intake()
    if links and not all(1 <= n <= len(rows) for n in links):
        stop(f"intake.md has rows 1 to {len(rows)}")
    ready = []
    for name, pics in groups:                              # all crops first, so that nothing is saved halfway
        box = (crop[0], crop[1], crop[0] + crop[2], crop[1] + crop[3]) if crop else find_box(pics)
        if box is None:
            box = find_box([x for _, g in groups for x in g])
        if box is None:
            f, guess = proposal(pics)
            stop(f"I am not sure where the slide is in \"{name}\". Nothing was saved. Look at {rel(f)}, read the right box, and run again with --crop, for example --crop {guess}")
        ready.append([x.crop(box) for x in pics])
    result = []
    for i, ((name, _), pics) in enumerate(zip(groups, ready)):
        row = rows[links[i] - 1] if links else {"Link or file": f"{rel(src)}#{i + 1}" if len(groups) > 1 else rel(src)}
        result.append(save(names[i] if names else name, pics, row, way, expected=(counts[i] if counts else None)))
    return 0 if all(r == "saved" for r in result) else 3


def main(cmd, argv):
    return take_in(argv)
