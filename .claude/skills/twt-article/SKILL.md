---
name: twt-article
description: Turn Dhanush's article draft and his opinions in draft.md into the final cut of the article (LinkedIn version, X version, share post, teaser, Phase 2 material) in final.md, following ARTICLE_RULES. Use for /twt-article, "final cut of my article", or "finish the article".
---

# /twt-article

Makes the **final cut** of an article from its folder in `articles/`. The draft already exists (from /twt-brainstorm). Your job is to apply every opinion Dhanush added, close the gaps, and hand over the full ARTICLE_RULES §8 package.

## Before you start

1. Find the repo as `guides/STRUCTURE.md` describes. If it can't be found, use `references/` next to this file and ask where the repo is before writing.
2. Read in full: `guides/ARTICLE_RULES.md`, `guides/STRUCTURE.md`, and the sections of `guides/POSTS_PLAYBOOK.md` that the share post and teaser use (§2, §3).
3. Pick the folder. If Dhanush named it, use that. Otherwise list the `articles/` folders whose status isn't `posted` (newest first) and ask which one. If he names a folder that doesn't exist, say so and suggest /twt-brainstorm. Don't create it here.

## Step 1: Read everything in the folder

- `draft.md`: the briefs, the **latest** draft, and **every** "My opinions on Draft vN" section (older opinions still count unless a later one overrides them).
- `MEMORY.md` if it exists (context from other Claude chats).
- `resource.md` (sources; anything you explain from them must match them).
- `assets/raw/` and `assets/final-cut/`: list what visuals already exist.

## Step 2: Check before you write

Make a short list for yourself:
- each opinion → how you'll apply it
- every `[YOUR DETAIL]` / `[CHECK]` still open
- conflicts (an opinion that breaks a rule in ARTICLE_RULES: say so and ask which wins; his opinion usually wins unless it means inventing facts)

If there are open details that the article can't do without (his story, his proof), ask for them: at most 5 questions, one message. If they're minor, leave the markers in and list them under "Open items for me".

If his opinions ask for big changes (a new angle, a different type), write a new `## Draft vN+1` in `draft.md` with an empty `## My opinions on Draft vN+1` heading and stop there, so he can react before the final cut. Say why.

## Step 3: Write the final cut

Follow ARTICLE_RULES exactly:
- §3 structure, §3 length guide
- §4 voice rules, both ban lists, the read-aloud test. Match the voice samples in §4 if they've been filled in. If they're still empty, ask once whether he wants to paste 2–3 paragraphs now.
- §5 proof and visuals, with the first visual in the top third
- §6 separate LinkedIn and X versions, share post, teaser
- §7 mark build-up and follow-up material and write down the main answer
- Byline is **Dhanush D**.

Output exactly the §8 format into `final.md`. If `final.md` already exists, first append its old content to `draft.md` under `## Previous final cut (<date>)`, then overwrite `final.md`.

Add a `### Visuals needed` entry for each cover: `X cover 5:2` and `LinkedIn cover 16:9`, which /twt-thumbnail-design will make.

## Step 4: Check and hand over

Run the ARTICLE_RULES §9 checklist. Fix anything that fails. In `draft.md`, set `Status: final-cut`.

Tell Dhanush in a few lines:
- the final title and the one idea
- the open items (if any)
- next steps: `/twt-thumbnail-design` for the covers, `/twt-post` for the campaign posts (it reads the Phase 2 material you just wrote).

When he pastes results back after publishing (§10), add the row to a `## Results` table at the end of `final.md`, and every few campaigns look across all `articles/*/final.md` results to tell him which types and hooks work for his audience.
