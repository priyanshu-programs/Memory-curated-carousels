"""install, import, notify, pack."""
import argparse
import os
import re
import shutil
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

from common import IMAGES, ROOT, VIDEOS, inside, read, rel, slug, stop, today, write

VENV = ROOT / ".venv"
PY = VENV / "Scripts" / "python.exe"
PACKAGES = ["playwright", "pillow", "numpy", "imageio-ffmpeg"]
BLANKS = {"_templates/brand/profile.md": "brand/profile.md", "_templates/brand/voice.md": "brand/voice.md",
          "_templates/brand/tokens.json": "brand/tokens.json", "_templates/library/intake.md": "library/references/intake.md",
          "_templates/library/used-ideas.md": "library/used-ideas.md",
          "_templates/library/layout.md": "library/principles/layout.md",
          "_templates/library/drawing.md": "library/principles/drawing.md"}
FOLDERS = ["brand/assets/fonts", "library/references/_incoming", "library/breakdowns", "library/assets", "presets", "jobs"]
OWNERS = ["brand", "library", "presets", "jobs"]


def missing():
    out = []
    if not PY.is_file() or subprocess.run([str(PY), "-c", "import playwright, PIL, numpy, imageio_ffmpeg"], capture_output=True).returncode:
        out.append("the Python packages")
    if not list((VENV / "browsers").glob("chromium*/INSTALLATION_COMPLETE")):
        out.append("the browser")
    out += [d for d in BLANKS.values() if not (ROOT / d).is_file()]
    return out


def install(argv):
    p = argparse.ArgumentParser(prog="kit install")
    p.add_argument("--check", action="store_true")
    a = p.parse_args(argv)
    m = missing()
    if a.check:
        print("Everything is installed." if not m else "Missing: " + ", ".join(m) + ".\nAsk the owner, then run: kit install")
        return 0
    if not m:
        print("Everything is installed.")
        return 0
    healthy = PY.is_file() and subprocess.run([str(PY), "-c", "import sys"], capture_output=True).returncode == 0
    if not healthy:
        print("1/4 making the kit's own Python (.venv)")
        if VENV.exists():                                   # a moved folder leaves a .venv that does not start
            for f in ("Scripts", "Lib", "Include", "pyvenv.cfg"):
                x = VENV / f
                shutil.rmtree(x) if x.is_dir() else x.unlink(missing_ok=True)
        run([sys.executable, "-m", "venv", str(VENV)], "Python could not make its folder")
    print("2/4 installing packages: " + ", ".join(PACKAGES))
    run([str(PY), "-m", "pip", "install", "--quiet", "--disable-pip-version-check", *PACKAGES], "the packages did not install. Is the internet on?")
    print("3/4 installing the browser")
    run([str(PY), "-m", "playwright", "install", "chromium", "--no-shell"], "the browser did not install. Is the internet on?",
        env={**os.environ, "PLAYWRIGHT_BROWSERS_PATH": str(VENV / "browsers")})
    print("4/4 blank files")
    for d in FOLDERS:
        (ROOT / d).mkdir(parents=True, exist_ok=True)
    for src, dst in BLANKS.items():
        if not (ROOT / dst).exists():
            (ROOT / dst).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / src, ROOT / dst)
    m = missing()
    if m:
        stop("still missing: " + ", ".join(m))
    print("INSTALLED. Next: setup/01_brand/CONTEXT.md")


def run(cmd, why, env=None):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    if r.returncode:
        stop(f"{why}\n{(r.stderr or r.stdout).strip()[-900:]}")


def bring(argv):
    p = argparse.ArgumentParser(prog="kit import")
    p.add_argument("path", nargs="?")
    p.add_argument("--list", action="store_true", dest="names")
    p.add_argument("--why", default="")
    p.add_argument("--to", default="brand/assets")
    p.add_argument("--font", action="append")
    a = p.parse_args(argv)
    if a.font:
        for f in a.font:
            font(f)
        return 0
    if not a.path:
        stop("name a file or a folder")
    src = Path(a.path).expanduser().resolve()
    if not src.exists():
        stop(f"{src} does not exist")
    if a.names:
        if not src.is_dir():
            stop(f"{src} is not a folder")
        print(f"Names in {src}. Nothing was opened or copied.")
        rows = [x for x in sorted(src.iterdir()) if not x.name.startswith(".")]
        for x in rows[:200]:
            print(("  [folder] " if x.is_dir() else "  ") + x.name)
        if len(rows) > 200:
            print(f"  … and {len(rows) - 200} more")
        return 0
    if src.is_dir():
        stop("import one file at a time, so that the owner sees what comes in. See the names first: --list")
    if not a.why.strip():
        stop("say why: --why \"logo for the ending slide\"")
    to = inside(a.to, must=False)
    if rel(to).split("/")[0] not in ("brand", "library", "jobs", "presets"):
        stop("--to must be a folder in brand, library, presets or jobs")
    to.mkdir(parents=True, exist_ok=True)
    dst = to / src.name
    if dst.exists() and dst.read_bytes() != src.read_bytes():
        stop(f"{rel(dst)} already exists and is different. Rename one of them first.")
    shutil.copyfile(src, dst)
    log = ROOT / "brand/assets/sources.md"
    old = read(log) if log.is_file() else "# Files that came from outside this folder\n\n| Date | File | Saved as | Why |\n|---|---|---|---|\n"
    write(log, old + f"| {today()} | {src} | {rel(dst)} | {a.why.replace('|', '/')} |\n")
    print(f"IMPORTED {rel(dst)}")


def font(spec):
    """One full .ttf per weight; "600i" is the italic. An old browser name makes Google Fonts answer with whole files."""
    fam, _, w = spec.partition(":")
    weights = [x.strip() for x in (w or "400").split(",") if x.strip()]
    if not re.fullmatch(r"[\w ]+", fam) or not all(re.fullmatch(r"[1-9]00i?", x) for x in weights):
        stop('write it like this: --font "Family Name:400,700"')
    out = []
    for x in weights:
        url = f"https://fonts.googleapis.com/css2?family={fam.strip().replace(' ', '+')}:{'ital,wght@1,' if x[-1] == 'i' else 'wght@'}{x.rstrip('i')}"
        try:
            css = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/4.0"}), timeout=30).read().decode()
            f = re.search(r"url\((https://[^)]+)\)", css)[1]
            data = urllib.request.urlopen(f, timeout=60).read()
        except Exception as e:
            stop(f"Google Fonts has no \"{fam}\" in weight {x}, or the internet is off ({e})")
        dst = ROOT / "brand/assets/fonts" / f"{slug(fam)}-{x}{Path(f.split('?')[0]).suffix or '.ttf'}"
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)
        out.append(f'{{ "file": "{rel(dst)}", "weight": {x.rstrip('i')}{', "style": "italic"' if x[-1] == 'i' else ''} }}')
    print(f'SAVED. For brand/tokens.json, under "fonts":\n"<role>": {{ "family": "{fam.strip()}", "files": [ {", ".join(out)} ] }}')


TOAST = r"""
$t=[Security.SecurityElement]::Escape($env:KIT_TEXT)
[Windows.UI.Notifications.ToastNotificationManager,Windows.UI.Notifications,ContentType=WindowsRuntime]|Out-Null
[Windows.Data.Xml.Dom.XmlDocument,Windows.Data.Xml.Dom,ContentType=WindowsRuntime]|Out-Null
$x=New-Object Windows.Data.Xml.Dom.XmlDocument
$x.LoadXml("<toast scenario='reminder'><visual><binding template='ToastGeneric'><text>Carousel kit</text><text>$t</text></binding></visual><actions><action content='OK' arguments='' activationType='system'/></actions></toast>")
$id='{1AC14E77-02E7-4E5D-B744-2EB1AE5198B7}\WindowsPowerShell\v1.0\powershell.exe'
[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier($id).Show([Windows.UI.Notifications.ToastNotification]::new($x))
"""


def notify_text(text):
    try:
        r = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", TOAST], env={**os.environ, "KIT_TEXT": text},
                           capture_output=True, text=True, errors="replace", timeout=30)
        return r.returncode == 0 and not r.stderr.strip()
    except (OSError, subprocess.TimeoutExpired):
        return False


def notify(argv):
    text = " ".join(argv).strip() or stop("give the text")
    print("NOTIFIED" if notify_text(text) else "The notification did not show. Tell the owner in the chat.")


def pack(argv):
    """Only the files in the list below go in. The owner's four folders are never opened."""
    names = [x.strip() for x in read(ROOT / "_tools/factory-files.txt").split("\n") if x.strip() and not x.startswith("#")]
    bad = [n for n in names if n.split("/")[0] in OWNERS]
    gone = [n for n in names if not (ROOT / n).is_file()]
    if bad or gone:
        stop("factory-files.txt is wrong: " + ", ".join(bad + gone))
    out = ROOT / "carousel-kit.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for n in sorted(names + [f"{o}/.gitkeep" for o in OWNERS]):
            info = zipfile.ZipInfo("carousel-kit/" + n, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, b"" if n.endswith("/.gitkeep") else (ROOT / n).read_bytes())
    print(f"PACKED {len(names)} files, without anything from {', '.join(OWNERS)}:\n{out}")


def main(cmd, argv):
    return {"install": install, "import": bring, "notify": notify, "pack": pack}[cmd](argv)
