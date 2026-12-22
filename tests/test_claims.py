import pytest
from openpyxl import Workbook, load_workbook

from claims import COLUMNS, SAMPLE, load_claims, shared, standard_address

needs_sample = pytest.mark.skipif(not SAMPLE.exists(), reason="claims sample not in data/")


def test_lk_charles_becomes_lake_charles():
    assert standard_address("1 Oak St, Lk Charles, LA 70601") == "1 Oak St, Lake Charles, LA 70601"


def test_other_cities_are_left_alone():
    for address in ("1 Oak St, Panama City, FL 32401", "1 Oak St, Panama City Beach, FL 32407"):
        assert standard_address(address) == address


def made_up_claim(claim_id, photo_notes="Photos show the fence down. House intact."):
    values = dict.fromkeys(COLUMNS, "text") | {
        "claim_id": claim_id, "estimated_loss": 2100, "field_photo_notes": photo_notes}
    return [values[c] for c in COLUMNS]


def save_sheet(path, *claims):
    book = Workbook()
    for row in (COLUMNS, *claims):
        book.active.append(row)
    book.save(path)
    return path


def test_docling_reads_each_claim_with_its_photo_notes(tmp_path):
    path = save_sheet(tmp_path / "c.xlsx", made_up_claim("A-1", "Roof gone."), made_up_claim("A-2"))
    first, second = load_claims(path)
    assert (first["claim_id"], first["field_photo_notes"], first["estimated_loss"]) == ("A-1", "Roof gone.", 2100)
    assert second["claim_id"] == "A-2"


def test_missing_photo_notes_stop_the_load(tmp_path):
    path = save_sheet(tmp_path / "c.xlsx", made_up_claim("A-1"), made_up_claim("A-2", None))
    with pytest.raises(ValueError, match="A-2: empty"):
        load_claims(path)


def test_repeated_claim_id_stops_the_load(tmp_path):
    path = save_sheet(tmp_path / "c.xlsx", made_up_claim("A-1"), made_up_claim("A-1"))
    with pytest.raises(ValueError, match="not unique"):
        load_claims(path)


@needs_sample
def test_docling_matches_the_spreadsheet_cell_for_cell():
    _, *rows = load_workbook(SAMPLE).active.iter_rows(values_only=True)
    claims = load_claims()
    assert len(claims) == 181
    assert [list(c.values()) for c in claims] == [list(r) for r in rows]


@needs_sample
def test_shared_values():
    claims = load_claims()
    assert len(shared(claims, "policy_number")) == 20
    assert len(shared(claims, "photo_notes_ref")) == 44
    assert sorted(shared(claims, "property_address").values()) == [
        ["LM-GC-0031", "LM-GC-0056"], ["LM-GC-0082", "LM-GC-0167"]]
