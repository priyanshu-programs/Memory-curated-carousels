"""pick: a small local page where the owner clicks. It saves the choice and ends, so that the agent can go on.

A list looks like {"title", "mode": "one" or "many", "note": true, "save_to": "file.json",
"cards": [{"id", "label", "text", "images": ["path", …]}]}. All paths are inside the kit."""
import argparse
import html
import http.server
import json
import mimetypes
import secrets
import shutil
import threading
import urllib.parse
import webbrowser

from common import IMAGES, ROOT, fm, inside, presets, read_json, rel, set_fm, stop, today, write

MIDDLES = ["text", "list", "step", "picture", "quote"]


def three(d):
    """Hook, middle and ending slide of a preset."""
    s = d / "samples"
    mid = next((s / f"{m}.png" for m in MIDDLES if (s / f"{m}.png").is_file()), None)
    return [rel(p) for p in (s / "hook.png", mid, s / "end.png") if p and p.is_file()]


def cards(found):
    return [{"id": d.name, "label": x.get("name") or d.name, "text": x.get("idea", ""), "images": three(d)} for d, x in found]


def set_preset(job, name):
    set_fm(job / "job.md", preset=name)
    print(f"PICKED {name} for {rel(job)}. Next: write the words, stages/01_words/CONTEXT.md step 4")


def for_presets(job):
    d = inside(job)
    if not (d / "job.md").is_file():
        stop(f"{job} is not a job")
    ready = presets("ready")
    if not ready:
        stop("no preset is ready yet. Finish setup 05 first.")
    if len(ready) == 1:
        return None, lambda _: set_preset(d, ready[0][0].name)
    return ({"title": "Pick a look for this carousel", "mode": "one", "cards": cards(ready)},
            lambda r: set_preset(d, r["picked"][0]))


def for_looks():
    found = [(d, x) for d, x in presets("draft") if three(d)]
    if not found:
        stop("no looks are waiting")

    def done(r):
        for d, _ in found:
            keep, note = d.name in r["picked"], " ".join(r["notes"].get(d.name, "").split())
            set_fm(d / "preset.md", status="kept" if keep else "dropped", **({"owner_note": note} if note else {}))
            print(("KEPT " if keep else "DROPPED ") + d.name + (f" | note: {note}" if note else ""))
        print("Next: setup/05_looks/CONTEXT.md, step " + ("10" if r["picked"] else "9"))
    return {"title": "Which looks do you want to keep?", "mode": "many", "note": True, "cards": cards(found)}, done


def for_assets():
    base = ROOT / "library/assets"
    found = read_json(base / "_candidates/candidates.json")
    if not found:
        stop("library/assets/_candidates/candidates.json is missing or empty")
    for x in found:
        if x.get("use") not in ("post", "study") or not (base / "_candidates" / x["file"]).is_file():
            stop(f"candidate {x.get('file')}: the file is missing, or \"use\" is not post or study")
        if x["use"] == "post" and not (x.get("licence") and x.get("page")):
            stop(f"candidate {x['file']}: \"post\" needs the licence and the page it comes from")

    def done(r):
        index = read_json(base / "index.json", [])
        for i in map(int, r["picked"]):
            x = found[i]
            shutil.copyfile(base / "_candidates" / x["file"], base / x["file"])
            index = [y for y in index if y["file"] != x["file"]] + [{**x, "added": today()}]
        write(base / "index.json", json.dumps(index, indent=1, ensure_ascii=False) + "\n")
        print(f"PICKED {len(r['picked'])} pictures, saved in library/assets/")
    use = {"post": "Can be used in posts", "study": "Only to learn from"}
    return ({"title": "Which pictures fit you?", "mode": "many",
             "cards": [{"id": str(i), "label": use[x["use"]], "text": " · ".join(t for t in (x.get("why"), x.get("author"), x.get("licence")) if t),
                        "images": [rel(base / "_candidates" / x["file"])]} for i, x in enumerate(found)]}, done)


def for_list(path):
    q = read_json(inside(path))
    if not q.get("save_to"):
        stop("the list needs \"save_to\"")
    out = inside(q["save_to"], must=False)

    def done(r):
        write(out, json.dumps({**r, "saved": today()}, indent=1, ensure_ascii=False) + "\n")
        print(f"PICKED {', '.join(r['picked']) or 'nothing'}. Saved in {rel(out)}")
    return q, done


PAGE = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>__TITLE__</title><style>
*{box-sizing:border-box;margin:0}body{background:#1b1b1b;color:#eee;font:16px/1.45 system-ui,sans-serif;padding:32px 32px 120px}
h1{font-size:26px;font-weight:600}.how{color:#aaa;margin:6px 0 28px}
main{display:grid;gap:24px;grid-template-columns:repeat(auto-fill,minmax(min(100%,__MIN__px),1fr))}
article{background:#262626;border:3px solid #262626;border-radius:12px;padding:14px;cursor:pointer}
article:hover,article:focus-visible{border-color:#777;outline:0}article.on{border-color:#fff}
.pics{display:flex;gap:8px}.pics img{flex:1;min-width:0;width:0;border-radius:4px;background:#333;object-fit:contain}
h2{font-size:17px;font-weight:600;margin-top:12px;display:flex;justify-content:space-between;gap:12px}h2 b{font-weight:600;color:#fff;visibility:hidden}.on h2 b{visibility:visible}
p{color:#bbb;margin-top:2px}textarea{width:100%;margin-top:10px;background:#1b1b1b;color:#eee;border:1px solid #555;border-radius:6px;padding:8px;font:inherit}
.bar{position:fixed;left:0;right:0;bottom:0;background:#111;padding:16px 32px;display:flex;gap:20px;align-items:center}
button{background:#fff;color:#111;border:0;border-radius:8px;padding:12px 22px;font:600 16px system-ui;cursor:pointer}#end{font-size:22px;padding:20vh 0;text-align:center}
.bar[hidden]{display:none}</style></head><body><h1>__TITLE__</h1><p class="how">__HOW__</p><main></main><div class="bar" hidden><button>Save</button><span></span></div><script>
const Q=__DATA__,T=__TOKEN__,on=new Set(),main=document.querySelector('main'),bar=document.querySelector('.bar'),many=Q.mode==='many';
const say=()=>{bar.querySelector('span').textContent=on.size+' of '+Q.cards.length+' picked'};
async function save(){const notes={};document.querySelectorAll('textarea').forEach(t=>{if(t.value.trim())notes[t.dataset.id]=t.value.trim()});
 try{const r=await fetch('/save?t='+T,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({picked:[...on],notes})});if(!r.ok)throw 0;
 document.body.innerHTML='<p id="end">Saved. You can close this page and go back to the chat.</p>'}catch(e){alert('Not saved. Go back to the chat and tell the agent.')}}
Q.cards.forEach((c,i)=>{const a=document.createElement('article');a.tabIndex=0;a.dataset.id=c.id;
 const p=document.createElement('div');p.className='pics';(c.images||[]).forEach((_,j)=>{const m=new Image();m.src=`/img/${i}/${j}?t=${T}`;m.alt='';p.append(m)});
 const h=document.createElement('h2'),s=document.createElement('span'),b=document.createElement('b');s.textContent=c.label||c.id;b.textContent='Keep';h.append(s,b);
 const t=document.createElement('p');t.textContent=c.text||'';a.append(p,h,t);
 if(Q.note){const n=document.createElement('textarea');n.placeholder='Anything to change? (optional)';n.rows=1;n.dataset.id=c.id;n.onclick=e=>e.stopPropagation();n.onkeydown=e=>e.stopPropagation();a.append(n)}
 a.onclick=()=>{if(many){on.has(c.id)?on.delete(c.id):on.add(c.id);a.classList.toggle('on');say()}else{on.clear();on.add(c.id);save()}};
 a.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();a.click()}};main.append(a)});
if(many){bar.hidden=false;say();bar.querySelector('button').onclick=save}
</script></body></html>"""


def serve(q, hours, open_page):
    ids = [str(c["id"]) for c in q["cards"]]
    files = [[inside(p) for p in c.get("images", [])] for c in q["cards"]]
    if len(set(ids)) != len(ids) or any(f.suffix.lower() not in IMAGES for x in files for f in x):
        stop("every card needs its own id, and images must be .png, .jpg or .webp")
    q = {**q, "cards": [{**c, "id": str(c["id"])} for c in q["cards"]]}
    token, got = secrets.token_urlsafe(18), {}
    many = q.get("mode") == "many"
    how = "Click the ones you want, then press Save." if many else "Click one. That is all."
    data = json.dumps(q, ensure_ascii=False).replace("<", "\\u003c")
    wide = max((len(f) for f in files), default=1) > 1
    page = (PAGE.replace("__TITLE__", html.escape(q.get("title", "Pick"))).replace("__HOW__", how).replace("__MIN__", "520" if wide else "260")
            .replace("__TOKEN__", json.dumps(token)).replace("__DATA__", data)).encode()

    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def reply(self, code, body=b"", kind="text/plain; charset=utf-8"):
            self.send_response(code)
            for k, v in (("Content-Type", kind), ("Content-Length", str(len(body))), ("Cache-Control", "no-store"), ("Referrer-Policy", "no-referrer")):
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(body)

        def allowed(self):
            u = urllib.parse.urlsplit(self.path)
            t = urllib.parse.parse_qs(u.query).get("t", [""])[0]
            host = self.headers.get("Host", "")
            if host != f"127.0.0.1:{self.server.server_port}" or not secrets.compare_digest(t.encode(), token.encode()):
                self.reply(403, b"not allowed")
                return None
            return u.path

        def do_GET(self):
            path = self.allowed()
            if path is None:
                return
            if path == "/":
                return self.reply(200, page, "text/html; charset=utf-8")
            try:
                _, a, i, j = path.split("/")
                f = files[int(i)][int(j)] if a == "img" and i.isdigit() and j.isdigit() else None
            except (ValueError, IndexError):
                f = None
            if not f:
                return self.reply(404, b"not found")
            self.reply(200, f.read_bytes(), mimetypes.guess_type(f.name)[0] or "image/png")

        def do_POST(self):
            path = self.allowed()
            if path is None:
                return
            try:
                r = json.loads(self.rfile.read(min(int(self.headers.get("Content-Length", 0)), 200_000)))
                picked = [str(x) for x in r["picked"]]
                notes = {str(k): str(v)[:2000] for k, v in r.get("notes", {}).items() if str(k) in ids}
            except (ValueError, KeyError, TypeError, AttributeError):
                return self.reply(400, b"bad request")
            if path != "/save" or not set(picked) <= set(ids) or (not many and len(picked) != 1):
                return self.reply(400, b"bad request")
            got.update(picked=picked, notes=notes)
            self.reply(200, b"saved")
            threading.Thread(target=self.server.shutdown, daemon=True).start()

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    timer = threading.Timer(hours * 3600, srv.shutdown)
    timer.daemon = True
    timer.start()
    url = f"http://127.0.0.1:{srv.server_port}/?t={token}"
    print(f"The page is open, waiting for the owner's click: {url}")
    if open_page:
        webbrowser.open(url)
    srv.serve_forever()
    srv.server_close()
    return got


def main(cmd, argv):
    p = argparse.ArgumentParser(prog="kit pick")
    p.add_argument("list", nargs="?")
    p.add_argument("--presets", metavar="JOB")
    p.add_argument("--looks", action="store_true")
    p.add_argument("--assets", action="store_true")
    p.add_argument("--hours", type=float, default=12)
    p.add_argument("--no-open", action="store_true")
    a = p.parse_args(argv)
    q, done = (for_presets(a.presets) if a.presets else for_looks() if a.looks else for_assets() if a.assets
               else for_list(a.list) if a.list else stop("say what to pick: --presets JOB, --looks, --assets or a list"))
    if q is None:
        return done(None)
    got = serve(q, a.hours, not a.no_open)
    if not got:
        print("NO CLICK: the page was closed after the waiting time. Nothing changed. Run the same command again when the owner is back.")
        return 4
    done(got)
