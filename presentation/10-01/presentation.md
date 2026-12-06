<!-- @slide Opening -->
<!-- @slide-theme stone green stone -->

<!-- @set-width 70% -->

# PantryFirst

## Cook what needs using first – with the time and pans you have

<!-- @callout tip -->
# Main claim
> Food is wasted because it is forgotten – not because people lack recipes.

<!-- @note -->
> **(35 s)** I kept throwing away food I had paid for – a bag of spinach, half a yogurt – and ordering takeaway instead.
> So the app shows what to use first, fits the meal to tonight's time and pans, and lets people see and change what it assumes about their kitchen.
> Say once: interviews and tests used AI-simulated participants, which the course allowed.

---

<!-- @slide Problem -->
<!-- @slide-theme stone green stone -->
<!-- @layout AAA/BCD/BCD/BCD collapse -->

## Food is binned because it is forgotten – not for lack of recipes

***

# 26 / 126

desk-research sources name "forgot it / not used in time"

***

# 38 %

of 50 UK students cooked too much – 32 % didn't use food in time

***

# 0 %

said "I didn't know what to cook"

<!-- @note -->
> **(50 s)** Published studies, not my test. Cooking too much is even bigger than forgetting – so leftovers become a use-first item in the app.
> Who: anyone who cooks at home – students, busy couples, older adults living alone, eco-minded households.
> Pain points: food hidden at the back of the fridge, tired evenings → takeaway, lists abandoned, unsure if past-date food is safe.

---

<!-- @slide Research -->
<!-- @slide-theme stone green stone -->

## None of 4 interviewees keeps a food list

<!-- @width 80% -->
<!-- @scale 90% -->
| User group | What they said |
| --- | --- |
| Student | "I stopped updating it after about two days." |
| Busy couple | "I typed things like 'milk, eggs, onions?' with a question mark." |
| Older adult | "Sometimes I write the day on the paper with a pen, but not always." |
| Eco-minded | "I just don't have the patience to type in every carrot." |

**→ Adding food must be almost effortless: scan while unpacking**

<!-- @note -->
> **(45 s)** One interview per user group, AI-simulated participants (allowed in the course) – they confirm the published studies, they do not prove them.
> Two assumptions were wrong in 4 of 4: that people don't know what to cook, and that people will type in their groceries.

---

<!-- @slide Direction -->
<!-- @slide-theme stone green stone -->
<!-- @layout AAA/BCD/BCD collapse -->

## Show what to use first – then at most 3 meals that use it

***

### 1. Use-first list

On Home, sorted by use-by date

***

### 2. Max. 3 meals

"Nothing to buy" first

***

### 3. Scan while unpacking

Nobody keeps lists

<!-- @note -->
> **(40 s)** How might we help people notice the food that needs using first, and turn it into a meal they can make tonight with their time and equipment?
> Dot voting showed interest, the impact × feasibility matrix decided. Scanning got no votes but was kept, because nobody keeps lists.
> Big assumption set by the course: an imaginary barcode database knows every product and its shelf life.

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

- Use first: max. 3 items, by use-by date
- Days left in words – not colour only
- Tonight's time and equipment, editable
- One primary button

```mermaid
flowchart LR
  A[Tonight] --> B[Meals] --> C[Recipe] --> D[Cook] --> E[Done]
```

<!-- @note -->
> **(45 s)** Started as a grey wireframe; colour and tokens came after testing.
> After Done, the food list is updated, with Undo.

---

<!-- @slide Test round 1 -->
<!-- @slide-theme stone green stone -->
<!-- @layout ABB -->

<!-- @contain -->

<!-- @img rounded -->
![Round 1 Done screen still listing the yogurt as used](./images/done-before.png)

***

<!-- @set-align left -->

## The app said the yogurt was "used" – after warning not to eat it

<!-- @reveal -->
**3 of 4** noticed the contradiction

<!-- @reveal -->
**8 taps** on a Microwave button that did nothing

<!-- @reveal -->
**0 of 4** were sure the added food was saved

<!-- @note -->
> **(50 s)** "Wait, it says I used yogurt, but it told me not to eat it."
> Test: 4 tasks, 4 AI-simulated participants, every tap logged. SUS 71 / 100 (average 68).
> Click three times to reveal the findings one by one.

---

<!-- @slide Iteration -->
<!-- @slide-theme stone green stone -->
<!-- @layout AAA/BCD/BCD/BCD/BCD collapse -->

## One change per finding

***

<!-- @contain -->

<!-- @img rounded -->
![Done lists only what was really used](./images/done-after.png)

***

<!-- @contain -->

<!-- @img rounded -->
![Equipment sheet with the microwave switched off](./images/equipment-microwave-off.png)

***

<!-- @contain -->

<!-- @img rounded -->
![Natural yogurt added, with Undo](./images/tonight-food-added.png)

<!-- @note -->
> **(50 s)** Left: Done lists only what was really used. Middle: equipment can be switched off. Right: "Food added" confirmation with Undo.
> One decision-log entry per change. Rejected: "Are you sure?" pop-ups (people click through them) and a hidden settings page.

---

<!-- @slide Result -->
<!-- @slide-theme stone green stone -->

## Round 2: every fix met its success criterion

<!-- @width 80% -->
<!-- @scale 90% -->
| Success criterion | Round 1 | Round 2 |
| --- | :---: | :---: |
| Record matches the safety warning | 1 / 4 | **4 / 4** |
| Microwave meal filtered out | 0 / 4 | **4 / 4** |
| Sure the added food is saved | 0 / 4 | **4 / 4** |
| Reads the use-first list easily | 3 / 4 | **4 / 4** |
| SUS (average = 68) | 71 | **79** |

<!-- @scale 75% -->
AI-simulated participants · 4 per round · clickable prototype · SUS change indicative only

<!-- @note -->
> **(45 s)** Criteria written before the test. Main task 4 of 4 in both rounds – but without workarounds in round 2.
> Limits: different people each round, scripted tasks, one phone size.

---

<!-- @slide Round 3 -->
<!-- @slide-theme stone green stone -->
<!-- @layout ABB -->

<!-- @contain -->

<!-- @img rounded -->
![Tonight after cooking: the chip now says Hob + one pan · Change](./images/tonight-remembered.png)

***

<!-- @set-align left -->

## People find the chip – but can't tell it remembers

**4 / 4** found the equipment chip

**0 → 3 / 4** see the chip is a button

**0 / 4** could tell the choice is saved

<!-- @callout quote -->
> "Is that something you press, or is it just a label?"

<!-- @note -->
> **(45 s)** The quote is from the 79-year-old participant.
> Stopping rule not met → one more round. 5 AI-simulated participants planned; one could not run (stopped by the AI provider's safety filter), so n = 4.

---

<!-- @slide Live demo -->
<!-- @slide-theme stone green stone -->
<!-- @layout AABC -->

<!-- @set-align left -->

## Demo: only the hob and one pan work

1. Tap the equipment chip
2. Untick Microwave
3. Cook the meal with nothing to buy
4. Tonight remembers it

<!-- @width 30% -->
<!-- @qr -->
[Open the prototype](https://www.figma.com/proto/8hwLifnt8PFhbGK0kV5aTs/PantryFirst?node-id=3-2&starting-point-node-id=3%3A2)

***

<!-- @contain -->

<!-- @img rounded -->
![Meals for tonight filtered to hob and one pan](./images/meals-hob-pan.png)

***

<!-- @contain -->

<!-- @img rounded -->
![Tonight remembering Hob + one pan](./images/tonight-remembered.png)

<!-- @note -->
> **(75 s)** Open the prototype on the start screen before the talk (Figma › Wireframe › Present, flow 1).
> If the link fails, use these screenshots: meals filtered to hob + one pan, then Tonight remembering the choice.

---

<!-- @slide Next step -->
<!-- @slide-theme stone green stone -->
<!-- @grid ABC -->

<!-- @set-align left -->

### Lessons

- Editable assumptions beat hidden settings
- Undo instead of "Are you sure?"
- Grey low-fi first

***

<!-- @set-align left -->

### Open questions

- Does "Saved" turn a guess into knowledge?
- Do people check the chip at all?

***

<!-- @set-align left -->

### Next step

- "Tonight I have" → "My kitchen" + saved message
- Retest with 5 agents, 2 over 70
- Target: 4 of 5 know it is saved

<!-- @note -->
> **(40 s)** A grey low-fi first got feedback on structure, not colour.
> Also open: old and new yogurt are both listed – which one counts? Two prototype bugs to fix: leftovers start at "1 portion"; "Next step" skips to step 5.
> Ask for questions.

---

<!-- @slide Reflection -->
<!-- @slide-theme stone green stone -->
<!-- @layout AAA/BCD/BCD collapse -->

## Strongest evidence: the retest. Weakest: every participant was simulated.

***

<!-- @set-align left -->

### What happened

4 checks went from 1, 0, 0, 3 of 4 to 4 of 4 – one change each

***

<!-- @set-align left -->

### What I learned

Write the success criterion before testing

***

<!-- @set-align left -->

### Next time

Confirm key decisions with 2–3 real people, from the first wireframe

<!-- @note -->
> **(35 s)** All participants were AI personas; the tap logs are in the repository. Testers only find what the prototype lets them reach.
> "Thank you – the decision log and test notes are in the repository and the Figma file."
