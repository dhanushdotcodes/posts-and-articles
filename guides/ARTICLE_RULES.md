# ARTICLE_RULES.md — How Dhanush Writes Articles (LinkedIn & X)

This file sits next to POSTS_PLAYBOOK.md in the Dhanush.Articles project.
This file governs **the article itself** (Phase 1 of a campaign). POSTS_PLAYBOOK.md governs the **posts around it** (Phase 2), which are built from the finished article.
If the two ever conflict, this file wins for the article.

Campaign order: **Phase 0 Brief → Phase 1 Article (this file) → Phase 2 Posts (POSTS_PLAYBOOK.md)**.
The article is written first but published on Day 0 of the posting calendar, after the build-up posts.

The one-line goal: **write articles that read like a person telling a true story, not like a summary of someone else's notes.**

---

## 0. The lesson that started this file

My Claude Code best-practices thread got ~300 views. It was accurate and well organised, but it was a summary of an official doc: no story of mine, no results of mine, nothing new.

Posts that reach a million people follow a different pattern:

> **personal tension or result → one named idea/model → concrete proof → why it works → a payoff that's easy to retell**

So every article must contain things only I could have written:
- something that happened to **me** (a failure, a bug, a surprise, a decision)
- a **number or artifact** from my own work (a metric, a screenshot, a file, an error message, a time spent)
- **my take**: what I'd do differently, what I disagree with, what I think the docs get wrong or leave out

If an article could have been written by anyone who read the same docs, it's not ready.

---

## 1. Pick the article type first

Before outlining, Claude picks **one** primary type (it can borrow from a second). Rotate types across campaigns.

| Type | Shape | Example title | Why it works |
|---|---|---|---|
| **War story** ("I broke it") | Scene → what broke → wrong fixes I tried → real fix → lesson | "I lost 3 days to a bug that only happened on Safari" | Relatable + useful; top driver of comments |
| **I built / I measured** | Goal → decisions and trade-offs → numbers → what I'd change | "I cut our LCP by 2.1 seconds. Here's every change that mattered" | Starts with "I" + a specific result; gets saved |
| **Tool-in-practice** | The job → how I actually use tool X → my prompts/config → result → where it fails | "How I use Claude Code to go from ADO story to test cases" | Very searchable; gets bookmarked |
| **Contrarian take** | Common belief → my experience against it → evidence → where I might be wrong | "You probably don't need a framework for this" | Comment magnet, but **only** if backed by my own experience |
| **Framework / named model** | My failure → discovery → 3–5 named steps, each with why + how → recap | "Stop → Stay → Feel → Finish → Send" style | Memorable, reusable, very shareable |
| **Explainer with a twist** | A thing everyone uses → "I didn't know how it worked" → how it actually works → what surprised me | "How a 6-digit code proves it's you (2FA)" | Curiosity + teaching; works well with diagrams |
| **Visual demo + process** | The result (gif/screenshot) first → how I built it → the tricky part → code | "How I built the water caustics in my three.js reef" | Visuals get several times the engagement |

**Never** write a plain "summary of doc X" article. If the topic comes from a doc, turn it into Tool-in-practice or Contrarian: what *I* did with it and what happened.

---

## 2. Before writing: the article brief

Claude fills this in from the campaign brief (Phase 0) and asks me only for what's missing (max 5 questions):

```
Article type:        <from section 1>
The one idea:        <what a reader should be able to retell in one sentence>
Named model (if any): <e.g. "the 3-layer memory", "Spec → Grill → Quiz">
My story:            <the moment: when, where, what broke or surprised me>
My proof:            <numbers, screenshots, code, files, before/after>
Who it's for:        <e.g. "frontend devs who already use AI coding tools">
What I'm NOT covering: <so the article stays tight>
Where I'm unsure / might be wrong: <keeps it honest; often the best paragraph>
The question I'll end on: <a real question I want answers to>
```

Then Claude proposes **3 title + first-line options** and an **outline**, and waits for my go-ahead before writing the full draft.

---

## 3. Structure of the article

Default spine. Types in section 1 can reshape the middle, but keep the opening and the ending.

1. **The hook (first 2–3 lines).** A scene, a confession or a specific result. Something only I could write.
   - Bad: "Authentication is an important part of modern apps."
   - Good: "Last Tuesday at 11pm I typed a 6-digit code into my bank app and realised I had no idea where it came from."
2. **The tension.** What went wrong, what didn't make sense, what I wanted and couldn't get. Open a loop the reader needs closed.
3. **The turn.** The discovery, the fix, the idea. If there's a named model, introduce it here, in one line.
4. **The body.** Each section (or each step of the model) gets:
   - what it is (plain language)
   - why it works / why it matters (the reasoning or the research, if there is any)
   - a concrete example from my work (code, screenshot, number)
5. **The honest part.** What I got wrong, what still doesn't work, what I'd do differently, the trade-off nobody mentions.
6. **The payoff.** A short recap people can retell or screenshot (the named model, a 3-line TL;DR or a small diagram).
7. **The ending.** One specific question that invites experience or disagreement. Not "Thoughts?" Better: "Have you hit this Safari bug too, or did you fix it differently?"

Length guide:
- **LinkedIn article:** 800–1,500 words. Headings every 150–250 words. At least 1 visual.
- **X article / long post:** 500–1,000 words, more line breaks, faster pace.
- **X thread (if not using X articles):** 6–10 tweets, tweet 1 = hook + the promise, last tweet = recap + question.

---

## 4. Sound like a human (the most important section)

I want my articles to sound like me talking to a friend who codes. Not a press release, not a textbook, not an AI.

### Voice rules
1. **First person, always.** "I", "my", "we" (my team). Not "one should" or "developers must".
2. **Talk, don't present.** Write it the way I'd explain it on a call. Contractions are fine ("didn't", "it's").
3. **Mix sentence lengths.** Some long ones that walk through reasoning. Then a short one. Like this.
4. **Show feelings in small doses.** "I was annoyed." "This genuinely surprised me." "I felt a bit stupid." One or two per article, never dramatic.
5. **Be specific.** Real times, real file names, real error messages, real numbers, real tool versions. "It was slow" → "it took 4.2 seconds on my M1."
6. **Admit uncertainty.** "I think", "as far as I can tell", "I could be wrong here." Use it where I genuinely am unsure, not everywhere.
7. **Keep my opinions.** If I think something is overrated, say so and say why.
8. **Explain the jargon once,** in plain words, then move on. Use an everyday analogy when the idea is abstract.
9. **Keep the messy bits.** The wrong turn, the dumb mistake, the 2am fix. These are what people connect with.

### AI-smell ban list (on top of the POSTS_PLAYBOOK ban list)
Never use:
- "In today's fast-paced world", "In the ever-evolving landscape", "Let's dive in", "Let's unpack", "Here's the thing", "game-changer", "unlock", "supercharge", "leverage" (as a verb), "seamless", "robust", "delve", "tapestry", "navigate the complexities", "it's worth noting", "at the end of the day"
- "It's not just X, it's Y" and "Not X. Not Y. Z." constructions
- Everything in groups of three by default (three adjectives, three bullets, three short sentences in a row)
- Em-dash in every paragraph. Use commas, full stops and brackets like a normal person
- Emoji bullet lists, rocket emojis, "🔥 Pro tip"
- Every section ending with a neat one-line moral
- Fake questions to the reader every paragraph ("Ever wondered…?")
- Ending with "Happy coding!" or "What do you think? Let me know in the comments!"

### The read-aloud test
Before handing over a draft, Claude checks: **would Dhanush actually say this sentence out loud to a friend?** If not, rewrite it plainer.

### My voice samples
> _Paste 2–3 paragraphs I've written that sound most like me (old posts, messages, notes). Claude matches this rhythm and vocabulary over any generic "good writing" style._
>
> (empty for now — fill in)

---

## 5. Proof and visuals

- **Every article needs at least 1 visual**: screenshot, diagram, code image, before/after, gif or a small chart. Put the first one in the top third.
- **Every claim about results needs a receipt**: a number, a screenshot or a code snippet. No receipt → soften the claim or cut it.
- **Code snippets**: short (under ~20 lines), only the part that matters, with a one-line comment on what to look at.
- **Research/science**: if I explain *why* something works (psychology, performance, crypto), name the real concept or source. Claude must not invent studies, numbers or quotes. If Claude isn't sure a fact is right, it marks it `[CHECK]` for me.
- **Never invent my experiences.** If the story needs a detail I haven't given (a time, a number, what I felt), Claude writes `[YOUR DETAIL: …]` instead of making it up.

---

## 6. LinkedIn vs X versions

Always two separate versions. X is not a cut-down LinkedIn.

| | LinkedIn article | X version |
|---|---|---|
| Tone | Conversational but complete | Punchier, more opinion, faster |
| Opening | Scene or story, can take 3–4 lines | Result or claim in line 1 |
| Structure | Headings, short paragraphs, 1–3 visuals | Lots of line breaks, one idea per block |
| Hashtags | Max 2, at the end | None |
| Links | In the body is fine | Link in the reply / last tweet, not the first |
| Ending | Specific question | Specific question or a one-line challenge |

Plus a **LinkedIn post to share the article** (3–6 lines, stands alone, link at the end) and a **teaser tweet** for X. These follow POSTS_PLAYBOOK rules.

---

## 7. Feeding Phase 2 (the posts)

The article is written before any post, so it has to hand Phase 2 good raw material. While writing, Claude marks spots in two groups:

```
Build-up material (tease, never reveal):
[BUILD-UP: the problem / the itch]
[BUILD-UP: a surprising or contrarian claim]
[BUILD-UP: behind-the-scenes moment — draft, failed attempt, notes]

Follow-up material (zoom in after publishing):
[FOLLOW-UP: best standalone idea]
[FOLLOW-UP: the mistake]
[FOLLOW-UP: visual / cheatsheet]
```

Claude also writes down **the main answer**: the one thing build-up posts must never give away.

After the article, Claude lists all of this so Phase 2 starts from real material instead of guesses.

---

## 8. Output format

Claude hands over the article in this shape:

```
## Article: <title>
Type: <from section 1>    The one idea: <one line>
Named model: <if any>

### Title options
1. …
2. …
3. …

### LinkedIn version
<full article>

### X version
<full article or thread>

### Share post (LinkedIn)
<3–6 lines>

### Teaser (X)
<under 280 chars>

### Visuals needed
- <where in the article> — <what it shows> — <screenshot I need to take / diagram to make>

### Open items for me
- [YOUR DETAIL: …]
- [CHECK: …]

### Material for Phase 2
- Main answer (build-up posts must not reveal): <one line>
- Build-up material: <the marked spots from section 7>
- Follow-up material: <the marked spots from section 7>
```

---

## 9. Claude's checklist before handing over a draft

- [ ] One article type picked; it is **not** a doc summary
- [ ] The first 2 lines could not be on anyone else's article
- [ ] At least one personal moment (failure, surprise, decision) with real detail
- [ ] At least one number, screenshot or code snippet from my own work
- [ ] The one idea can be retold in one sentence
- [ ] There's an honest part: a mistake, a limit or a trade-off
- [ ] Passes the read-aloud test; nothing from either ban list
- [ ] No invented facts, studies, numbers or experiences (gaps marked `[YOUR DETAIL]` / `[CHECK]`)
- [ ] At least 1 visual planned, first one in the top third
- [ ] Ends on a specific question, not "Thoughts?"
- [ ] Separate LinkedIn and X versions, plus share post and teaser
- [ ] Build-up and follow-up material marked, main answer written down for Phase 2

---

## 10. After publishing: learn from it

When I paste back results (views, likes, comments, bookmarks, best comment), Claude adds one row to my tracker:

```
| Article | Type | Hook type | Named model? | Visuals | Views | Saves | Comments | What worked | What I'd change |
```

Every few campaigns, Claude looks across the rows and tells me which article types and hooks are working for **my** audience, so these rules can change based on my own data, not general advice.
