# Course videos (explainer-video skill, existing-audio mode)

Each lecture's video uses the lecture's published MP3 as narration (no new TTS).

Per lecture (example: l00):
1. `python3 tools/whisper_words.py lecture00.mp3 l00/lecture00.words.json` (word timestamps)
2. Write `l00/course.json` (scenes whose `text` fields, joined, equal the script; `build_course.py` asserts this)
3. `python3 tools/align_existing.py lecture00.mp3 l00/lecture00.words.json` cuts audio/<scene>.wav and writes timing.json (exact phrase times)
4. `python3 tools/early_first.py` (first element on screen early when a scene's first reveal is 8+ s in)
5. `python3 tools/render2.py preview`, check the grids, then `python3 tools/render2.py video "Lecture 00 ....mp4"`

Run from a working folder containing tools/* plus course.json and timing.json. Finished videos go to Dropbox /Obsidian/Bozeman/Outputs/Cybersecurity Primer/ (not git).
