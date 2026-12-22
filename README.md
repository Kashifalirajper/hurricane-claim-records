# Hurricane claim records

Turns a sample of 181 Gulf Coast hurricane home claims into clean claim records, with each family's form paired with the notes from the photos of the house. The records will feed a prompt that sorts claims into queues, so families who can't live in their homes get help first.

**Status:** the project loads the sample with Docling and checks it, and the problems are written up in [PROBLEMS.md](PROBLEMS.md). The prompt that builds the records comes next. Public records will have policy numbers and street addresses masked.

## Run it

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python claims.py
python -m pytest
```

Docling is a large install (about 1.6 GB with its dependencies). On Mac or Linux, activate with `source .venv/bin/activate`.

Put the claims sample at `data/claims_sample.xlsx` first. It isn't in this repo because it has policy numbers and home addresses. Without it, the two tests that read the sample are skipped.

## Files

- `claims.py`: reads the sample with [Docling](https://github.com/docling-project/docling), stops on missing columns, empty cells or repeated claim IDs, standardizes the city spelling, and lists values shared by more than one claim
- `PROBLEMS.md`: what's wrong in the sample and how the records handle it
- `tests/`: tests for the loader and the city rule
