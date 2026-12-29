"""fetch: the carousels whose links wait in intake.md. Rules and options: setup/02_references/fetch-posts.md.

Way A: a clean browser without an account. With --vpn: the same, inside the owner's VPN.
Way B: --vpn --burner NAME: a browser profile that holds only the burner. The owner logs in by hand.
It only reads. It never likes, follows, comments, saves or sends anything."""
import argparse
import io
import json
import os
import random
import re
import time
from pathlib import Path

from admin import notify_text
from common import ROOT, intake, stop
from refs import save

MARK = ROOT / "library/references/_vpn-open"
BURNER = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "carousel-kit" / "burner"
MOST, PAUSE = 15, (20, 45)
WALL = re.compile(r"accounts/login|/challenge|/checkpoint|accounts/suspended")
WARN = re.compile(r"try again later|confirm it.s you|suspicious|we restrict certain activity|please wait a few minutes", re.I)


class Wall(Exception):
    pass


def code_of(link):
    m = re.search(r"instagram\.com/(?:[\w.]+/)?(?:p|reel)/([\w-]+)", link)
    return m[1] if m else None


# ---------- one post ----------

def look(pg):
    if WALL.search(pg.url):
        raise Wall("Instagram asked for a login")
    t = pg.evaluate("document.body ? document.body.innerText.slice(0, 3000) : ''")
    if len(t) < 1500 and WARN.search(t):
        raise Wall("Instagram showed a warning: " + WARN.search(t)[0])
    return t


def post_data(pg, code):
    """The post's own data in the page: slides with address, size and video flag. The page may hold it as text inside text."""
    texts = pg.evaluate("[...document.scripts].map(s => s.textContent).filter(t => /edge_sidecar_to_children|carousel_media|display_url/.test(t))")
    seen, todo = [], []
    for t in texts:
        todo += [t] + [m[1] for m in re.finditer(r'"contextJSON":("(?:[^"\\]|\\.)*")', t)]

    def loads(t):
        t = t.strip()
        try:
            v = json.loads(t)
            return loads(v) if isinstance(v, str) else v
        except ValueError:
            pass
        out, dec = [], json.JSONDecoder()
        for m in re.finditer(r'[\[{]"|"contextJSON":', t):   # data inside a program: read the first pieces that are whole
            i = m.end() if t[m.start()] == '"' else m.start()
            try:
                v, _ = dec.raw_decode(t[i:].lstrip())
                out.append(json.loads(v) if isinstance(v, str) else v)
            except ValueError:
                continue
            if len(out) > 40:
                break
        return out

    def walk(o, depth=0):
        if depth > 60:
            return
        if isinstance(o, str) and "display_url" in o and o.lstrip()[:1] in "{[":
            try:
                o = json.loads(o)
            except ValueError:
                return
        if isinstance(o, dict):
            if code in (o.get("shortcode"), o.get("code")):
                seen.append(o)
            for v in o.values():
                walk(v, depth + 1)
        elif isinstance(o, list):
            for v in o:
                walk(v, depth + 1)
    for t in todo:
        walk(loads(t))
    best = {"slides": [], "account": ""}
    for o in seen:
        kids = [e["node"] for e in (o.get("edge_sidecar_to_children") or {}).get("edges", [])] or o.get("carousel_media") or ([o] if o.get("display_url") or o.get("image_versions2") else [])
        got = []
        for k in kids:
            c = max((k.get("image_versions2") or {}).get("candidates") or [{}], key=lambda x: x.get("width", 0))
            res = max(k.get("display_resources") or [{}], key=lambda x: x.get("config_width", 0))
            dim = k.get("dimensions") or {}
            url = c.get("url") or res.get("src") or k.get("display_url")
            if url:
                got.append({"url": url, "w": dim.get("width") or k.get("original_width") or 0, "h": dim.get("height") or k.get("original_height") or 0,
                            "video": bool(k.get("is_video") or k.get("video_versions"))})
        who = (o.get("owner") or o.get("user") or {}).get("username", "")
        if len(got) > len(best["slides"]):
            best = {"slides": got, "account": who or best["account"]}
    return best


def click_through(pg):
    """The pictures that appear when the arrow is pressed."""
    urls = []

    def grab():
        for u in pg.evaluate("[...document.images].filter(i => i.naturalWidth > 300 && i.getBoundingClientRect().width > 250).map(i => i.src)"):
            if u.split("?")[0] not in [x.split("?")[0] for x in urls]:
                urls.append(u)
    grab()
    for _ in range(20):
        n = pg.locator('button[aria-label="Next"], [aria-label="Next"], .coreSpriteRightChevron')
        if not n.count():
            break
        try:
            n.first.click(timeout=2500)
        except Exception:
            break
        pg.wait_for_timeout(700)
        grab()
    return urls


def load(ctx, slides):
    """(pictures, True if a picture has another shape than the post says: it is cropped)."""
    from PIL import Image
    pics, cropped = [], False
    for s in slides:
        r = ctx.request.get(s["url"], timeout=30000)
        if not r.ok:
            return [], True
        im = Image.open(io.BytesIO(r.body())).convert("RGB")
        if s.get("w") and s.get("h") and abs(im.height / im.width - s["h"] / s["w"]) > .03:
            cropped = True
        pics.append(im)
    return pics, cropped


def one(ctx, link):
    """Embed page, then the arrow, then the post page. Returns pictures, count, account, notes."""
    code, pg, notes = code_of(link), ctx.new_page(), []
    try:
        best = ([], None, "")
        for where, url in (("embed page", f"https://www.instagram.com/p/{code}/embed/captioned/"), ("post page", f"https://www.instagram.com/p/{code}/")):
            pg.goto(url, wait_until="domcontentloaded", timeout=45000)
            pg.wait_for_timeout(3500)
            try:
                look(pg)
            except Wall:
                if best[0]:
                    break
                raise
            d = post_data(pg, code)
            pics, cropped = load(ctx, d["slides"]) if d["slides"] else ([], True)
            count = len(d["slides"]) or None
            if not pics and where == "embed page":
                pics, cropped = load(ctx, [{"url": u} for u in click_through(pg)])
                cropped = cropped or not count
            if pics and not cropped:
                notes += [f"slide {i} is a video, this is its cover picture" for i, s in enumerate(d["slides"], 1) if s["video"]]
                return pics, count, d["account"], [f"from the {where}"] + notes
            if len(pics) > len(best[0]):
                best = (pics, count, d["account"])
        if best[0]:
            return *best, ["the slides may be cropped, or some may be missing: compare with the post"]
        raise RuntimeError("no slides found: the post is private, deleted, or only a video")
    finally:
        pg.close()


# ---------- the VPN ----------

def address(ctx):
    """The public address, IPv4 and IPv6. It stays in memory: never print it, never save it."""
    out = []
    for host in ("api4.ipify.org", "api6.ipify.org"):
        try:
            r = ctx.request.get(f"https://{host}", timeout=8000)
            out.append(r.text().strip() if r.ok else None)
        except Exception:
            out.append(None)
    return out


def differs(now, home):
    """The IPv4 address must be known and new; IPv6 must be new or off."""
    return bool(now[0]) and now[0] != home[0] and (now[1] is None or now[1] != home[1])


def tell(text):
    print(text)
    notify_text(text)


def wait_for(test, minutes, every=5):
    end = time.time() + minutes * 60
    while time.time() < end:
        if test():
            return True
        time.sleep(every)
    return False


def burner_ready(ctx, name):
    """The burner's own browser. If nobody is logged in, the owner does it by hand."""
    pg = ctx.new_page()
    who = lambda: pg.evaluate("""() => { const i=[...document.querySelectorAll('img[alt$="profile picture"]')].map(x=>x.alt.replace(/('s)? profile picture$/,'').trim());
      const a=[...document.querySelectorAll('a[href]')].filter(x=>x.querySelector('img[alt$="profile picture"]')&&x.closest('nav,[role=navigation]')).map(x=>x.getAttribute('href').replace(/\\//g,'')); return [...a,...i].map(x=>x.toLowerCase()) }""")
    signed = lambda: any(c["name"] == "sessionid" for c in ctx.cookies("https://www.instagram.com"))
    pg.goto("https://www.instagram.com/", wait_until="domcontentloaded", timeout=60000)
    pg.wait_for_timeout(3000)
    if not signed():
        tell(f"Log in to the burner {name} in the window that opened. Type the password yourself.")
        if not wait_for(signed, 10, 3):
            raise Wall("nobody logged in to the burner within 10 minutes")
        pg.goto("https://www.instagram.com/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(5000)
    if WALL.search(pg.url):
        raise Wall("Instagram wants the burner to confirm something")
    if name.lower() not in who():
        raise Wall(f"I cannot see that {name} is the account in this window")
    pg.close()


# ---------- the run ----------

def run(p, a, rows):
    proxy = {"server": a.proxy} if a.proxy else None
    home, br, ctx, saved, why, bad = None, None, None, 0, "", []
    if a.vpn:
        b = p.chromium.launch(channel="chromium")
        home = address(b.new_context())
        b.close()
        if not home[0]:
            stop("I cannot read the internet address, so I could not prove that the VPN works. Nothing was opened.")
        MARK.write_text("A VPN fetch is running, or it stopped halfway.\n", encoding="utf-8")
        if not proxy:
            tell("Now turn on your VPN. I wait up to 10 minutes and go on by myself.")
    try:
        if a.vpn:
            b = p.chromium.launch(channel="chromium", proxy=proxy)
            c = b.new_context()
            ok = wait_for(lambda: differs(address(c), home), 0.3 if proxy else 10)
            b.close()
            if not ok:
                raise Wall("the VPN did not change the address")
            print("The VPN works: the address is different.")
        if a.burner:
            BURNER.mkdir(parents=True, exist_ok=True)
            ctx = p.chromium.launch_persistent_context(str(BURNER), channel="chromium", headless=False, proxy=proxy, locale="en-US")
        else:
            br = p.chromium.launch(channel="chromium", proxy=proxy)
            ctx = br.new_context(locale="en-US", viewport={"width": 1100, "height": 1400})
        if a.vpn and not differs(address(ctx), home):
            raise Wall("the VPN is not active in the browser that opens Instagram")
        if a.burner:
            burner_ready(ctx, a.burner)
        for i, r in enumerate(rows):
            if i:
                time.sleep(random.uniform(*PAUSE))
            if a.vpn and not differs(address(ctx), home):
                raise Wall("the VPN dropped")
            print(f"{i + 1}/{len(rows)} {r['Link or file']}")
            try:
                pics, count, who, notes = one(ctx, r["Link or file"])
            except Wall:
                raise
            except Exception as e:
                bad.append(f"{r['Link or file']}: {str(e).splitlines()[0][:140]}")
                fail(r)
                continue
            want = r["Expected"] if r["Expected"].isdigit() else count
            name = f"{who or 'post'}_{code_of(r['Link or file'])}"
            if save(name, pics, r, "B" if a.burner else "A", r["Link or file"], who, want, notes) == "saved":
                saved += 1
            if not want or notes[0].startswith("the slides may"):
                bad.append(f"{r['Link or file']}: ask the owner to compare it with the post")
    except Wall as e:
        why = str(e)
    finally:                                               # the browser closes first, always; then the VPN
        for x in (ctx, br):
            try:
                x and x.close()
            except Exception:
                pass
    if a.vpn and not proxy:
        def back():
            b = p.chromium.launch(channel="chromium")
            try:
                return address(b.new_context())[0] == home[0]
            finally:
                b.close()
        if not back():
            tell("The browser is closed. Now turn off your VPN. Keep your main accounts closed until I say it is off.")
            if not wait_for(back, 10, 8):
                tell("The VPN still looks on. Keep your main accounts closed until it is off.")
                return saved, why or "the VPN was not turned off", bad
    if a.vpn:
        MARK.unlink(missing_ok=True)
    return saved, why, bad


def fail(row):
    from common import save_intake
    rows = intake()
    for r in rows:
        if r["Link or file"] == row["Link or file"]:
            r["Status"] = "failed"
    save_intake(rows)


def main(cmd, argv):
    from playwright.sync_api import sync_playwright
    p = argparse.ArgumentParser(prog="kit fetch")
    p.add_argument("--vpn", action="store_true", help="wait for the owner's VPN and prove that it works")
    p.add_argument("--burner", metavar="NAME", help="way B; needs --vpn")
    p.add_argument("--proxy", help="a VPN that covers only this browser, such as socks5://127.0.0.1:1080")
    a = p.parse_args(argv)
    if a.burner and not a.vpn:
        stop("the burner is used only with --vpn")
    a.burner = a.burner.lstrip("@") if a.burner else None
    if a.proxy and not a.vpn:
        stop("--proxy needs --vpn, so that the address is checked")
    rows = [r for r in intake() if r["Status"] in ("waiting", "failed", "incomplete") and code_of(r["Link or file"])]
    if not rows:
        stop("no Instagram links are waiting in library/references/intake.md")
    more, rows = len(rows) - MOST, rows[:MOST]
    with sync_playwright() as pw:
        saved, why, bad = run(pw, a, rows)
    text = f"Done: saved {saved} of {len(rows)} carousels."
    if a.vpn and not MARK.exists():
        text += " The browser is closed" + ("" if a.proxy else " and the VPN is off") + ". You can open your normal accounts again."
    print("\n".join(["STOPPED: " + why + ". I did not try again. Offer the owner the other ways."] if why else []) + "".join(f"\nLOOK: {b}" for b in bad))
    if more > 0:
        print(f"{more} more links wait. Fetch them another day.")
    tell(text)
    return 0 if saved == len(rows) and not why else 3
