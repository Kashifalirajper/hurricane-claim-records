# The prompt that built the claim records

Given to Claude Code word for word:

> Write a Python script, `build_records.py`, that turns the 181 claims in `data/claims_sample.xlsx` into 181 clean claim records and saves them to `records/claim_records.json`.
>
> **Read:** use `load_claims()` in `claims.py`, which already reads the sheet with Docling. Don't change the source file.
>
> **Pair:** match each form with its photo notes by `claim_id` only. Never match on `photo_notes_ref`, `policy_number` or address, because they repeat across different homes.
>
> **Every record must keep:**
> - `claim_id`, `date_filed`, `inspection_date`, `property_type`, `city`, `county`, `state`
> - `form`: damage type, occupancy status, description and estimated loss
> - `photo`: photo reference and the full photo notes
> - `flags`: a list, empty if there are none
> - `reference_only`: the handler queue. It is not the correct answer.
>
> **Rules:**
> 1. Copy the form description and photo notes word for word. Don't summarize, correct or shorten them, even when they disagree.
> 2. Never guess. If occupancy is "Unknown", keep "Unknown" and flag it.
> 3. Never merge or drop a claim. 181 claims in, 181 records out.
> 4. Change the city "Lk Charles" to "Lake Charles" when the state is LA, and flag it. Leave every other city as it is.
> 5. Replace policy numbers and street addresses with "[masked]". Neither may appear anywhere in the output, including inside the text.
> 6. Don't decide how urgent a claim is. That's the next stage.
>
> **Flags:** repeated policy number, repeated address and shared photo reference, each listing the other claim IDs; unknown occupancy; city spelling changed; and occupancy that doesn't match the description (0009, 0051 and 0107, which I found by reading).
>
> **Test:** there are 181 unique claim IDs; every description and photo note matches the source exactly under the same claim ID; no policy number or street address is in the output; the flag counts match `PROBLEMS.md`; and the script stops with a clear error if photo notes are missing. Check 0001, 0004, 0006, 0009 and 0011 one by one.
>
> Run the script and the tests, then show me those five records and the test results. Don't commit until I've read them.
