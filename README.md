# Locks, Keys, and Machines That Think

A 14-lecture spoken course in cybersecurity for CEOs of small and medium-sized businesses, voiced with Gemini TTS and published as a private podcast feed. The build follows the AI News Digest setup.

- `scripts/lectureNN.txt`: lecture scripts (clean text). `lectureNN.json`: episode title and description
- `data/pronunciation.json`: respellings applied only to the text sent to TTS (see `PRONUNCIATION.md`)
- `data/glossary.json`: the 252 course terms, with the lecture each is taught in
- `guides/`: companion PDFs (one per lecture, plus the Course Guide and Glossary), published next to the audio
- `tools/build.py`: Gemini TTS (gemini-3.8-flash-tts, voice Charon) + Whisper QA + RSS feed
- `.github/workflows/build.yml`: runs on push and daily at 1:30 am Mountain. Gemini Tier 1 allows only 100 TTS requests per day, so each run uses at most 80 per key, caches finished chunks, publishes what's done, and continues the next day. Optional extra secrets `GEMINI_API_KEY_2` / `GEMINI_API_KEY_3` (keys from *other* Google Cloud projects, which have their own daily quota) speed this up.

## One-time setup
1. Create this repo on GitHub (e.g. `ghelmstetter/cybersecurity-primer`) and push these files to `main`.
2. Settings → Secrets and variables → Actions → add `GEMINI_API_KEY`. The key from ai-news-digest works.
3. Settings → Actions → General → Workflow permissions → **Read and write**.
4. Settings → Pages → deploy from branch `gh-pages` / root. The branch appears after the first run.
5. If the repo name differs, set `BASE_URL` in `tools/build.py`.

Feed: `https://lockskeysmachines.github.io/feed.xml` (published from this repo's build to the lockskeysmachines.github.io repo using the SITE_TOKEN secret). It is hidden from podcast directories (`itunes:block`), so add it to your podcast app by URL.

## Re-voicing a lecture
Add its number to `redo.txt` and push, or run the workflow manually with `redo` = `3,7`.

## Local test without the API
`FAKE_TTS=1 MAX_LECTURES=1 python3 tools/build.py` builds silent audio and a feed in `site/`.

## Season 2: weekly briefings and alerts

News episodes live in `scripts/news/` and are voiced by the same build into `episodes/news/` on the same feed. Scheduled tasks follow `NEWS.md`: a weekly briefing every Monday (ready by 6 am Mountain) and a daily alert check that publishes only when something big happens.

## Season 3: Deep Dives

New long-form lectures on topics beyond the course, one a week on Wednesdays, produced the week they air. Scripts in `scripts/deepdives/` (ddNN.txt, .json, .guide.json for the companion PDF built by `tools/deepdive_pdf.py`). Procedure in `DEEPDIVE.md`; topic backlog in `data/deepdive_topics.md`.
