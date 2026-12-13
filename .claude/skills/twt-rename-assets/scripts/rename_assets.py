#!/usr/bin/env python3
"""Plan and apply asset renames for one post/article folder.

  python3 rename_assets.py plan  <folder>               -> writes <folder>/assets/rename-plan.json and prints it
  python3 rename_assets.py apply <folder> [--yes]       -> applies the plan (dry run unless --yes)

Naming rules (guides/STRUCTURE.md):
  raw:       <slug>-raw-<NN>-<what-it-is>.<ext>
  final-cut: <slug>-<kind>-<platform>-<ratio>-v<N>[-<NN>].<ext>
"""
import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys

KINDS = "cover|post-image|carousel|video|gif|diagram|subtitles"
PLATFORMS = "x|linkedin|both"
RATIOS = "5x2|16x9|1x1|4x5|9x16"
SKIP = {".gitkeep", ".DS_Store", "rename-plan.json", "RENAMES.md"}
KNOWN_RATIOS = {"5x2": 2.5, "16x9": 16 / 9, "1x1": 1.0, "4x5": 0.8, "9x16": 9 / 16}


def slug_of(folder: pathlib.Path) -> str:
    return re.sub(r"^\d{4}-\d{2}-\d{2}-", "", folder.name)


def raw_re(slug):
    return re.compile(rf"^{re.escape(slug)}-raw-(\d{{2,3}})-[a-z0-9]+(?:-[a-z0-9]+)*\.[a-z0-9]+$")


def final_re(slug):
    return re.compile(
        rf"^{re.escape(slug)}-({KINDS})-({PLATFORMS})-({RATIOS})-v\d+(?:-\d{{2}})?\.[a-z0-9]+$"
    )


def kebab(text: str, max_words: int = 5) -> str:
    words = re.findall(r"[a-z0-9]+", text.lower())
    words = [w for w in words if not re.fullmatch(r"(img|image|screenshot|screen|shot|copy|final|untitled)?\d*", w) or w in {"screenshot"}]
    return "-".join(words[:max_words]) or "file"


def dimensions(path: pathlib.Path):
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
             "-of", "csv=p=0:s=x", str(path)],
            capture_output=True, text=True, timeout=30,
        ).stdout.strip().splitlines()
        if out and "x" in out[0]:
            w, h = out[0].split("x")[:2]
            return int(w), int(h)
    except Exception:
        pass
    return None


def guess_ratio(dims):
    if not dims:
        return None
    r = dims[0] / dims[1]
    best = min(KNOWN_RATIOS, key=lambda k: abs(KNOWN_RATIOS[k] - r))
    return best if abs(KNOWN_RATIOS[best] - r) / KNOWN_RATIOS[best] < 0.03 else None


def files_in(d: pathlib.Path):
    if not d.is_dir():
        return []
    return sorted((p for p in d.iterdir() if p.is_file() and p.name not in SKIP), key=lambda p: (p.stat().st_mtime, p.name))


def plan(folder: pathlib.Path):
    slug = slug_of(folder)
    raw_dir, fin_dir = folder / "assets" / "raw", folder / "assets" / "final-cut"
    rre, fre = raw_re(slug), final_re(slug)
    items = []

    raws = files_in(raw_dir)
    used = {int(rre.match(p.name).group(1)) for p in raws if rre.match(p.name)}
    n = max(used, default=0)
    for p in raws:
        if rre.match(p.name):
            continue
        n += 1
        items.append({"dir": "raw", "old": p.name,
                      "new": f"{slug}-raw-{n:02d}-{kebab(p.stem)}{p.suffix.lower()}",
                      "note": "check <what-it-is>: describe the content, 2-5 words"})

    for p in files_in(fin_dir):
        if fre.match(p.name):
            continue
        dims = dimensions(p)
        items.append({"dir": "final-cut", "old": p.name, "new": None,
                      "size": f"{dims[0]}x{dims[1]}" if dims else None,
                      "ratio_guess": guess_ratio(dims),
                      "note": f"fill new: {slug}-<{KINDS}>-<{PLATFORMS}>-<ratio>-v<N>{p.suffix.lower()}"})
    return {"folder": str(folder), "slug": slug, "items": items}


def apply(folder: pathlib.Path, yes: bool) -> int:
    plan_path = folder / "assets" / "rename-plan.json"
    if not plan_path.exists():
        print("no plan: run `plan` first", file=sys.stderr)
        return 1
    data = json.loads(plan_path.read_text())
    slug = data["slug"]
    rre, fre = raw_re(slug), final_re(slug)
    errors, moves, seen = [], [], set()

    for it in data["items"]:
        d = folder / "assets" / it["dir"]
        new = it.get("new")
        if not new:
            errors.append(f"{it['old']}: new name missing")
            continue
        ok = rre.match(new) if it["dir"] == "raw" else fre.match(new)
        if not ok:
            errors.append(f"{it['old']} -> {new}: does not follow the {it['dir']} naming rule")
        if not (d / it["old"]).exists():
            errors.append(f"{it['old']}: file not found in assets/{it['dir']}")
        target = d / new
        if new in seen or (target.exists() and new != it["old"]):
            errors.append(f"{new}: name already taken")
        seen.add(new)
        moves.append((d / it["old"], target, it["dir"]))

    if errors:
        print("plan has problems, nothing renamed:\n  " + "\n  ".join(errors), file=sys.stderr)
        return 1

    for src, dst, kind in moves:
        print(f"{'RENAME' if yes else 'would rename'}  assets/{kind}/{src.name}  ->  {dst.name}")
    if not yes:
        print("\ndry run only. Re-run with --yes to apply.")
        return 0

    for src, dst, _ in moves:
        src.rename(dst)

    # update references in the folder's markdown files
    for md in folder.glob("*.md"):
        text = original = md.read_text()
        for src, dst, _ in moves:
            text = text.replace(src.name, dst.name)
        if text != original:
            md.write_text(text)
            print(f"updated references in {md.name}")

    log = folder / "assets" / "RENAMES.md"
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [] if log.exists() else ["# Asset renames\n", "| When | Folder | Old name | New name |", "|---|---|---|---|"]
    lines += [f"| {stamp} | {k} | {s.name} | {d.name} |" for s, d, k in moves]
    with log.open("a") as f:
        f.write("\n".join(lines) + "\n")
    plan_path.unlink()
    print(f"done: {len(moves)} renamed, logged in assets/RENAMES.md")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["plan", "apply"])
    ap.add_argument("folder")
    ap.add_argument("--yes", action="store_true")
    a = ap.parse_args()
    folder = pathlib.Path(a.folder).resolve()
    if not (folder / "assets").is_dir():
        print(f"{folder} has no assets/ folder", file=sys.stderr)
        return 1
    if a.cmd == "plan":
        data = plan(folder)
        (folder / "assets" / "rename-plan.json").write_text(json.dumps(data, indent=2) + "\n")
        print(json.dumps(data, indent=2))
        if not data["items"]:
            print("everything already follows the naming rules")
        return 0
    return apply(folder, a.yes)


if __name__ == "__main__":
    sys.exit(main())
