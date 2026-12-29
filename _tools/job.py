"""new, ready, lock, export, posted."""
import argparse
import datetime
import json
import shutil

from common import ROOT, fm, inside, jobs, parse_copy, plain, read, read_json, rel, set_fm, slug, stop, today, words_hash, write


def job_dir(path):
    d = inside(path)
    if d.parent != ROOT / "jobs" or not (d / "job.md").is_file():
        stop(f"{path} is not a job. Jobs look like jobs/{today()}_topic")
    return d


def new(argv):
    p = argparse.ArgumentParser(prog="kit new")
    p.add_argument("topic", nargs="*")
    p.add_argument("--look", metavar="LETTER", help="a blank look instead of a carousel")
    a = p.parse_args(argv)
    if a.look:
        return new_look(a.look)
    topic = " ".join(a.topic) or stop("name the topic")
    base = ROOT / "jobs" / f"{today()}_{slug(topic)}"
    d, i = base, 2
    while d.exists():
        d, i = base.with_name(f"{base.name}-{i}"), i + 1
    (d / "art").mkdir(parents=True)
    for f in ("job.md", "input.md", "copy.md"):
        shutil.copyfile(ROOT / "_templates/job" / f, d / f)
    shutil.copyfile(ROOT / "_templates/job/ideas.md", d / "art/ideas.md")
    me, _ = fm(ROOT / "brand/profile.md")
    set_fm(d / "job.md", created=today(), topic=topic, **{k: me.get(k, "") for k in ("purpose", "platform", "audience")})
    print(f"NEW {rel(d)}\nNext: put the owner's text in input.md, then: kit pick --presets {rel(d)}")


def new_look(letter):
    d = ROOT / "presets" / f"{today()}_{slug(letter)}"
    if d.exists():
        stop(f"{rel(d)} already exists")
    (d / "art").mkdir(parents=True)
    (d / "layouts").mkdir()
    for f in ("preset.md", "preset.css", "art-recipe.md"):
        shutil.copyfile(ROOT / "_templates/preset" / f, d / f)
    set_fm(d / "preset.md", made=today())
    if not (ROOT / "presets/_sample.md").exists():
        shutil.copyfile(ROOT / "_templates/preset/_sample.md", ROOT / "presets/_sample.md")
        print("Also made presets/_sample.md: write the sample words there first.")
    print(f"NEW LOOK {rel(d)}")


def ready(argv):
    """The owner approved a complete look and named it."""
    p = argparse.ArgumentParser(prog="kit ready")
    p.add_argument("preset")
    p.add_argument("name")
    a = p.parse_args(argv)
    d = inside(a.preset)
    if d.parent != ROOT / "presets" or not (d / "preset.md").is_file():
        stop(f"{a.preset} is not a look")
    import build
    if any(read_json(d / f, {}).get("inputs") != build.preset_hash(d) for f in ("samples/build.json", "samples/stress/build.json")):
        stop(f"run these two first, and fix what they report: kit build {rel(d)}, then kit build {rel(d)} --stress")
    to = d.with_name(slug(a.name))
    if to != d and to.exists():
        stop(f"there is already a look with the name {a.name}")
    if any(j.get("preset") == d.name for _, j in jobs()):
        to = d                                             # carousels point to this folder: keep its name
    if to != d:
        d.rename(to)
    set_fm(to / "preset.md", name=a.name, status="ready")
    print(f"READY {rel(to)}. Next: stages/01_words/CONTEXT.md")


def lock(argv):
    d = job_dir(argv[0] if argv else stop("name the job"))
    j, _ = fm(d / "job.md")
    if not j.get("preset"):
        stop(f"no preset yet. Run: kit pick --presets {rel(d)}")
    slides, caption = parse_copy(d / "copy.md")
    if not caption:
        stop("copy.md has no caption yet")
    import build
    build.check_words(slides, ROOT / "presets" / j["preset"])
    set_fm(d / "job.md", copy_hash=words_hash(d / "copy.md"), status="slides")
    print(f"LOCKED {len(slides)} slides and the caption. Next: stages/02_slides/CONTEXT.md")


def export(argv):
    d = job_dir(argv[0] if argv else stop("name the job"))
    j, _ = fm(d / "job.md")
    import build
    done = read_json(d / "slides/build.json", {})
    if not done.get("ok") or done.get("inputs") != build.inputs_hash(d, ROOT / "presets" / j.get("preset", "?")):
        stop(f"the slides are not built from the newest files. Run: kit build {rel(d)}")
    slides, caption = parse_copy(d / "copy.md")
    no_alt = [str(s["n"]) for s in slides if not s.get("alt")]
    if no_alt:
        stop("alt text is missing on slide " + ", ".join(no_alt))
    out, name = d / "final", slug(d.name.split("_", 1)[-1])
    out.mkdir(exist_ok=True)
    for old in out.glob("[0-9][0-9]_*.png"):
        old.unlink()
    for s in slides:
        shutil.copyfile(d / f"slides/{s['n']:02d}.png", out / f"{s['n']:02d}_{name}.png")
    credits = done.get("credits", [])
    write(out / "caption.txt", caption + ("\n\n" + "\n".join(credits) if credits else "") + "\n")
    write(out / "alt-text.txt", "\n".join(f"{s['n']}. {plain(s['alt'])}" for s in slides) + "\n")
    ideas = [x for x in read(d / "art/ideas.md").split("\n") if x.startswith("- ")] if (d / "art/ideas.md").is_file() else []
    used = ROOT / "library/used-ideas.md"
    t = read(used) if used.is_file() else read(ROOT / "_templates/library/used-ideas.md")
    if ideas and f"## {d.name}\n" not in t:
        write(used, t.rstrip("\n") + f"\n\n## {d.name}\n" + "\n".join(ideas) + "\n")
    if j.get("status") != "posted":
        set_fm(d / "job.md", status="ready")
    print(f"EXPORTED {len(slides)} slides, caption.txt and alt-text.txt:\n{out}")


def posted(argv):
    p = argparse.ArgumentParser(prog="kit posted")
    p.add_argument("job")
    p.add_argument("--platform", required=True)
    p.add_argument("--date", default=today())
    p.add_argument("--link", default="")
    a = p.parse_args(argv)
    d = job_dir(a.job)
    try:
        datetime.date.fromisoformat(a.date)
    except ValueError:
        stop("write the date as YYYY-MM-DD")
    j, _ = fm(d / "job.md")
    if j.get("status") not in ("ready", "posted"):
        stop("this job is not exported yet")
    posts = [x for x in json.loads(j.get("posts") or "[]") if (x["platform"], x["date"]) != (a.platform, a.date)]
    posts.append({"platform": a.platform, "date": a.date, "link": a.link})
    set_fm(d / "job.md", status="posted", posts=json.dumps(posts, ensure_ascii=False))
    print(f"SAVED {rel(d)}: {a.platform}, {a.date}")


def main(cmd, argv):
    return {"new": new, "ready": ready, "lock": lock, "export": export, "posted": posted}[cmd](argv)
