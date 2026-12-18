"""CLI: demo | plan <file.json> | grafico [path] | serve | --version"""
import json, sys
from .core import demo, plan, grafico_svg
from .server import serve, PORT

VERSION = "ara1418 1.0.0"
LABELS = {
 "en": ("Comet Watch", "comets", "brightest mag", "best score"),
 "pt": ("Comet Watch", "cometas", "mag mais brilhante", "melhor nota"),
 "es": ("Comet Watch", "cometas", "mag más brillante", "mejor nota"),
}

def _print(data, lang="en"):
    title, comets, bright, best = LABELS.get(lang, LABELS["en"])
    print("ARA 1418 — %s (demo, 2026-12-18)" % title)
    for r in data["rows"]:
        print("- %-24s mag %6.2f  tail %5.2f°  score %5.1f  %s"
              % (r["name"], r["magnitude"], r["tail_deg"], r["score"], r["verdict"]))
    s = data["summary"]
    print("%d %s · %s %.2f · %s %.1f" % (s["count"], comets, bright,
          s["brightest_mag"], best, s["best_score"]))

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang"); lang = args[i + 1]; del args[i:i + 2]
    if not args or args[0] in ("-h", "--help"):
        print("usage: ara1418 demo|plan <file.json>|grafico [path]|serve|--version [--lang en|pt|es]")
        return 0
    cmd = args[0]
    if cmd == "--version":
        print(VERSION); return 0
    if cmd == "demo":
        _print(demo(), lang); return 0
    if cmd == "plan":
        with open(args[1], encoding="utf-8") as f:
            data = json.load(f)
        items = data["items"] if isinstance(data, dict) and "items" in data else [data]
        _print(plan(items), lang); return 0
    if cmd == "grafico":
        svg = grafico_svg()
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8", newline="\n") as f:
                f.write(svg)
        else:
            sys.stdout.write(svg)
        return 0
    if cmd == "serve":
        serve(PORT); return 0
    print("unknown command: %s" % cmd, file=sys.stderr); return 2
