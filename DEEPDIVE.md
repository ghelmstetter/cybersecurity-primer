# Deep Dive procedure (Season 3)

One new long-form lecture a week, published **Wednesday by 6 am Mountain**, on a topic the 14-lecture course didn't cover (or covered only in passing) and that matters now. Each is produced the week it airs, never ahead of time, so it reflects the latest facts. Same narrator, same feed, same standards as the course.

Audience: chief executives of small and medium-sized businesses (roughly 10 to 500 people) without a dedicated security team. Not technical, but smart and busy.

## The bar

A deep dive must be **as important and substantive as the course lectures**. It must change a decision a CEO makes or an exposure they own, and need 45+ minutes to do justice. No filler, no padding, no rehash of the course. If you can't find a topic that clears this bar, say so in the summary and publish nothing; that is better than a weak episode.

## 1. Choose the topic

1. Read `data/deepdive_topics.md` (the backlog, including candidates the weekly briefings flagged) and `scripts/deepdives/*.json` (what's already aired).
2. Check the news since the last deep dive (Gmail `label:"cyber news"` for the past 7–10 days, plus web search). Prefer a backlog topic that the news has made timely, or a new topic the news has made urgent.
3. Skim the course lectures that touch the topic (`scripts/lectureNN.txt`; titles in `scripts/lectureNN.json`) so you go **deeper than the course, never repeat it**. Refer back to them by number ("In Lecture Six we covered the first six hours of a ransomware attack; this time we go further.").
4. Teardowns of a real, well-documented incident (start to finish, where each defense would have stopped it, lessons for a 100-person company) count as deep dives, at most one in four.

## 2. Research

Research thoroughly from primary and reputable sources: government agencies (CISA, FBI, NIST, state attorneys general, regulators), court filings, company disclosures and post-incident reports, insurers' and incident-responders' annual reports, and established security journalism. Get current figures and their dates. Laws and rules vary by state and change: be precise about where and when something applies, and say when the listener should check with their own lawyer, insurer or accountant. Keep notes of what each claim rests on, for the companion guide's reading list.

## 3. Write `scripts/deepdives/ddNN.txt` (next number, two digits)

- **6,500 to 7,500 words** (about 45 to 55 minutes at the narrator's pace).
- Line 1: `Deep Dive <Number in words>. <Title>.`
- Opening: "Welcome to a Deep Dive, a long-form lecture on a topic that has become too important to leave out of the course." Then why it matters now.
- Sections exactly in the course style: `Part One. <Title>.` paragraphs, `* * *` between major movements. Open with a concrete story or scenario. Include at least one realistic composite scenario for a small or medium business, with names that are clearly illustrative.
- Toward the end, these sections (same names as the course): `Part N. In the Boardroom.` (numbered questions and actions: "One. ...", "Two. ..."), `Part N. In Review.` (five key ideas: "First, ...", "Second, ...", "Third, ...", "Fourth, ...", "And fifth, ..." plus "If you do one thing this week, ..."), `Part N. Words to Know.` (each term on its own paragraph: "Term. Plain-language definition.").
- Close: "Thank you for listening." No teaser for a specific next topic (it isn't chosen yet).
- **Written for the ear:** no URLs, markdown, bullets, tables or emoji. Paragraphs separated by blank lines. Explicit dates only; never "today", "yesterday", "this week", "this year", "recently", "as I record this". Spell numbers for the ear where ambiguous ("twenty twenty-six", "four point eight million dollars").
- **Acronyms:** write them normally; the build respells them using `data/pronunciation.json`. Add an entry there for any new acronym or name that could be misread (dotted letters for spelled acronyms, e.g. `"RTO": "R.T.O."`; respelling for word-like ones).
- Unlike the weekly briefing, citing sources on air is fine where it adds credibility ("The FBI's twenty twenty-five Internet Crime Report found ...").
- Educational, not legal, insurance or financial advice; say so once where relevant, without hedging every sentence.

## 4. Write the metadata

- `scripts/deepdives/ddNN.json`: `{"title": "Deep Dive N: <Title>", "description": "<2-3 sentences: what it covers and what the listener will be able to do>", "pubdate": "<the Wednesday, 13:00:00Z, ISO 8601, e.g. 2026-12-23T13:00:00Z>"}`.
- `scripts/deepdives/ddNN.guide.json` (the companion PDF is built from this):
  `{"key_ideas": [5 sentences], "cases": ["Story or case (year)", ...], "boardroom": [the numbered questions and actions], "do_this_week": "...", "terms": [{"term": "...", "aka": "", "def": "..."}], "reading": ["Name of source: domain.org/path", ...], "as_of": "<Month D, YYYY>"}`.
  Terms and definitions must match the Words to Know section. Reading list: 3 to 6 authoritative, free sources you actually used.

## 5. Update the backlog

In `data/deepdive_topics.md`, move the topic to "Aired" with its number and date, and add any new candidate topics you came across.

## 6. Publish

1. `git add -A && git commit -m "Deep Dive NN: <title>" && git push origin main`. The GitHub Action builds the companion PDF, voices the lecture with Gemini TTS (checking every paragraph and retrying bad ones), and publishes it as a Season 3 episode at https://ghelmstetter.github.io/cybersecurity-primer/feed.xml. A full lecture takes 1 to 2 hours to voice.
2. If the daily voice budget runs out partway, the build stops and finishes on the next run (finished paragraphs are cached). In that case, after 08:00 UTC the next day, run `gh workflow run build.yml` to resume (GitHub's own schedule fires unreliably).
3. Wait and check (poll every 10 minutes, up to about 2.5 hours): `git fetch origin gh-pages && git show origin/gh-pages:feed.xml | grep deepdive-ddNN`, and `gh run list --limit 3`. Read the QA report `git show origin/gh-pages:qa/deepdive-ddNN.txt` and report its first line (length and pace) and any WARNING lines.
