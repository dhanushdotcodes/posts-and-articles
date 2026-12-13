---
name: twt-post
description: Read Dhanush's post draft, his opinions and other context, and write the final cut of a LinkedIn + X post into final.md; for an article folder, write the build-up and follow-up campaign posts into campaign.md. Use for /twt-post, "final cut of my post", or "make the campaign posts".
---

# /twt-post

Makes ready-to-post text for LinkedIn and X. Two modes, picked by the folder:

- **Standalone post**: a folder in `posts/` → `final.md`
- **Campaign posts**: a folder in `articles/` with a finished `final.md` → `campaign.md` (POSTS_PLAYBOOK Phase 2)

## Before you start

1. Find the repo as `guides/STRUCTURE.md` describes. If it can't be found, use `references/` next to this file and ask where the repo is before writing.
2. Read `guides/POSTS_PLAYBOOK.md`, `guides/HOOKS.md`, `guides/STRUCTURE.md`, and the voice rules + ban list in `guides/ARTICLE_RULES.md` §4. Look at `guides/reference/x-hooks-swipe-file.jpg` when choosing first lines.
3. Pick the folder. If Dhanush named it, use that. Otherwise list recent `posts/` and `articles/` folders that aren't `posted` and ask. If it doesn't exist, suggest /twt-brainstorm.

## Mode A: standalone post

1. Read `draft.md` (brief, latest draft, **every** "My opinions on Draft vN" section), `MEMORY.md`, `resource.md`, and list `assets/`.
2. Apply every opinion. If one conflicts with the playbook, say so and ask; his opinion usually wins unless it means inventing facts. Open `[YOUR DETAIL]` that the post depends on → ask (max 5 questions, one message).
3. Write the final cut in the POSTS_PLAYBOOK §3 block format, with:
   - a LinkedIn version and an X version (X tighter and punchier, under 280 chars or a numbered thread, no hashtags; LinkedIn max 2 hashtags at the end)
   - `Hook type:` as `<swipe-file family> / <hook menu name>`
   - 2 alternative first lines for each platform under the block, so he can swap
   - `Visual:` with what it shows and whether /twt-thumbnail-design (16:9) or a raw screenshot should be used, plus the file name it will have (STRUCTURE.md asset names)
4. Check: §4 checklist items that apply to one post, the first-line test, the ban lists, the read-aloud test, no invented details.
5. If `final.md` exists, append it to `draft.md` under `## Previous final cut (<date>)` first, then write `final.md`. Set `Status: final-cut` in `draft.md`.
6. Finish with the tracker row (POSTS_PLAYBOOK §5) in `final.md` and in your reply.

## Mode B: campaign posts for an article

1. Needs `articles/<folder>/final.md` with the "Material for Phase 2" section. If it's missing, say so and suggest /twt-article first.
2. Read the article final cut, the main answer, the build-up and follow-up material, `draft.md` opinions (some may be about posts), `MEMORY.md`, and the publish date.
3. Build the publish calendar (POSTS_PLAYBOOK §1) from the publish date. If it's not fixed, use relative days only.
4. Write 3–5 build-up posts and 3–5 follow-up posts in the §3 block format, following all creativity rules in §2. Build-up posts must **never** reveal the main answer. Follow-up posts zoom into paragraphs that really exist in the article.
5. Run the §4 checklist across the whole batch and fix failures.
6. Write it all to `campaign.md` (create it, or add a new dated section if it exists; don't delete older versions). End with the §5 tracker table, status `Drafted`.
7. Tell him which posts need a visual from /twt-thumbnail-design or /twt-edit-video.

After the article goes live and he pastes back comments, update the follow-ups in `campaign.md` (especially Follow-up 4, answering the best reader question) as a new dated section.

## Never

- post, schedule or open LinkedIn/X yourself
- invent a number, a story, a comment or a result
