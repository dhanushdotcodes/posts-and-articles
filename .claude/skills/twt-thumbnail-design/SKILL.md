---
name: twt-thumbnail-design
description: Design the cover image for Dhanush's X article (5:2) and LinkedIn article (16:9), or a 16:9 image for an X/LinkedIn post, using Claude Design, and save the chosen one in the folder's assets/final-cut. Use for /twt-thumbnail-design, "make the cover", "thumbnail for my article", or "16:9 image for this post".
---

# /twt-thumbnail-design

Makes covers and post images in **Claude Design** (the Design artifact type), sized for X and LinkedIn, and files the finished PNGs in `assets/final-cut/`.

## Sizes

| Ask | Ratio | Canvas |
|---|---|---|
| X article cover | 5:2 | 1500 × 600 |
| LinkedIn article cover | 16:9 | 1920 × 1080 |
| 16:9 post image (X or LinkedIn) | 16:9 | 1920 × 1080 |

`guides/STRUCTURE.md` has the current table; if it differs from this one, use STRUCTURE.md. For an article, default to **both covers**. For a post, default to one 16:9 image. Ask only if it's unclear.

## Before you start

1. Find the repo as `guides/STRUCTURE.md` describes, and pick the folder (named by Dhanush, or ask from the recent ones).
2. Read `final.md` if it exists, otherwise the latest draft in `draft.md`: the title, the one idea, the named model, and "Visuals needed".
3. Read "The picture in my head" in `draft.md` brainstorm notes. That image is the starting point, not a generic tech illustration.
4. Look at `assets/raw/` for screenshots, photos or code he wants on the cover, and view them.

## Design rules

These covers must not look AI-made.

- **One idea, one focal point.** The title (or a 2–6 word version of it) plus one strong visual: his real screenshot, a code fragment, a diagram of the named model, or the object from the picture in his head.
- **Readable small.** It's seen at ~400 px wide in the feed. Title text at least ~7% of canvas height; high contrast; no paragraph text.
- **Safe zone.** Keep text and the focal point inside the middle 80% (X crops the edges of 5:2 on some screens; LinkedIn crops covers to 16:9).
- **No AI slop:** no purple-blue gradient glow, no floating glassmorphism cards, no generic robot/brain/circuit art, no random 3D blobs, no stock "person at laptop", no emoji. Use a deliberate type pairing, a limited palette (2–3 colours plus neutrals), and real texture from his own material.
- **Consistent series look.** If other `articles/*/assets/final-cut/*cover*` files exist, view a couple and keep the same type and layout family unless he asks for a change.
- Byline "Dhanush D" small, only if he wants it. Never put an X or LinkedIn logo on it.
- No copyrighted characters, brand logos, or photos of real people other than him.

## Make it

### In Claude (Claude Design available)

1. List the artifact types and create from the **Design** type. Follow the instructions the type returns.
2. Make **2–3 directions** at the exact canvas size(s) above, each with a one-line note on the idea behind it. For an article, make the X 5:2 and LinkedIn 16:9 versions of each direction as a matching pair.
3. Let Dhanush pick and tweak. Iterate on the chosen one only.
4. Export PNG at the exact size if the Design type can export here, and save it to `assets/final-cut/`. If you can't export here, tell him to download the PNG from the design and drop it into `assets/final-cut/` (any name), then run /twt-rename-assets.

### In Claude Code (no Claude Design)

Build each design as a single HTML file with a fixed-size `<body>` at the canvas size, save it in `assets/raw/` as `<slug>-raw-<NN>-cover-source.html`, and render it:

```
python3 .claude/skills/twt-thumbnail-design/scripts/render.py <file.html> <out.png> --width 1500 --height 600
```

(Needs `pip install playwright && playwright install chromium` once.) Show him the PNGs and iterate.

## File it

Name finished files per STRUCTURE.md: `<slug>-cover-x-5x2-v<N>.png`, `<slug>-cover-linkedin-16x9-v<N>.png`, `<slug>-post-image-<platform>-16x9-v<N>.png`. Never overwrite an older version; bump `vN`.

Then, in `final.md` (or the latest draft), tick the matching line under "Visuals needed" with the file name. Tell him which files are ready and where.
