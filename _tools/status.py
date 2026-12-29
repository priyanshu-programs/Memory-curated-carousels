"""status: read the disk and name the next step."""
import json

from admin import missing
from common import ROOT, fm, intake, jobs, presets, read, today


def setup_steps():
    prof, _ = fm(ROOT / "brand/profile.md")
    yield "01 brand", prof.get("status") == "approved", "setup/01_brand/CONTEXT.md", ""
    head, _ = fm(ROOT / "library/references/intake.md")
    rows = intake()
    left = [r for r in rows if r["Status"] not in ("saved", "accepted", "dropped")]
    kept = [r for r in rows if r["Status"] in ("saved", "accepted")]
    yield ("02 references", bool(head.get("confirmed") and kept and not left), "setup/02_references/CONTEXT.md",
           f"{len(kept)} saved, {len(left)} open" if rows else "")
    pr = [fm(ROOT / f"library/principles/{n}.md")[0] for n in ("layout", "drawing")]
    yield "03 breakdown", all(x.get("status") == "approved" for x in pr), "setup/03_breakdown/CONTEXT.md", ""
    note = ROOT / "library/assets/README.md"
    skipped = note.is_file() and read(note).startswith("skipped:")
    yield ("04 assets", skipped or (ROOT / "library/assets/index.json").is_file(), "setup/04_assets/CONTEXT.md",
           "skipped" if skipped else "")
    ready, drafts, kept = presets("ready"), presets("draft"), presets("kept")
    built = [d for d, _ in drafts if (d / "samples/sheet.png").is_file()]
    info = ", ".join(x for x in (f"{len(ready)} ready" if ready else "", f"{len(kept)} kept, not finished" if kept else "",
                                 f"{len(built)} looks waiting for the owner's pick (kit pick --looks)" if built else "") if x)
    yield "05 looks", bool(ready), "setup/05_looks/CONTEXT.md", info


def main(cmd, argv):
    js = jobs()
    if "--all" in argv:
        if not js:
            print("No carousels yet.")
        for d, j in js:
            posts = json.loads(j.get("posts") or "[]")
            where = "; ".join(f"{p['platform']} {p['date']} {p['link']}".strip() for p in posts) or (f"planned {j['planned']}" if j.get("planned") else "not posted")
            print(f"{d.name} | {j.get('status')} | {j.get('topic')} | {j.get('purpose') or 'no purpose written'} | preset {j.get('preset') or '-'} | {where}")
        return 0
    nxt, m = None, missing()
    if (ROOT / "library/references/_vpn-open").is_file():
        print("WARNING: the last VPN fetch did not finish cleanly. Close the burner's browser, turn off the VPN, check that the "
              "main accounts stay closed until then, and delete library/references/_vpn-open.")
    if m:
        print("[ ] installed: " + ", ".join(m[:3]) + (" …" if len(m) > 3 else "") + " missing")
        nxt = "setup is not started: read setup/01_brand/CONTEXT.md (it starts with the install)"
    for name, ok, path, info in setup_steps():
        print(f"[{'x' if ok else ' '}] {name}" + (f": {info}" if info else ""))
        if not ok and not nxt:
            nxt = f"{name}: read {path}"
    last = fm(ROOT / "library/principles/drawing.md")[0].get("updated")
    since = [1 for d, j in js if j.get("status") == "posted" and last and d.name[:10] >= last]
    if len(since) >= 8:
        print(f"Note: {len(since)} carousels since the drawings were last refreshed ({last}). Offer a refresh once.")
    step = {"words": "stages/01_words/CONTEXT.md", "slides": "stages/02_slides/CONTEXT.md", "ready": "stages/03_post/CONTEXT.md"}
    for d, j in js:
        s = j.get("status")
        if s in ("words", "slides"):
            print(f"Open job: jobs/{d.name}, stage {s}")
            nxt = nxt or f"finish jobs/{d.name}: read {step[s]}"
        elif s == "ready":
            late = j.get("planned") and j["planned"] <= today()
            print(f"Ready to post: jobs/{d.name}" + (f". It was planned for {j['planned']}: ask once if it was posted" if late else ""))
    print("NEXT: " + (nxt or "ready for a new carousel: read stages/01_words/CONTEXT.md"))
