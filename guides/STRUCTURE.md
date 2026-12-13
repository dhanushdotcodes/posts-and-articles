# STRUCTURE.md — Where things live in this repo

Every skill in `.claude/skills/` follows this file. If a skill and this file disagree about paths or names, this file wins.

## Finding the repo

The repo is `posts-and-articles`. Look for it in this order and use the first one that has `guides/STRUCTURE.md`:

1. the current working directory, or any parent of it
2. `~/Dev/posts-and-articles`
3. `/home/claude/posts-and-articles` (a cloud chat session)

If none of these exist, ask Dhanush where the repo is. Do not create a new repo somewhere else.

## The two kinds of work

```
articles/<YYYY-MM-DD>-<slug>/     one folder per article (an article campaign)
posts/<YYYY-MM-DD>-<slug>/        one folder per standalone post
```

- `<YYYY-MM-DD>` is the day the folder was created (Asia/Calcutta time), not the publish day.
- `<slug>` is 2–5 lowercase words joined by `-`, taken from the idea, e.g. `how-totp-codes-work`. Only `a-z`, `0-9` and `-`.
- Every folder is made by copying `templates/article/` or `templates/post/` and filling in the header.

## Inside every folder

```
<folder>/
  resource.md        what I read, watched or used to learn this (quick look)
  draft.md           brainstorm notes, every draft, and every opinion I added (nothing is ever deleted)
  final.md           the final cut, written by /twt-article or /twt-post (overwritten on each new final cut; old ones move to draft.md)
  campaign.md        articles only: build-up + follow-up posts for the campaign, written by /twt-post
  MEMORY.md          context pulled from Claude conversations by /twt-add-memory (append-only)
  assets/
    raw/             raw material: screenshots, screen recordings, photos, music, exports
    final-cut/       finished pieces: thumbnails/covers from /twt-thumbnail-design, edited videos from /twt-edit-video
    RENAMES.md       log written by /twt-rename-assets (old name → new name)
```

`final.md`, `campaign.md`, `MEMORY.md` and `RENAMES.md` only appear once the skill that writes them has run.

## draft.md rules

- Append only. Brainstorm notes, Draft v1, my opinions on v1, Draft v2, my opinions on v2 … all stay in the file, in order.
- My opinions go under a heading `## My opinions on Draft vN`. I either type them there myself, or say them in chat and Claude copies them in **word for word**, with the date.
- Claude never edits text under a "My opinions" heading.
- When a new final cut replaces `final.md`, the old final cut is appended to `draft.md` under `## Previous final cut (<date>)`.

## Status

The header of `draft.md` has a `Status:` line. Values, in order:

`brainstorm → drafting → final-cut → scheduled → posted`

Each skill moves the status forward when it finishes its step. Never move it backwards without asking.

## Asset names

Used by /twt-rename-assets, /twt-thumbnail-design and /twt-edit-video. Only `a-z`, `0-9`, `-` and the extension.

Raw (in `assets/raw/`):

```
<slug>-raw-<NN>-<what-it-is>.<ext>
e.g. how-totp-codes-work-raw-03-authy-app-screenshot.png
```

`NN` is a two-digit running number in the order the files were added (oldest first).

Final cut (in `assets/final-cut/`):

```
<slug>-<kind>-<platform>-<ratio>-v<N>.<ext>
e.g. how-totp-codes-work-cover-x-5x2-v1.png
     how-totp-codes-work-cover-linkedin-16x9-v2.png
     how-totp-codes-work-post-image-both-16x9-v1.png
     how-totp-codes-work-video-x-16x9-v1.mp4
     how-totp-codes-work-carousel-linkedin-4x5-v1-03.png   (slide 3 of a carousel)
```

- `kind`: `cover`, `post-image`, `carousel`, `video`, `gif`, `diagram`, `subtitles`
- `platform`: `x`, `linkedin` or `both`
- `ratio`: `5x2`, `16x9`, `1x1`, `4x5`, `9x16`
- `vN`: bump the version instead of overwriting an older final cut.

## Size reference (checked December 2026)

| Use | Ratio | Size to export |
|---|---|---|
| X article cover | 5:2 | 1500 × 600 (or 3000 × 1200 for retina) |
| LinkedIn article cover | 16:9 | 1920 × 1080 |
| 16:9 post image (X and LinkedIn) | 16:9 | 1920 × 1080 (X shows 16:9 in full; 1200 × 675 is its minimum recommended) |
| LinkedIn carousel / document slide | 4:5 | 1080 × 1350 |
| Square post image | 1:1 | 1080 × 1080 |

X does not publish an official article-cover size, so the 5:2 size is the one X's article editor crops to. Check it in the editor the first time and update this table if it has changed.
