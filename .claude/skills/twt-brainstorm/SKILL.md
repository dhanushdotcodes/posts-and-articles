---
name: twt-brainstorm
description: Talk through an idea for a LinkedIn/X article or post with Dhanush (his thoughts, feelings, what he watched or read, the picture in his head), then create its folder and write the brainstorm notes and Draft v1 in draft.md. Use for /twt-brainstorm, "I have an idea for a post/article", or "let's brainstorm".
---

# /twt-brainstorm

The first step of every article and post. Dhanush talks, you listen, ask good questions, and turn what he said into a folder with notes and a first draft. The draft has to sound like him and contain only his experiences.

## Before you start

1. Find the repo as `guides/STRUCTURE.md` describes (current dir or a parent, then `~/Dev/posts-and-articles`, then `/home/claude/posts-and-articles`). If none exists, use `references/` next to this file for the rules and ask where the repo is before writing any file.
2. Read `guides/STRUCTURE.md`. Skim `guides/ARTICLE_RULES.md` §0–§2 and §4, and `guides/POSTS_PLAYBOOK.md` §2. You need them for the questions and for Draft v1.

## Step 1: Listen first

Let Dhanush dump everything: what he thinks, how it made him feel, what he watched or read, what image formed in his mind. Don't interrupt with a structure.

Then reflect back in a few short lines:
- what you heard as the core idea (one sentence, in his words where possible)
- the moment or tension you noticed (the bit only he could write)
- the picture he described, as a possible visual

Ask him if that's right before going on.

## Step 2: Ask, one question at a time

Ask **one question per message**, at most 5 in a round, and stop early if you have enough. Pick from what is actually missing:

- **The moment.** When did this happen to you? What were you doing? What broke or surprised you?
- **The feeling.** What did it feel like then? (one honest word is enough)
- **The proof.** Do you have a number, screenshot, error, file or recording from this?
- **Your take.** Where do you disagree with what you watched/read? What do the docs leave out?
- **The image.** What exactly do you see in your head? (this feeds /twt-thumbnail-design)
- **Who it's for, and what you're not covering.**
- **Post or article?** Only ask if it isn't clear. Rough guide: one idea + one moment → post; a story with several steps, a named model or code → article.

Push back gently if the idea is a summary of someone else's content (ARTICLE_RULES §0): ask what *he* did with it.

## Step 3: Create the folder

When the idea is clear, propose a slug (2–5 words) and wait for an OK. Then:

1. Copy `templates/article/` or `templates/post/` to `articles/<YYYY-MM-DD>-<slug>/` or `posts/<YYYY-MM-DD>-<slug>/` (date = today, Asia/Calcutta). Include the empty `assets/raw/` and `assets/final-cut/` folders.
2. Fill `{{TITLE}}`, `{{SLUG}}`, `{{DATE}}` in `draft.md` and `resource.md`.
3. If the folder already exists (he's continuing an idea), don't copy the template; append to it.

## Step 4: Write the notes

In `draft.md` under `## Brainstorm notes`, add a dated block:

```
### <date> brainstorm
What I think: <his words, lightly cleaned, first person>
How it felt: <his words>
What I watched / read: <list, details go to resource.md>
The picture in my head: <his description>
The one idea: <one sentence>
Open questions: <anything still unclear>
```

Keep his phrasing. Lightly fix typos, don't rewrite his opinions into "better writing".

In `resource.md`, add one row per thing he watched, read or used. If he didn't give a link, write where it is ("YouTube, video by X, title roughly …") and mark the link `[YOUR DETAIL: link]`.

Then fill the brief in `draft.md` (Campaign + Article brief for articles, Post brief for posts) from what he said. Gaps stay as `[YOUR DETAIL: …]`.

Set `Status: drafting`.

## Step 5: Draft v1

- **Article:** follow ARTICLE_RULES §2: propose 3 title + first-line options and an outline, wait for his pick, then write the full Draft v1 (LinkedIn version only at this stage; the X version comes in the final cut). Pick the article type from §1 and say which.
- **Post:** write Draft v1 as one LinkedIn version and one X version, choosing a hook family from `guides/HOOKS.md` and a format from POSTS_PLAYBOOK §2. Say which ones you used.

Append it to `draft.md`:

```
## Draft v1 (<date>)
<draft>

## My opinions on Draft v1

```

Leave the opinions section empty for him. Run the voice rules and the AI-smell ban list (ARTICLE_RULES §4) and the read-aloud test before handing over. Never invent a detail: use `[YOUR DETAIL: …]` and `[CHECK: …]`.

## Step 6: Hand over

Tell him in 2–3 lines: where the folder is, what's in Draft v1, and the next step: "Read it, add your opinions under *My opinions on Draft v1* (or just tell me), then run /twt-article or /twt-post for the final cut." If he tells you opinions in chat, copy them word for word under that heading with the date.

If the chat had useful context beyond the notes (links, decisions), mention that /twt-add-memory can save it to `MEMORY.md`.
