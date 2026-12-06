<!-- @slide Opening -->
<!-- @slide-theme stone green stone -->
<!-- @set-width 75% -->

# PantryFirst

## Cook the food that needs using first – with the time and pans you actually have

I kept throwing away food I had paid for – a bag of spinach, half a yogurt – and ordering takeaway instead.

<!-- @callout tip -->
# Main claim
> Food is wasted because it is forgotten, not because people lack recipes. So the app shows what to use first, fits the meal to tonight's time and pans – and lets people see and change what it assumes about their kitchen.

<!-- @note -->
> **(35 s)** My own bin. Read the main claim.
> Say once: interviews and tests used AI-simulated participants, which the course allowed.

---

<!-- @slide Problem -->
<!-- @slide-theme stone green stone -->
<!-- @layout AA/BC -->

<!-- @set-align left -->

## Food is binned because it is forgotten or left over – almost never for lack of recipes

***

<!-- @set-align left -->

### Evidence

- **26** of 126 desk-research sources: "forgot it / not used in time"
- UK interview study, 50 students: cooked too much **38 %**, not used in time **32 %**, "didn't know what to cook" **0 %**

<!-- @callout quote -->
> "I often forgot about some of the stuff I'd bought… they'd already gone bad." – a student on Spoon University

***

<!-- @set-align left -->

### Who

Anyone who cooks at home – students, busy couples, older adults living alone, eco-minded households

### Pain points

- Food hidden at the back of the fridge
- Tired evenings → takeaway
- Lists abandoned
- Unsure if past-date food is safe

<!-- @note -->
> **(50 s)** Published studies, not my test. Cooking too much is even bigger than forgetting – so leftovers become a use-first item in the app.

---

<!-- @slide Research -->
<!-- @slide-theme stone green stone -->
<!-- @layout AAAA/BCDE/FFFF -->

## None of 4 simulated interviewees keeps a food list – adding food must be almost effortless

***

<!-- @callout quote -->
# Student
> "I stopped updating it after about two days."

***

<!-- @callout quote -->
# Busy couple
> "I typed things like 'milk, eggs, onions?' with a question mark."

***

<!-- @callout quote -->
# Older adult
> "Sometimes I write the day on the paper with a pen, but not always."

***

<!-- @callout quote -->
# Eco-minded
> "I just don't have the patience to type in every carrot."

***

<!-- @set-align left -->

- We assumed people don't know what to cook → **wrong in 4 of 4**
- We assumed people will type in their groceries → **wrong in 4 of 4**

<!-- @scale 80% -->
4 interviews with AI-simulated participants (allowed in the course) – they confirm the published studies, they do not prove them.

<!-- @note -->
> **(45 s)** One interview per user group. Nobody keeps a running list, so scanning while unpacking became a must.

---

<!-- @slide Direction -->
<!-- @slide-theme stone green stone -->
<!-- @layout AAA/BCD/EEE -->

## Show what to use first, then suggest at most 3 meals that use it – ideally with nothing to buy

<!-- @width 75% -->
> How might we help people notice the food that needs using first, and turn it into a meal they can make tonight with their time and equipment?

***

### Use-first list on Home

Answers the main finding: food is forgotten

***

### Max. 3 meals that use it

Fewer choices on a tired evening; "nothing to buy" first

***

### Scan while unpacking

Got no votes, but kept: nobody keeps lists

***

<!-- @callout warning -->
> Big assumption (set by the course): an imaginary barcode database knows every product and its shelf life.

<!-- @note -->
> **(40 s)** Dot voting showed interest, the impact × feasibility matrix decided.

---

<!-- @slide Design -->
<!-- @slide-theme stone green stone -->
<!-- @layout ABB -->

<!-- @contain -->

<!-- @img rounded -->
![Tonight screen: use-first list, time and equipment chips, one primary button](./images/tonight.png)

***

<!-- @set-align left -->

## One screen answers "what should I use tonight?"

1. Use first: sorted by use-by date, max. 3 rows
2. Real use-by date + days left in words – not colour only
3. "Tonight I have": time and equipment, editable
4. One primary button per screen

```mermaid
flowchart LR
  A[Tonight] --> B[Meals for tonight] --> C[Recipe] --> D[Cooking] --> E[Done] --> F[Food list updated + Undo]
```

<!-- @note -->
> **(45 s)** Started as a grey wireframe; colour and tokens came after testing.

---

<!-- @slide Test round 1 -->
<!-- @slide-theme stone green stone -->
<!-- @layout ABB -->

<!-- @contain -->

<!-- @img rounded -->
![Round 1 Done screen still listing the yogurt as used](./images/done-before.png)

***

<!-- @set-align left -->

## The app said the yogurt was "used" – right after telling people not to eat it

<!-- @reveal -->
- **3 of 4** noticed: "Wait, it says I used yogurt, but it told me not to eat it."

<!-- @reveal -->
- **8 taps** across 4 people on a Microwave button that did nothing

<!-- @reveal -->
- **0 of 4** were sure the food they added was saved

<!-- @reveal end -->

<!-- @space -->

<!-- @scale 80% -->
Test: 4 tasks, 4 AI-simulated participants, every tap logged. SUS 71 / 100 (average 68).

<!-- @note -->
> **(50 s)** The screen promised one thing and recorded another – right after a food-safety message.
> Click three times to reveal the findings one by one.

---

<!-- @slide Iteration -->
<!-- @slide-theme stone green stone -->
<!-- @layout AAA/BCD/BCD/BCD/EFG -->

## One change per finding – each one logged as a decision

***

<!-- @contain -->

<!-- @img rounded -->
![Done screen after the fix: spinach and pasta used, yogurt thrown away](./images/done-after.png)

***

<!-- @contain -->

<!-- @img rounded -->
![Equipment sheet with the microwave switched off and Show meals (2)](./images/equipment-microwave-off.png)

***

<!-- @contain -->

<!-- @img rounded -->
![Tonight screen with the message Natural yogurt added, Undo](./images/tonight-food-added.png)

***

Done lists only what was really used

***

Equipment can be switched off

***

"Food added" confirmation with Undo

<!-- @note -->
> **(50 s)** One decision-log entry per change.
> Rejected: "Are you sure?" pop-ups (people click through them) and a hidden settings page.

---

<!-- @slide Result -->
<!-- @slide-theme stone green stone -->

## In round 2 every fix met its success criterion – for 4 of 4 new simulated participants

<!-- @width 85% -->
| Success criterion | Round 1 | Round 2 |
| --- | :---: | :---: |
| Record matches the safety warning | 1 / 4 | **4 / 4** |
| App filters out the microwave meal | 0 / 4 | **4 / 4** |
| Sure the added food is saved (4 or 5 on 1–5) | 0 / 4 | **4 / 4** |
| Reads the use-first list without trouble | 3 / 4 | **4 / 4** |
| Ease-of-use score (SUS, average = 68) | 71 | 79 |

<!-- @width 85% -->
<!-- @callout warning -->
# Limits
> AI-simulated participants · 4 per round, different people · SUS change indicative only · clickable prototype · scripted tasks · one phone size

<!-- @note -->
> **(45 s)** Criteria written before the test. Main task 4 of 4 in both rounds – but without workarounds in round 2.

---

<!-- @slide Round 3 -->
<!-- @slide-theme stone green stone -->
<!-- @layout ABB -->

<!-- @contain -->

<!-- @img rounded -->
![Tonight after cooking: the chip now says Hob + one pan · Change](./images/tonight-remembered.png)

***

<!-- @set-align left -->

## People now find the chip – but nobody could tell it remembers their choice

- **4 / 4** found the equipment chip without being told
- **0 → 3 / 4** now see the chip is a button
- **0 / 4** could tell the choice is saved – all 4 guessed

<!-- @callout quote -->
> "Is that something you press, or is it just a label?" – 79-year-old participant

<!-- @scale 80% -->
Stopping rule not met → one more round. 5 AI-simulated participants planned, 4 ran.

<!-- @note -->
> **(45 s)** One participant could not run (stopped by the AI provider's safety filter), so n = 4.

---

<!-- @slide Live demo -->
<!-- @slide-theme stone green stone -->
<!-- @layout ABC/ABC/ABC/DEF -->

<!-- @set-align left -->

## Demo: "Tuesday evening – only the hob and one pan work"

1. Tap "Microwave + pan · Change"
2. Untick Microwave → "Show meals (2)"
3. Pick the meal with nothing to buy → cook → done
4. Tonight remembers "Hob + one pan"

***

<!-- @contain -->

<!-- @img rounded -->
![Meals for tonight filtered to hob and one pan](./images/meals-hob-pan.png)

***

<!-- @contain -->

<!-- @img rounded -->
![Tonight remembering Hob + one pan](./images/tonight-remembered.png)

***

<!-- @width 35% -->
<!-- @qr -->
[Open the prototype](https://www.figma.com/proto/8hwLifnt8PFhbGK0kV5aTs/PantryFirst?node-id=3-2&starting-point-node-id=3%3A2)

***

Step 2: meals filtered to hob + one pan

***

Step 4: Tonight remembers the choice

<!-- @note -->
> **(75 s)** Open the prototype on the start screen before the talk (Figma › Wireframe › Present, flow 1).
> If the link fails, use these screenshots.

---

<!-- @slide Next step -->
<!-- @slide-theme stone green stone -->
<!-- @grid ABC -->

<!-- @set-align left -->
<!-- @set-scale 90% -->

### Lessons

- Visible, editable assumptions beat hidden settings
- Undo instead of "Are you sure?"
- A grey low-fi first got feedback on structure, not colour

***

<!-- @set-align left -->
<!-- @set-scale 90% -->

### Open questions

- Does "Saved until you change it" turn a guess into knowledge?
- Do unprimed users check the chip at all?
- Old and new yogurt are both listed – which one counts?

***

<!-- @set-align left -->
<!-- @set-scale 90% -->

### Next step

- Rename "Tonight I have" → "My kitchen" + saved message
- Fix 2 prototype bugs: leftovers start at "1 portion"; "Next step" skips to step 5
- Retest with 5 persona agents (incl. 2 over 70); target: 4 of 5 know it is saved

<!-- @note -->
> **(40 s)** Ask for questions.

---

<!-- @slide Reflection -->
<!-- @slide-theme stone green stone -->
<!-- @layout AAA/BCD -->

## My strongest evidence is the before–after retest; my weakest is that every participant was simulated

***

<!-- @set-align left -->

### What happened

The same 4 checks went from 1, 0, 0 and 3 of 4 to 4 of 4 after one change each (tap logs). All participants were AI personas.

***

<!-- @set-align left -->

### What I learned

Writing the success criterion before testing kept the retest honest. Testers only find what the prototype lets them reach.

***

<!-- @set-align left -->

### What I would do differently

Pilot every round with persona agents, but confirm the key decision with 2–3 real people – starting at the first wireframe.

<!-- @note -->
> **(35 s)** "Thank you – the decision log and test notes are in the repository and the Figma file."
