# twt (posts-and-articles)

Everything I (Dhanush D) write for LinkedIn and X: one folder per article or post, plus the Claude skills that take an idea from a brainstorm to a final cut.

## Flow

| Step | Skill | Writes |
|---|---|---|
| Talk the idea through | `/twt-brainstorm` | new folder, `draft.md` (notes + Draft v1), `resource.md` |
| Add my opinions | me | `draft.md` → "My opinions on Draft vN" |
| Save context from another Claude chat | `/twt-add-memory` | `MEMORY.md` |
| Final cut of an article | `/twt-article` | `final.md` |
| Final cut of a post / campaign posts | `/twt-post` | `final.md` / `campaign.md` |
| Covers and 16:9 images | `/twt-thumbnail-design` | `assets/final-cut/*.png` |
| Subtitles, music, mute | `/twt-edit-video` | `assets/final-cut/*.mp4` |
| Tidy file names | `/twt-rename-assets` | renamed files + `assets/RENAMES.md` |

## Layout

```
articles/<date>-<slug>/   posts/<date>-<slug>/
  resource.md  draft.md  final.md  [campaign.md]  [MEMORY.md]
  assets/raw/  assets/final-cut/
guides/      ARTICLE_RULES.md, POSTS_PLAYBOOK.md, HOOKS.md, STRUCTURE.md
templates/   starting files for a new article or post
.claude/skills/   the seven skills
```

Details: `guides/STRUCTURE.md`.

## Skills outside this repo

All skills are named `twt-<skill>`. `scripts/package-skills.sh` builds a `.skill` file for each skill into `dist/`, with the guides it needs bundled in `references/`, for adding them as skills in the Claude app.
