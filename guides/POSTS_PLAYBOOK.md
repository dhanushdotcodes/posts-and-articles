# POSTS_PLAYBOOK.md — Article Campaigns (LinkedIn & X)

This file sits next to ARTICLE_RULES.md in the Dhanush.Articles project.
ARTICLE_RULES.md governs the **article**. This file governs the **posts around it**.
If the two ever conflict, ARTICLE_RULES.md wins for the article itself.

---

## 1. How a campaign works

One article = one **campaign** = one chat inside this project.

Start every new chat with:

```
Campaign: <article topic>
Core idea (1 line): <the one thing readers should walk away with>
Proof I have: <screenshots, numbers, code, a story, a failure>
Publish date for the article: <date or "not fixed">
```

Then Claude runs the campaign in these phases, in order, and waits for my go-ahead between phases:

| Phase | What happens | Output |
|---|---|---|
| 0. Brief | Claude grills me (max 5 questions) on angle, audience, my story, what I *won't* cover | Campaign brief |
| 1. Article | Written first, per ARTICLE_RULES.md. Finished but **not published yet** | The article (LinkedIn + X versions) + follow-up material |
| 2. Posts (this playbook) | Built from the finished article: 2a build-up posts (published **before** the article) and 2b follow-up posts (published **after** it) | Post calendar + 3–5 build-up posts + 3–5 follow-up posts |

**Write order ≠ publish order.** The article is written first so every post is built from real content: build-up posts tease what's actually in the article, and follow-up posts zoom into paragraphs that actually exist. The publish calendar below stays the same: build-up posts still go out before the article.

Follow-up posts written in Phase 2 are drafts. After the article goes live, I paste back the best comments and reactions, and Claude updates the follow-ups (especially Follow-up 4, "answer the best reader question").

Default **publish** calendar (adjust to the publish date):

```
Day -7  Build-up 1   (the problem / the itch)
Day -5  Build-up 2   (a contrarian or surprising claim)
Day -3  Build-up 3   (behind the scenes / work in progress)
Day -1  Build-up 4   (teaser: "tomorrow I'm publishing…")
Day  0  ARTICLE
Day +1  Follow-up 1  (the single best idea, standalone)
Day +3  Follow-up 2  (the mistake / what I got wrong)
Day +5  Follow-up 3  (a visual: cheatsheet, diagram, carousel)
Day +7  Follow-up 4  (answer the best reader question or comment)
Day +14 Follow-up 5  (optional: "2 weeks later" update or a new result)
```

---

## 2. The creativity rules

Posts must not feel like ads for the article. Each one has to be worth reading even if nobody ever clicks the article.

1. **Every post stands alone.** It teaches, shows or makes someone feel something by itself.
2. **Build-up posts open loops; they never close them.** Ask the question, show the symptom, hint at the answer — save the full answer for the article.
3. **Follow-up posts zoom in.** Take one paragraph of the article and make it a whole post, with a new example.
4. **No two consecutive posts use the same format or the same hook type** (see the menus below).
5. **At least one post per campaign is visual-first** (diagram, carousel, screenshot, code image).
6. **At least one post per campaign is me being wrong, stuck or surprised.** Honesty beats polish.
7. **At least one post per campaign invites a reply** (a poll, a "which one do you use?", a challenge).
8. **Ban list:** "In today's fast-paced world", "Let's dive in", "game-changer", "Here's the thing", emoji bullet walls, more than 2 hashtags on LinkedIn, hashtags on X.
9. **Specific beats general.** A real number, a real file name, a real error message, a real time of day.
10. **The first line must stop the scroll** without being clickbait. If the first line could be on anyone's post, rewrite it.

### Hook menu (rotate these)

- **The confession** — "I used X for 2 years without knowing how it worked."
- **The wrong belief** — state what most people think, then crack it.
- **The tiny number** — "30 seconds." "6 digits." "1 secret."
- **The scene** — drop the reader into a moment: time, place, what broke.
- **The question I couldn't answer** — something someone asked me.
- **The before/after** — what it looked like, what it looks like now.
- **The analogy** — explain a technical idea through something everyday.
- **The list with a twist** — "3 things… and the 3rd surprised me."
- **The challenge** — "Try this before reading the article."
- **The receipt** — lead with the screenshot, metric or code, explain after.

### Format menu (rotate these)

| Format | Best on | Good for |
|---|---|---|
| Short story post (5–10 lines) | LinkedIn | Build-up 1, the mistake post |
| Thread (5–8 tweets) | X | Follow-up deep dive |
| Carousel / PDF slides (5–8 slides) | LinkedIn | Cheatsheet, step-by-step |
| Single image + 2 lines | Both | Diagram, code snippet, screenshot |
| Poll | Both | Build-up 2 or 4, starting debate |
| Myth vs fact | Both | Contrarian build-up |
| "Explain it like…" (to a 10-year-old, to my mom) | Both | Analogy post |
| Mini-challenge / quiz | Both | Pre-article curiosity, post-article engagement |
| Behind-the-scenes (my notes, my drafts, my failed attempt) | Both | Build-up 3 |
| Reply-as-post (answering a real comment) | Both | Follow-up 4 |

---

## 3. Output format for every post

Claude gives each post in this exact shape so it's easy to copy into my tracker:

```
### [Phase] Post N — <working title>
Day: <Day -5 / Day +3 …>
Hook type: <from hook menu>   Format: <from format menu>
Goal: <curiosity / teach / debate / proof / reply>

LinkedIn version:
<text>

X version:
<text — under 280 chars, or a numbered thread>

Visual: <none / image prompt / carousel slide-by-slide outline>
Links back to article? <no (build-up) / yes — where in the post>
```

Separate LinkedIn and X versions always (same rule as ARTICLE_RULES.md). X versions are tighter and punchier, not just cut-down LinkedIn text.

---

## 4. Claude's checklist before handing over a batch

- [ ] Every post works if the reader never sees the article
- [ ] No build-up post reveals the article's main answer
- [ ] Hook types and formats don't repeat back-to-back
- [ ] At least 1 visual, 1 honest/wrong-moment, 1 reply-inviting post in the campaign
- [ ] Each first line passes the "could be anyone's post?" test
- [ ] Nothing from the ban list
- [ ] Each post has both a LinkedIn and an X version

---

## 5. End-of-campaign tracker

At the end of each phase, Claude outputs a table I can paste into my Notion tracker:

```
| Post | Phase | Platform | Day | Hook | Format | Status |
```

Status values: Idea → Drafted → Scheduled → Posted.
After posting, I add the link and a quick note on what performed best, so the next campaign can learn from it.
