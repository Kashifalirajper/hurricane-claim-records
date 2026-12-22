import json
from collections import Counter

import pytest
from openpyxl import load_workbook

from build_records import OUTPUT, build_records
from claims import COLUMNS, SAMPLE, load_claims

needs_sample = pytest.mark.skipif(not SAMPLE.exists(), reason="claims sample not in data/")


@pytest.fixture(scope="module")
def records():
    return json.loads(OUTPUT.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def source():
    """The spreadsheet read with openpyxl, so Docling is checked against a second reader."""
    _, *rows = load_workbook(SAMPLE).active.iter_rows(values_only=True)
    return {row[0]: dict(zip(COLUMNS, row)) for row in rows}


def flag_types(record):
    return {f["type"] for f in record["flags"]}


def test_181_unique_claims(records):
    assert len(records) == 181
    assert len({r["claim_id"] for r in records}) == 181


def test_flag_counts_match_problems_md(records):
    assert Counter(t for r in records for t in flag_types(r)) == {
        "repeated_policy_number": 40,
        "repeated_address": 4,
        "shared_photo_reference": 115,
        "occupancy_unknown": 7,
        "occupancy_does_not_match_description": 3,
        "city_spelling_changed": 5,
    }


def test_lake_charles_has_one_spelling(records):
    cities = Counter(r["city"] for r in records)
    assert cities["Lake Charles"] == 17
    assert "Lk Charles" not in cities
    assert cities["Panama City"] == 6 and cities["Panama City Beach"] == 2


@pytest.mark.parametrize("claim_id, form_says, photos_say, flags", [
    ("LM-GC-0001", "We are staying with my sister in Sulphur", "a third of the roof decking missing",
     {"shared_photo_reference"}),
    ("LM-GC-0004", "Minor damage.", "Not safe to occupy", None),
    ("LM-GC-0006", "We are still sleeping in the house", "roof decking exposed over two bedrooms",
     {"shared_photo_reference"}),
    ("LM-GC-0009", "staying with my sister", "exposed wall framing",
     {"shared_photo_reference", "occupancy_does_not_match_description"}),
    ("LM-GC-0011", "big cracks in the foundation", "not safe to occupy", {"occupancy_unknown"}),
])
def test_the_five_claims(records, claim_id, form_says, photos_say, flags):
    record = next(r for r in records if r["claim_id"] == claim_id)
    assert form_says in record["form"]["description"]
    assert photos_say in record["photo"]["notes"]
    if flags is not None:
        assert flags <= flag_types(record)


@needs_sample
def test_text_is_word_for_word_under_the_same_claim_id(records, source):
    for r in records:
        s = source[r["claim_id"]]
        assert r["form"]["description"] == s["form_damage_description"]
        assert r["photo"]["notes"] == s["field_photo_notes"]
        assert r["form"]["occupancy_status"] == s["form_occupancy_status"]
        assert r["form"]["estimated_loss"] == s["estimated_loss"]
        assert r["photo"]["reference"] == s["photo_notes_ref"]


@needs_sample
def test_no_policy_number_or_street_address_in_the_output(source):
    text = OUTPUT.read_text(encoding="utf-8").lower()
    assert "lm-pol" not in text
    for s in source.values():
        assert s["property_address"].split(",")[0].lower() not in text


@needs_sample
def test_saved_file_is_up_to_date(records):
    assert records == build_records(load_claims())
