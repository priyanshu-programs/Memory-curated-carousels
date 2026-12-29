"""carousel-kit: every command of the kit. Start it with ./kit.

  status [--all]                      what is done, and the next step; --all lists every carousel
  install [--check]                   Python packages, browser and blank files, all inside this folder
  import <path> [--list] [--why ".."] [--to FOLDER]   copy something in from outside: the only door
  import --font "Family:400,700"      save a Google font as local files
  fetch [--vpn [--burner NAME]] [--proxy URL]         get the carousels whose links wait in intake.md
  take-in <video or folder> [--counts 10,9] [--crop x,y,w,h] [--drop 3,4]   recordings and screenshots
  measure <reference folder> [--verify]               numbers, ruler copies, check of the breakdown
  pick --presets JOB | --looks | --assets | LIST.json the page where the owner clicks
  new "<topic>"                       start a dated carousel job
  new --look A                        start a blank look
  ready PRESET "<name>"               the owner approved a complete look and named it
  lock JOB                            the owner approved the words
  build JOB or PRESET [--stress] [--only LAYOUT]      make and check the slides
  export JOB                          numbered slides, caption and alt text
  posted JOB --platform NAME [--date YYYY-MM-DD] [--link URL]
  notify "<text>"                     a Windows notification
  pack                                carousel-kit.zip with the blank kit, without the owner's files
"""
import importlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(HERE.parent / ".venv" / "browsers"))
for s in (sys.stdout, sys.stderr):
    try:
        s.reconfigure(encoding="utf-8", line_buffering=True)
    except Exception:
        pass

GROUPS = {"status": "status", "install": "admin", "import": "admin", "notify": "admin", "pack": "admin",
          "new": "job", "ready": "job", "lock": "job", "export": "job", "posted": "job",
          "build": "build", "pick": "pick", "fetch": "fetch", "take-in": "refs", "measure": "measure"}
HEAVY = {"build", "fetch", "take-in", "measure", "export", "ready"}


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help", "help"):
        print(__doc__)
        return 0
    if a[0] not in GROUPS:
        sys.exit(f"STOP: there is no command \"{a[0]}\". See: kit help")
    if a[0] in HEAVY and Path(sys.prefix).resolve() != (HERE.parent / ".venv").resolve():
        sys.exit("STOP: the kit is not installed yet, or the folder was moved. Ask the owner, then run: kit install")
    return importlib.import_module(GROUPS[a[0]]).main(a[0], a[1:]) or 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit("STOP: stopped by hand")
