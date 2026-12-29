"""build: copy.md + preset -> checked slides.

A job goes to jobs/<job>/slides/. A preset builds its sample words (presets/_sample.md, the layouts it has) to samples/.
--stress fills a preset's layouts with very short and very long words. The style is the preset's; this file has none."""
import argparse
import hashlib
import html
import io
import json
import re
import shutil

from common import IMAGES, ROOT, fm, inside, parse_copy, plain, read, read_json, rel, set_fm, stop, words_hash, write

SAFE, MIN_TYPE, BIG = 60, 28, 66
AUTO = {"n", "total", "handle"}
FREE = {"n", "layout", "alt"}
LONG = ("people often notice small changes when the work is clear and simple so every single word here should still fit inside "
        "the space that this layout promised to hold without touching anything else on the slide ") * 6
SECTION = re.compile(r"\{\{#([a-z][a-z0-9_]*)\}\}(.*?)\{\{/\1\}\}", re.S)
VAR = re.compile(r"\{\{([a-z][a-z0-9_]*|\.)\}\}")


# ---------- the preset ----------

def layout_html(preset, name):
    f = preset / "layouts" / f"{name}.html"
    if not f.is_file():
        have = ", ".join(sorted(x.stem for x in (preset / "layouts").glob("*.html"))) or "none"
        stop(f"preset {preset.name} has no layout \"{name}\". It has: {have}")
    return read(f)


def slots(t):
    """(keys a slide must have, all keys the layout can show, {key: most characters})."""
    opt = {m[1] for m in SECTION.finditer(t)}
    inner = set(VAR.findall(t))
    needed = set(VAR.findall(SECTION.sub("", t))) - AUTO - {"."}
    limits = {m[1]: int(m[2]) for m in re.finditer(r'data-slot="([^"]+)"[^>]*?data-max="(\d+)"', t)}
    return needed, (opt | inner) - AUTO - {"."}, limits


def art_labels(path):
    return set(re.findall(r"\{\{(label\d+)\}\}", read(path))) if path and path.suffix == ".svg" and path.is_file() else set()


def check_words(slides, preset, art_root=None, words_only=True):
    """Does every key have a slot, every needed slot a key, and does the text keep to the limits?"""
    bad = []
    for s in slides:
        needed, known, limits = slots(layout_html(preset, s["layout"]))
        art = art_root / s["art"] if art_root and s.get("art") else None
        have = {k for k in s if k not in FREE and s[k]}
        name = f"slide {s['n']} ({s['layout']})"
        for k in sorted(have - known - art_labels(art)):
            if not (words_only and k.startswith("label")):
                bad.append(f"{name}: this layout has no place for \"{k}\"")
        for k in sorted(needed - have):
            if not (words_only and (k == "art" or k.startswith("label"))):
                bad.append(f"{name}: \"{k}\" is missing")
        for k, v in s.items():
            top = limits.get(k)
            if k in FREE or k == "art" or not v:
                continue
            for x in (v if k == "items" else [v]):
                if top and len(plain(x)) > top:
                    bad.append(f"{name}: \"{k}\" has {len(plain(x))} characters, the limit is {top}: {plain(x)[:50]}")
    if bad:
        stop("the words do not fit this preset\n  " + "\n  ".join(bad))


def tokens_css():
    t = read_json(ROOT / "brand/tokens.json") or stop("brand/tokens.json is missing. Finish setup 01 first.")
    c, f = t.get("colors", {}), t.get("fonts", {})
    if not {"background", "text"} <= set(c) or not f:
        stop("brand/tokens.json needs colors.background, colors.text and at least one font. See _templates/brand/README.md")
    faces, var, known = "", [f"--color-{k}:{v}" for k, v in c.items()], {}
    for role, x in f.items():
        var.append(f"--font-{role}:'{x['family']}'")
        for y in x.get("files", []):
            p = ROOT / y["file"]
            if not p.is_file():
                stop(f"font file is missing: {y['file']}. Run: kit import --font \"{x['family']}:{y['weight']}\"")
            style = y.get("style", "normal")
            key = (x["family"], str(y["weight"]), style)
            if key not in known:
                known[key] = 1
                faces += f"@font-face{{font-family:'{key[0]}';font-weight:{key[1]};font-style:{style};src:url('{p.as_uri()}')}}\n"
    return faces + ":root{" + ";".join(var) + "}\n", t.get("handle", "")


def local_urls(text, base, what):
    """url(...) and src="..." become full addresses of files in the kit."""
    def one(u):
        if u.startswith(("data:", "#", "file:")):
            return u
        if re.match(r"(https?:)?//", u):
            stop(f"{what} uses something from the internet: {u[:80]}. Save it in the preset folder.")
        p = (base / u).resolve()
        if not p.is_file() or ROOT not in p.parents:
            stop(f"{what}: file not found: {u}")
        return p.as_uri()
    text = re.sub(r"@import\b[^;]*;", lambda m: stop(f"{what} uses @import. Put all style in preset.css."), text)
    text = re.sub(r"url\(\s*(['\"]?)(.+?)\1\s*\)", lambda m: f"url('{one(m[2])}')", text)
    return re.sub(r"(\s(?:src|href)=\")([^\"{]+)(\")", lambda m: m[1] + one(m[2]) + m[3], text)


# ---------- one slide ----------

def marks(s):
    s = html.escape(s.replace("\\*", "\0").replace("\\|", "\1"), quote=False)
    s = re.sub(r"\s*\|\s*", "<br>", re.sub(r"\*(.+?)\*", r"<em>\1</em>", s))
    return s.replace("\0", "*").replace("\1", "|")


def art_html(path, s, uid):
    if not path.is_file():
        stop(f"slide {s['n']}: art not found: {rel(path)}")
    if path.suffix.lower() in IMAGES:
        return f'<img src="{path.as_uri()}" alt="">'
    if path.suffix.lower() != ".svg":
        stop(f"slide {s['n']}: art must be .svg, .png, .jpg or .webp: {rel(path)}")
    t = read(path)
    t = t[t.find("<svg"):]
    if "viewBox" not in t[:t.find(">")]:
        stop(f"{rel(path)} has no viewBox")
    t = re.sub(r"<script.*?</script>|\son\w+=\"[^\"]*\"", "", t, flags=re.S)
    ids = set(re.findall(r'\sid="([^"]+)"', t))
    for i in ids:                                          # every slide is on one page, so the ids must differ
        e = re.escape(i)
        t = re.sub(rf'(\sid="){e}"', rf'\g<1>{uid}{i}"', t)
        t = re.sub(rf'url\(["\']?#{e}["\']?\)', f"url(#{uid}{i})", t)
        t = re.sub(rf'(href="#){e}"', rf'\g<1>{uid}{i}"', t)
    t = re.sub(r"<style>(.*?)</style>", lambda m: "<style>" + re.sub(r"(^|\})\s*([^{}@]+)\{", lambda r: r[1] + ",".join(f".{uid} {x.strip()}" for x in r[2].split(",")) + "{", m[1]) + "</style>", t, flags=re.S)
    for k in re.findall(r"\{\{(label\d+)\}\}", t):
        if not s.get(k):
            stop(f"slide {s['n']}: the drawing needs \"{k}:\" in the words")
        t = t.replace("{{" + k + "}}", html.escape(plain(s[k])))
    return local_urls(t, path.parent, rel(path))


def slide_html(s, preset, art_root, total, handle):
    t, uid = layout_html(preset, s["layout"]), f"s{s['n']}-"
    if "data-slot" not in t:
        stop(f"layout {s['layout']} does not mark its parts with data-slot")
    t = local_urls(t, preset / "layouts", f"layout {s['layout']}")
    val = {k: marks(v) for k, v in s.items() if isinstance(v, str) and k not in FREE}
    if s.get("art"):
        val["art"] = art_html((art_root / s["art"]).resolve(), s, uid)
    val.update(n=str(s["n"]), total=str(total), handle=html.escape(handle))

    def section(m):
        if m[1] == "items":
            return "".join(m[2].replace("{{.}}", marks(x)).replace("{{i}}", str(i)) for i, x in enumerate(s["items"], 1))
        return m[2] if val.get(m[1]) else ""
    t = SECTION.sub(section, t)
    t = VAR.sub(lambda m: val.get(m[1], ""), t)
    return f'<section class="slide {s["layout"]} {uid}" id="slide{s["n"]}">{t}</section>'


# ---------- the checks ----------

SCAN = """([safe,minType]) => { const out=[];
const seen=e=>{for(let x=e;x&&x.nodeType===1;x=x.parentElement){const c=getComputedStyle(x);if(c.display==='none'||c.visibility==='hidden'||+c.opacity===0)return false}return true};
document.querySelectorAll('.slide').forEach(sl=>{ const o=sl.getBoundingClientRect(), bad=[], texts=[], boxes=[];
 const name=e=>{const p=e.closest('[data-slot]');return p?p.dataset.slot:e.tagName.toLowerCase()};
 const w=document.createTreeWalker(sl,NodeFilter.SHOW_TEXT);
 while(w.nextNode()){ const n=w.currentNode, e=n.parentElement; if(!n.textContent.trim()||e.closest('style,title,desc,defs')||!seen(e)) continue;
  const c=getComputedStyle(e), r=document.createRange(); r.selectNodeContents(n);
  let k=1; if(e.getScreenCTM&&e.closest('svg')){const m=e.getScreenCTM(); if(m) k=Math.hypot(m.a,m.b)}
  else {for(let x=e;x&&x!==sl;x=x.parentElement){const t=getComputedStyle(x).transform; if(t&&t!=='none'){const m=new DOMMatrix(t);k*=Math.hypot(m.a,m.b)}}}
  const size=parseFloat(c.fontSize)*k, svg=!!e.closest('svg');
  if(!e.closest('[data-slot]')) bad.push('words outside a data-slot: '+n.textContent.trim().slice(0,40));
  if(size<minType-.5) bad.push(name(e)+': type is '+Math.round(size)+' px, the smallest is '+minType+': '+n.textContent.trim().slice(0,40));
  const fam=c.fontFamily.split(',')[0].replace(/["']/g,'').trim();
  const ok=[...document.fonts].some(f=>{const a=f.weight.split(' ').map(Number);return f.family.replace(/["']/g,'')===fam&&f.status==='loaded'&&+c.fontWeight>=a[0]&&+c.fontWeight<=(a[1]||a[0])});
  if(!ok) bad.push(name(e)+': font '+fam+' in weight '+c.fontWeight+' is not in tokens.json or did not load');
  if(c.fontStyle!=='normal'&&![...document.fonts].some(f=>f.family.replace(/["']/g,'')===fam&&f.style===c.fontStyle)) bad.push(name(e)+': font '+fam+' has no '+c.fontStyle);
  for(const q of r.getClientRects()){ if(q.width<1||q.height<1) continue;
   let h=svg?q.height:Math.min(q.height,size*1.15), y=q.top+(q.height-h)/2;
   if(q.left<o.left+safe-1||q.right>o.right-safe+1||y<o.top+safe-1-size*.2||y+h>o.bottom-safe+1+size*.2) bad.push(name(e)+': words are closer than '+safe+' px to the edge: '+n.textContent.trim().slice(0,40));
   for(let x=e;x&&x!==sl.parentElement;x=x.parentElement){const s=getComputedStyle(x); if(!/hidden|clip/.test(s.overflow+s.overflowX+s.overflowY)) continue; const b=x.getBoundingClientRect();
    if(q.left<b.left-1||q.right>b.right+1||y<b.top-2||y+h>b.bottom+2){bad.push(name(e)+': words are cut off: '+n.textContent.trim().slice(0,40));break}}
   const f=svg?c.fill:(c.webkitTextFillColor||c.color);
   texts.push({slot:name(e),x:q.left-o.left,y:y-o.top,w:q.width,h,size,color:f,say:n.textContent.trim().slice(0,30)});
   boxes.push({s:e.closest('[data-slot]'),l:q.left,t:y+h*.08,r:q.right,b:y+h*.92}) } }
 sl.querySelectorAll('[data-slot] svg,[data-slot] img').forEach(e=>{const s=e.closest('[data-slot]'); if(!seen(e)) return; const b=e.getBoundingClientRect(); boxes.push({s,l:b.left,t:b.top,r:b.right,b:b.bottom})});
 const hit=new Set(); boxes.forEach((a,i)=>boxes.slice(i+1).forEach(b=>{ if(!a.s||!b.s||a.s===b.s||a.s.contains(b.s)||b.s.contains(a.s)) return;
  if(a.s.dataset.overlap==='ok'||b.s.dataset.overlap==='ok') return;
  if(a.l<b.r-1&&b.l<a.r-1&&a.t<b.b-1&&b.t<a.b-1) hit.add([a.s.dataset.slot,b.s.dataset.slot].sort().join(' and '))}));
 hit.forEach(h=>bad.push(h+' touch each other'));
 sl.querySelectorAll('img').forEach(i=>{if(!i.naturalWidth) bad.push('picture did not load: '+i.src.split('/').pop())});
 out.push({id:sl.id,w:Math.round(o.width),h:Math.round(o.height),bad:[...new Set(bad)],texts}) });
return out }"""
HIDE = ".slide *{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important;text-decoration-color:transparent!important}.slide svg text,.slide svg tspan{fill:transparent!important;stroke:transparent!important}"


def lum(a):
    import numpy as np
    a = np.asarray(a, float) / 255
    a = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
    return a @ np.array([.2126, .7152, .0722])


def color(s):
    """'rgb(1, 2, 3)', 'rgba(…)' or 'color(srgb …)' -> ((r, g, b), alpha); None if it is not one colour."""
    n = [float(x) for x in re.findall(r"-?[\d.]+(?:e-?\d+)?", s.split("(", 1)[-1])] if s else []
    if s and s.startswith("rgb") and len(n) >= 3:
        return n[:3], n[3] if len(n) > 3 else 1
    if s and s.startswith("color(srgb") and len(n) >= 3:
        return [x * 255 for x in n[-4:-1]] if len(n) > 3 and "/" in s else [x * 255 for x in n[:3]], n[-1] if "/" in s else 1
    return None


def contrast(info, back):
    import numpy as np
    bad = []
    for t in info["texts"]:
        c = color(t["color"])
        x, y = max(int(t["x"]), 0), max(int(t["y"]), 0)
        px = np.asarray(back)[y:int(t["y"] + t["h"]) + 1, x:int(t["x"] + t["w"]) + 1].reshape(-1, 3)
        if not len(px):
            continue
        if c is None or c[1] == 0:
            bad.append(f"{t['slot']}: the colour of the words cannot be checked, use one plain colour: {t['say']}")
            continue
        fg = np.array(c[0]) * c[1] + px * (1 - c[1])
        a, b = lum(fg), lum(px)
        r = (np.maximum(a, b) + .05) / (np.minimum(a, b) + .05)
        low, need = float(np.percentile(r, 10)), 3 if t["size"] >= BIG else 4.5
        if low < need:
            bad.append(f"{t['slot']}: contrast is {low:.1f} to 1, it needs {need}: {t['say']}")
    return list(dict.fromkeys(bad))


def glyphs(cdp, sel):
    """Signs that the brand's font does not have fall back to a system font. Find them."""
    doc = cdp.send("DOM.getDocument", {"depth": 0})["root"]["nodeId"]
    bad = []
    for nid in cdp.send("DOM.querySelectorAll", {"nodeId": doc, "selector": sel + " [data-slot]"})["nodeIds"]:
        for f in cdp.send("CSS.getPlatformFontsForNode", {"nodeId": nid})["fonts"]:
            if not f.get("isCustomFont"):
                bad.append(f"{f['glyphCount']} sign(s) are not in the brand's font; the computer used {f['familyName']}")
    return list(dict.fromkeys(bad))


def render(slides, preset, art_root, out, size, stem=lambda s: f"{s['n']:02d}", sheet=True):
    """Make the page, take one picture per slide, run the checks. Returns the list of problems."""
    from PIL import Image
    from playwright.sync_api import sync_playwright
    W, H = size
    head, handle = tokens_css()
    css = local_urls(read(preset / "preset.css"), preset, "preset.css")
    page = ("<!DOCTYPE html><html><head><meta charset=\"utf-8\"><style>*{box-sizing:border-box;margin:0;padding:0;font-synthesis:none}"
            f"html{{-webkit-font-smoothing:antialiased}}.slide{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}\n"
            f"{head}{css}</style></head><body>" + "\n".join(slide_html(s, preset, art_root, len(slides), handle) for s in slides) + "</body></html>")
    out.mkdir(parents=True, exist_ok=True)
    f = out / "_page.html"
    write(f, page)
    problems, pics = [], []
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chromium")
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto(f.as_uri(), wait_until="load")
        pg.evaluate("Promise.all([...document.fonts].map(f=>f.load().catch(()=>0))).then(()=>document.fonts.ready).then(()=>1)")
        info = pg.evaluate(SCAN, [SAFE, MIN_TYPE])
        cdp = pg.context.new_cdp_session(pg)
        cdp.send("DOM.enable")
        cdp.send("CSS.enable")
        shot = lambda s: Image.open(io.BytesIO(pg.locator(f"#slide{s['n']}").screenshot(animations="disabled"))).convert("RGB")
        for s, i in zip(slides, info):
            im = shot(s)
            i["bad"] += glyphs(cdp, f"#slide{s['n']}")
            if im.size != (W, H):
                i["bad"].append(f"the slide is {im.size[0]} x {im.size[1]}, not {W} x {H}")
            im.save(out / f"{stem(s)}.png", optimize=True)
            pics.append(im)
        pg.add_style_tag(content=HIDE)
        for s, i in zip(slides, info):
            i["bad"] += contrast(i, shot(s))
            problems += [f"slide {s['n']} ({s['layout']}): {x}" for x in i["bad"]]
        b.close()
    if sheet:
        make_sheet(pics, out / "sheet.png")
    return problems


def make_sheet(pics, path, width=432, cols=5):
    from PIL import Image
    g, cols = 24, min(cols, len(pics))
    small = [p.resize((width, round(p.height * width / p.width)), Image.LANCZOS) for p in pics]
    h = max(x.height for x in small)
    sh = Image.new("RGB", (cols * (width + g) + g, -(-len(small) // cols) * (h + g) + g), "#808080")
    for i, x in enumerate(small):
        sh.paste(x, (g + i % cols * (width + g), g + i // cols * (h + g)))
    sh.save(path)


# ---------- jobs, presets, stress ----------

def size_of(preset):
    m = re.fullmatch(r"(\d{3,4})\s*[x×]\s*(\d{3,4})", fm(preset / "preset.md")[0].get("size", ""))
    return (int(m[1]), int(m[2])) if m else stop(f"{rel(preset)}/preset.md needs a size, such as 1080x1350")


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def shelf_check(paths):
    """No reference and no study picture in a slide. Returns the credits that must be printed."""
    ref = {sha(p) for p in (ROOT / "library/references").rglob("*") if p.suffix.lower() in IMAGES and p.is_file()}
    index = read_json(ROOT / "library/assets/index.json", [])
    shelf = {sha(ROOT / "library/assets" / x["file"]): x for x in index if (ROOT / "library/assets" / x["file"]).is_file()}
    credits = []
    for p in sorted(set(paths)):
        if p.suffix.lower() not in IMAGES or not p.is_file():
            continue
        h = sha(p)
        if h in ref:
            stop(f"{rel(p)} is one of the references. References are only to learn from.")
        x = shelf.get(h)
        if x and x.get("use") != "post":
            stop(f"{rel(p)} is for study only ({x.get('page', 'no page saved')}). Make new art, or use a free picture.")
        if x and x.get("credit"):
            credits.append(x["credit"])
    return list(dict.fromkeys(credits))


def used_files(slides, preset, art_root):
    out = [(art_root / s["art"]).resolve() for s in slides if s.get("art")]
    texts = [(preset, read(preset / "preset.css"))] + [(preset / "layouts", layout_html(preset, s["layout"])) for s in slides]
    texts += [(p.parent, read(p)) for p in out if p.suffix == ".svg" and p.is_file()]
    for base, t in texts:
        for u in re.findall(r"url\(\s*['\"]?([^'\")#]+)|\s(?:src|href)=\"([^\"#{]+)\"", t):
            u = u[0] or u[1]
            if not u.startswith("data:"):
                out.append((base / u).resolve())
    return out


def inputs_hash(d, preset):
    """Changes when the words, the art, the preset or the brand change after a build."""
    h = hashlib.sha256()
    files = [d / "copy.md", ROOT / "brand/tokens.json", preset / "preset.css", preset / "preset.md"]
    files += sorted((preset / "layouts").glob("*.html")) + sorted(p for p in (d / "art").rglob("*") if p.suffix.lower() in IMAGES | {".svg"})
    for p in files:
        if p.is_file():
            h.update(p.name.encode() + p.read_bytes())
    return h.hexdigest()[:20]


def preset_hash(d):
    """Changes when the look or the brand changes. `kit ready` compares it with the last full build."""
    h = hashlib.sha256(fm(d / "preset.md")[0].get("size", "").encode())
    for p in [ROOT / "brand/tokens.json", d / "preset.css"] + sorted((d / "layouts").glob("*.html")) + sorted(x for x in (d / "art").rglob("*") if x.is_file() and x.suffix != ".md"):
        if p.is_file():
            h.update(p.name.encode() + p.read_bytes())
    return h.hexdigest()[:20]


def passed(d, out):
    write(out / "build.json", json.dumps({"inputs": preset_hash(d)}))


def report(problems, where):
    if problems:
        stop(f"{len(problems)} problem(s). The pictures are in {where}\n  " + "\n  ".join(problems))


def build_job(d):
    j, _ = fm(d / "job.md")
    preset = ROOT / "presets" / (j.get("preset") or "?")
    if not (preset / "preset.md").is_file():
        stop(f"no preset yet. Run: kit pick --presets {rel(d)}")
    if fm(preset / "preset.md")[0].get("status") != "ready":
        stop(f"preset {preset.name} is not ready")
    if not j.get("copy_hash"):
        stop(f"the words are not approved yet. After the owner's yes: kit lock {rel(d)}")
    if j["copy_hash"] != words_hash(d / "copy.md"):
        stop(f"the words changed after the owner approved them. Show the change, then: kit lock {rel(d)}")
    slides, _ = parse_copy(d / "copy.md")
    check_words(slides, preset, d, words_only=False)
    credits = shelf_check(used_files(slides, preset, d))
    out = d / "slides"
    for old in out.glob("*.png"):
        old.unlink()
    problems = render(slides, preset, d, out, size_of(preset))
    write(out / "build.json", json.dumps({"ok": not problems, "inputs": inputs_hash(d, preset), "credits": credits}, indent=1, ensure_ascii=False))
    report(problems, rel(out))
    print(f"BUILT {len(slides)} slides, all checks passed. Look at {rel(out / 'sheet.png')}")


def build_preset(d, stress=False, only=None):
    have = {p.stem for p in (d / "layouts").glob("*.html")}
    src = ROOT / "presets/_sample.md"
    if not have:
        stop(f"{rel(d)} has no layouts yet")
    if stress:
        return build_stress(d, sorted(have if not only else {only}))
    if not src.is_file():
        stop("presets/_sample.md is missing. Copy _templates/preset/_sample.md and fill it with the owner's words.")
    slides = [s for s in parse_copy(src)[0] if s["layout"] in have and (not only or s["layout"] == only)]
    if not slides:
        stop("no sample words for " + ", ".join(sorted(have)))
    for i, s in enumerate(slides, 1):                      # this look's own art; layouts without a place for it go without
        s["n"], known = i, slots(layout_html(d, s["layout"]))[1]
        found = [p for p in (d / "art").glob(f"{s['layout']}.*") if p.suffix.lower() in IMAGES | {".svg"}]
        s.pop("art", None)
        if "art" in known and found:
            s["art"] = f"art/{found[0].name}"
        wanted = art_labels(d / s["art"]) if s.get("art") else set()
        for k in [k for k in s if k.startswith("label") and k not in wanted | known]:
            del s[k]
        own = read_json(d / "art/labels.json", {}).get(s["layout"], {})
        s.update({k: v for k, v in own.items() if k in wanted | known})
    check_words(slides, d, d, words_only=False)
    shelf_check(used_files(slides, d, d))
    out = d / "samples"
    problems = render(slides, d, d, out, size_of(d), stem=lambda s: s["layout"], sheet=not only)
    (out / "build.json").unlink(missing_ok=True)
    report(problems, rel(out))
    if not only:
        passed(d, out)
    print(f"BUILT {len(slides)} sample slides, all checks passed. Look at {rel(out / 'sheet.png')}")


def fill(n):
    t = LONG[:max(n, 1)]
    t = t if len(t) < 12 or LONG[len(t)] == " " else t.rsplit(" ", 1)[0]
    return t.strip()[:1].upper() + t.strip()[1:]


def build_stress(d, layouts):
    slides = []
    for name in layouts:
        needed, known, limits = slots(layout_html(d, name))
        for k in sorted((needed | known) - {"art", "items"}):
            if k not in limits and not k.startswith("label"):
                stop(f"layout {name}: slot \"{k}\" has no data-max")
        art = [p for p in (d / "art").glob(f"{name}.*") if p.suffix.lower() in IMAGES | {".svg"}]
        lab = read_json(d / "art/labels.json", {}).get(name, {})
        for long in (False, True):
            s = {"n": len(slides) + 1, "layout": name, "items": []}
            for k in (known if long else needed) - {"art", "items"}:
                s[k] = fill(limits.get(k, 12)) if long else "Yes"
            if "items" in known:
                s["items"] = [fill(limits.get("items", 40))] * 4 if long else ["Yes"] * 2
            if "art" in known and art:
                s["art"] = f"art/{art[0].name}"
                s.update({k: lab.get(k, "Word") for k in art_labels(art[0])})
            slides.append(s)
    out = d / "samples/stress"
    if out.exists():
        shutil.rmtree(out)
    report(render(slides, d, d, out, size_of(d), stem=lambda s: f"{s['n']:02d}_{s['layout']}"), rel(out))
    if set(layouts) == {p.stem for p in (d / "layouts").glob("*.html")}:
        passed(d, out)
    print(f"STRESS TEST PASSED for {', '.join(layouts)}. Look at {rel(out / 'sheet.png')}")


def main(cmd, argv):
    p = argparse.ArgumentParser(prog="kit build")
    p.add_argument("folder")
    p.add_argument("--stress", action="store_true")
    p.add_argument("--only", help="one layout of a preset")
    a = p.parse_args(argv)
    d = inside(a.folder)
    if d.parent == ROOT / "jobs" and (d / "job.md").is_file():
        return build_job(d)
    if d.parent == ROOT / "presets" and (d / "preset.md").is_file():
        return build_preset(d, a.stress, a.only)
    stop(f"{a.folder} is not a job or a preset")
