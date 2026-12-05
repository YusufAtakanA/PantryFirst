# Research plan (one page) – PantryFirst

## 1. The decision that needs knowledge
What should PantryFirst's core feature be: (a) recipe suggestions from what is at home, or (b) making the "use first" food visible and reminding the student before it goes off? And how should food get into the app: a full inventory, or only a few items typed in when it is time to cook?

## 2. Research questions and the assumptions behind them

1. When students threw food away recently, what happened to that food between buying it and binning it: was it forgotten, bought or cooked in too large an amount, or left because they did not know what to make with it? (Decides whether the core feature is use-first visibility and reminders or recipe matching.)
2. How do students currently know what food they have at home, and how much effort do they put into keeping track of it? (Decides the input model: a full inventory versus a few items entered at the moment of cooking.)
3. On a recent weeknight after classes, how much time, energy and which equipment did students actually have when they decided what to eat? (Decides the time and equipment filters and the default time limit.)
4. How did students choose between cooking and ordering on a recent weeknight, and what tipped the decision? (Decides how suggestions are framed: effort, cost, appeal.)
5. How do students decide whether food near or past its date is still okay to eat? (Decides whether and how to show use-by versus best-before tags.)

| Assumption | Desk-research verdict | Why |
|---|---|---|
| A1 Students throw food away mainly because they don't know what to cook with it | **weakened** | Student-specific studies and surveys (St Andrews diary, UK interviews, Polish survey, dorm study, NZ fridge ethnography) put forgetting, not using food in time, cooking or buying too much, and disliking the food ahead of not knowing what to cook. 'Lack of ideas' was a minority reason (5-21%) where it was asked. Some students do say food sits unused because they don't know what to do with it, and 'deciding' is a strong pain in mostly non-student forums. A1 looks like a partial cause, not the main one. |
| A2 Students have a kitchen and cook several times a week | **mixed** | One UK survey says most students cook from scratch at least weekly and some cook most days. Another says students who moved away cook about two days in seven. Many hall residents have only a microwave and a shared or mini fridge, or live in catered halls. A2 holds for a subset (self-catered, off-campus) only. |
| A3 Students will take the time to enter their groceries into an app | **weakened** | Many reviewers of pantry and expiry apps abandon them over entry and upkeep effort, and scanning misses produce and leftovers. Only a motivated minority with fast scanning persist. Some people do type a short list of fridge contents at the moment they want a meal. No source tested students directly. |
| A4 Students have about 30 minutes to cook on weeknights | **mixed** | Time and especially energy after class are widely reported as limited, and college commitments override planned cooking time. One student says most meals take 30-60 minutes. Some students shift cooking to weekend batch prep instead. No source confirms a typical 30-minute window, and energy may matter more than minutes. |
| A5 Too many recipe choices make deciding harder | **mixed** | Users report thousands of weakly matched results, rotate a few meals to avoid deciding, and favour apps that limit suggestions. But a meta-analysis finds no average choice-overload effect, and users of curated apps complain about too few, repeated or irrelevant recipes. Relevance and filtering seem to matter more than raw quantity. |
| A6 Food past its use-by date is unsafe; people confuse use-by and best-before | **mixed** | The safety half is supported: the UK FSA says use-by is a safety limit that the sniff test cannot judge. On confusion, population surveys show many don't understand the labels and one UK study found only half of students knew the difference, but another student survey found most understood. People also bin food at the date or by its looks regardless. |

## 3. Participants (described by the task)
University students who cook for themselves at least sometimes (self-catered halls, shared flat or student house) and threw food away in the last two weeks. Include one student from halls with limited equipment if possible. Aim for 3 participants (at least 1 is required).

## 4. Method, time frame, data handling
- **Method:** desk research (done: see `02-desk-research-notes.md`) + 1–3 semi-structured interviews of about 20–30 minutes, recalling the last concrete weeknight dinner and the last time food was thrown away. If possible, a short contextual look at the fridge (with permission).
- **Time frame:** interviews this week, before the homework deadline.
- **Data handling:** notes are anonymous (P1, P2…, no names or contact details). Audio only with separate, explicit consent. No health, diet or financial details are written down. Only I can access the notes, and they are deleted at the end of the semester.

## 5. What counts as enough evidence
If the same reason for throwing food away appears in at least 2 of 3 interviews **and** matches a strong desk-research group, it drives the next design step. With only 1 interview, treat findings as signals and keep marking them as assumptions.

---

# Interview guide (semi-structured)

Rules from Chapter 2: ask about the **last concrete occasion**, use open questions, no compound questions, careful with "why?", do not explain or pitch the app, use silence, do not correct the participant.


### Introduction and consent
- Thanks for taking part. I'm learning how students handle food and dinner on weeknights, and there are no right or wrong answers. Is it okay if I take notes or record audio? You can skip any question or stop at any time.

### Warm-up
- Can you tell me a bit about where you live and who you share the kitchen and fridge with?
- What does a typical weekday evening look like for you after classes?

### Main part
- Think about the last weeknight you ate dinner at home or ordered in. Can you walk me through what happened, from getting home to eating?
- On that evening, how did you decide what to eat? What options went through your mind?
- Tell me about the last time you threw food away. What was it, and what happened to it from when you bought it until it went in the bin?
- How do you usually know what food you have at home right now? If you can, show me (fridge, notes, photos, anything).
- The last time you looked for a recipe or meal idea (app, website, video, chatbot, a friend), what did you do and how did it go?
- The last time you found something near or past its date, how did you decide what to do with it?
- What equipment did you use the last time you cooked, and was there anything you wanted to make but couldn't? Why?

### Closing
- Is there anything about cooking or food at home that we haven't talked about that you think is important?
- Is there anything you would like to ask me, or anyone you think I should also talk to about this?

---

# Interview summary template (fill in after the interview)

- **Participant:** P1 – relevant, anonymised background (e.g. "2nd-year student, shared flat, cooks 2–3 times a week")
- **Date / length / method:**
- **Questions asked:** (list them)
- **Important answers:** (write quotes word for word, mark them Quote)
- **What I saw:** (Observation)
- **What I think it means:** (Interpretation, a hypothesis)
- **Lessons drawn / which assumption it supports or weakens:**
