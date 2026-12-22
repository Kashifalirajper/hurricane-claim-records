# Hurricane claim records

Turns a sample of 181 Gulf Coast hurricane home claims into clean claim records, with each family's form paired with the notes from the photos of the house. The records will feed a prompt that sorts claims into queues, so families who can't live in their homes get help first.

**The records:** [records/claim_records.json](records/claim_records.json) has all 181. Each one keeps the form and the photo notes word for word, side by side, with flags for the problems listed in [PROBLEMS.md](PROBLEMS.md). Policy numbers and street addresses are masked.

When the form and photo notes disagree, the record keeps both and doesn't pick a side. Deciding how urgent a claim is comes in the next stage. The handler's queue is kept for reference only, because some of those labels look wrong.

## Run it

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python build_records.py
python -m pytest
```

Docling is a large install (about 1.6 GB with its dependencies). On Mac or Linux, activate with `source .venv/bin/activate`.

Put the claims sample at `data/claims_sample.xlsx` first. It isn't in this repo because it has policy numbers and home addresses. Without it, the tests that read the sample are skipped.

## Files

- `claims.py`: reads the sample with [Docling](https://github.com/docling-project/docling), stops on missing columns, empty cells or repeated claim IDs, standardizes the city spelling, and lists values shared by more than one claim
- `build_records.py`: pairs each form with its photo notes by `claim_id`, adds flags, masks private fields and saves the records
- `RECORDS_PROMPT.md`: the prompt given to Claude Code to build the records
- [ROUTING_PROMPT.md](ROUTING_PROMPT.md): the prompt the claims router sends to the model with every claim
- `ROUTING_NOTES.md`: why the prompt says what it does, and how it did on five claims
- `PROBLEMS.md`: what's wrong in the sample and how the records handle it
- `tests/`: tests for the loader, the saved records and the routing prompt
