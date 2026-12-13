---
name: twt-add-memory
description: Save useful context from the current Claude conversation (ideas, decisions, Dhanush's opinions, things learned, links) into MEMORY.md of the post or article folder he names, creating the folder if he asks. Use for /twt-add-memory, "add this to my post", or "save this chat to the article".
---

# /twt-add-memory

Takes what matters from **this conversation** and appends it to `MEMORY.md` in a post or article folder, so /twt-article and /twt-post can use it later.

## Steps

1. **Find the repo** as `guides/STRUCTURE.md` describes.
2. **Find the folder.** Dhanush names it (slug, part of a slug, or a title). Match it against `articles/*` and `posts/*`.
   - One match → use it.
   - Several → list them and ask.
   - None → tell him it doesn't exist. If he has said to create it (or says so now), create it per STRUCTURE.md: `articles/` or `posts/` (ask if unclear), today's date + slug, copied from the matching `templates/` folder with `{{TITLE}}`, `{{SLUG}}`, `{{DATE}}` filled in. Otherwise create nothing.
3. **Pick what to save.** Go back through the conversation and keep only what could change the post or article:
   - **His words**: opinions, takes, stories, feelings, numbers from his own work. Quote them **word for word**.
   - **Decisions** he made (angle, title, what to leave out).
   - **Things learned**: facts or explanations that came up. Mark who said it: `(Claude explained)` or `(from <source>)`. Never present something Claude said as his experience.
   - **Links and sources** → also add them as rows in `resource.md`.
   - **Useful bits**: code, prompts, file names, error messages worth showing.

   Skip small talk, Claude drafts he didn't react to, and anything already in `MEMORY.md` or `draft.md`.
4. **Show him the entry** before writing and change anything he asks. If he says "just add it", skip the check.
5. **Append** to `MEMORY.md` (create it with a `# Memory: <title>` heading if it's missing). Never edit or remove older entries:

   ```
   ## <YYYY-MM-DD> <short topic of the conversation>
   Source: Claude chat <, or the conversation title/link if he gives one>

   ### My words
   - "<quote>"

   ### Decisions
   - …

   ### Things learned
   - … (Claude explained)

   ### Useful bits
   - …
   ```

   Leave out empty sections.
6. Tell him in one line what was added and where.

## Never

- invent his opinions or polish them into something he didn't say
- save passwords, keys, tokens or other people's personal details
