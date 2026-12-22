# Notes on the routing prompt

[ROUTING_PROMPT.md](ROUTING_PROMPT.md) is what the claims router sends to the model. These notes are for people and are not sent.

## The big decision

If the photo notes show a home nobody can live in, the claim is Urgent Unlivable, even when the form sounds calm. Sending someone too early costs a visit. Missing one leaves a family in an unsafe house. In the sample, 11 "Minor Damage" forms hide unlivable homes, and all 11 families are still living there.

It works the other way too: if the form says "destroyed" and the photo notes show only a fence down, the photo notes win.

**What to expect:** 16 claims that handlers put in Major Structural have photo notes with words like "unsafe" or "not habitable". This rule will move most of them to Urgent Unlivable. Review those, don't count them as errors.

## Test on five claims

The model saw the prompt and one record at a time, without the handler's queue. None of the five is an example in the prompt. Answers below are from Claude Haiku 5.5, final version of the prompt:

| Claim | Queue | Reason | Handler's queue |
|---|---|---|---|
| 0009 | Major Structural | photo.notes shows "exposed wall framing" on north side, with tarp secured and interior wall wet. | Major Structural |
| 0011 | Urgent Unlivable | photo.notes says "not safe to occupy" and the unit "shifted on the piers"; overrides form.description "Unknown" occupancy. | Major Structural |
| 0119 | Major Structural | photo.notes shows "rafters broken" over two bedrooms, but "Remainder of house intact and habitable". | Major Structural |
| 0140 | Routine Repair | photo.notes shows "ridge cap and roof vents missing" but "Main house intact" with no open roof. | Routine Repair |
| 0168 | Urgent Unlivable | photo.notes says "Not safe to occupy" and "sky visible from inside", despite form.description calling damage minor. | Urgent Unlivable |

Claude Sonnet 5.5 chose the same five queues. 0011 is the only one that differs from the handler, and it's one of the 16 above.

This is a small check on five claims, not a measure of accuracy. The full test comes with the router.

## What changed after testing

- **Rule 1 and rule 3 clashed.** Rule 1 lists "collapsed ceilings", so 0119 could have gone to Urgent Unlivable even though its photo notes say the rest of the house is habitable. Rule 1 now steps aside when the photo notes say the rest of the home is livable.
- **Some answers came back in a code block.** The prompt now asks for plain text.
- **Some reasons were too long, and one quoted words that weren't in the record.** The prompt now limits quotes to six words and to words in the record.

**Still to handle in the router:** in the last run, one Sonnet reason was 21 words. The router should check the queue name and the length instead of trusting the model.

## The request given to Claude Code

> Write the routing prompt that an AI model reads before it sorts each hurricane claim. Save it as `ROUTING_PROMPT.md` in this repo. Follow the structure of Joe's inventory disposition prompt, but use our claims and our rules.
>
> **The job:** the model reads one record from `records/claim_records.json` and picks exactly one queue. "Unsure" and "other" are not allowed.
>
> **Input fields:** list and explain `claim_id`, `property_type`, `form` (damage type, occupancy status, description, estimated loss), `photo` (notes) and `flags`. Leave out `reference_only`. The model must never see the handler's queue.
>
> **Queues:** a table with each queue's meaning and its boundary with the next one. Use these exact names:
> - **Urgent Unlivable:** nobody can safely live in the home now.
> - **Major Structural:** serious damage to the roof, walls, floor or foundation, but the photo notes don't show the whole home is unlivable.
> - **Routine Repair:** real damage that needs a repair, such as a contained leak or wet drywall, and the home is livable.
> - **Minor Cosmetic:** only outside items such as a fence, gutter, siding or screens. The house is intact and dry.
>
> **Rules, in this order:**
> 1. Photo notes that show an unlivable home always mean Urgent Unlivable, whatever the form, occupancy or estimated loss says. Either the notes say unsafe or not habitable, or they show it: sky visible inside, ceilings collapsed, standing water in the living space, or the home off its foundation.
> 2. In any other conflict, the photo notes win over the form.
> 3. Judge the whole home. Damage to only a garage, shed, fence or one room isn't Urgent Unlivable if the photo notes show the rest is livable.
> 4. If the photo notes are missing, vague or between two queues, choose the more urgent one and start the reason with "Evidence thin:".
> 5. Never use estimated loss to choose a queue.
>
> **Answer format:** exactly two lines and nothing else.
> `Queue: <one of the four names>`
> `Reason: <one sentence, at most 20 words, naming the field and quoting its words>`
>
> **Examples:** three, copied word for word from the records, each with its answer:
> - LM-GC-0004: calm form, wrecked home → Urgent Unlivable
> - LM-GC-0150: form says "destroyed", photos show a fence down → Minor Cosmetic
> - LM-GC-0001: form and photos agree → Major Structural
>
> **Check:** the queue names are spelled the same everywhere, the example text matches the records exactly, each reason is 20 words or fewer, and the handler's queue appears nowhere. Then use the prompt on 0009, 0011, 0119, 0140 and 0168, and show me the prompt and those five answers. Don't commit until I've read them.
