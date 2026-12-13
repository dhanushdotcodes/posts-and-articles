---
name: twt-rename-assets
description: Rename the raw and final-cut files in a post or article folder's assets/ to Dhanush's naming rules, update references in the folder's markdown, and log every rename. Use for /twt-rename-assets, "rename my assets", or "clean up the file names".
---

# /twt-rename-assets

Gives every file in `assets/raw/` and `assets/final-cut/` a name that says what it is and where it goes, so files still make sense once they're uploaded or moved.

## Rules (from guides/STRUCTURE.md)

```
raw:       <slug>-raw-<NN>-<what-it-is>.<ext>
final-cut: <slug>-<kind>-<platform>-<ratio>-v<N>.<ext>      (carousel slides: …-v<N>-<NN>.<ext>)
kind:      cover | post-image | carousel | video | gif | diagram | subtitles
platform:  x | linkedin | both
ratio:     5x2 | 16x9 | 1x1 | 4x5 | 9x16
```

Only `a-z`, `0-9`, `-`, and a lowercase extension. Files that already follow the rule are left alone.

## Steps

1. Find the repo and the folder (named by Dhanush, or ask from recent ones). If he names a folder that doesn't exist, say so; don't create it.
2. Make a plan:
   ```
   python3 .claude/skills/twt-rename-assets/scripts/rename_assets.py plan <folder>
   ```
   This writes `assets/rename-plan.json`. Raw files get a running number and a description guessed from the old name; final-cut files get their size and a ratio guess, with `new` left empty.
3. **Look at each file** that's in the plan (view images; for videos and audio read the length and a frame with ffprobe/ffmpeg) and edit the plan JSON:
   - raw: replace the guessed `<what-it-is>` with 2–5 words that describe the content (`authy-app-6-digit-code`, not `screenshot-2026-12-10`)
   - final-cut: fill `new` using the ratio guess, what the file is, and where it will be posted. Use the lowest `vN` not taken yet.
4. Show Dhanush the table `old → new` and wait for an OK. Change anything he asks.
5. Apply:
   ```
   python3 .claude/skills/twt-rename-assets/scripts/rename_assets.py apply <folder>         # dry run
   python3 .claude/skills/twt-rename-assets/scripts/rename_assets.py apply <folder> --yes   # do it
   ```
   The script refuses names that break the rule or clash, updates references in the folder's `.md` files, and appends to `assets/RENAMES.md`.
6. Tell him how many files were renamed.

## Moving files between raw and final-cut

If a finished piece is sitting in `raw/` (or the other way round), say so and offer to move it first, then rename. Never delete a file. If something looks like junk, list it and let him decide.

## Without the script

If Python can't run, do the same by hand: same rules, same OK step, same `RENAMES.md` log, same reference update.
