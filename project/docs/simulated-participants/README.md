# Simulated participants (AI personas) – HW2, HW4, HW5, HW7, HW8

The course allows AI-simulated participants. Every result here is a **signal, not real-user evidence**, and is labelled "simulated" on the boards.

| Homework | What was simulated | Agents | Where it is on the boards |
|---|---|---|---|
| HW2 | 4 semi-structured interviews (student, busy couple, older adult, eco-minded) + Q/O/I extraction | 4 + 4 | FigJam › Homework2 › "Interview notes" section |
| HW4 | Dot voting by 3 classmates (4 dots each) | 3 | FigJam › Homework4 (red dots + reason stickies) |
| HW5 | Open card sort, 21 cards, 3 participants | 3 | FigJam › Homework5 › card sort + green label notes on sitemap |
| HW7 | Informal prototype trial (1 student) + note-taker | 2 (+1 blocked run) | Figma › "Homework 7 – Prototype trial" |
| HW8 | Usability test, 4 participants × 4 tasks + SUS, note-takers, findings | 4 + 4 + 1 | Figma › "Homework 8 – Usability test" |
| HW9 | Round-2 retest of the fixes (4 new participants, criteria C1–C4), note-takers, round comparison | 4 + 4 + 1 | Figma › "Homework 9 – Decision log & results" (`tap2.py`, `tap-logs-round2/`) |
| HW10 | 2 classmates watch the 12-slide presentation (slide images + timing) and give feedback | 2 | Figma › "Presentation" (appendix frame below the slides) |
| HW9 next step | Round 3: equipment chip "· Change" + remembered choice (D5), unprompted task. 5 planned; P12 was blocked twice by the AI safety filter, so n = 4 | 5 + 4 + 1 | Same page, section 4 (`tap3.py`, `tap-logs-round3/`) |

How the prototype tests worked: `prototype-simulator-tap.py` mirrors the Figma prototype links. A participant agent saw one screen PNG at a time and "tapped" by visible text. Every tap was logged with a timestamp in `tap-logs/`.

`agent-screenshots/` holds the screenshots placed on the boards. They are rendered from the real agent run logs: agent id, UTC timestamps, every tool call (tap / screen opened) and the returned result.
