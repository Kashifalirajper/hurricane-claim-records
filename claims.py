"""Load the hurricane claims sample with Docling and find values shared by more than one claim.

Run: python claims.py
"""
from collections import defaultdict
from pathlib import Path

from docling.document_converter import DocumentConverter

SAMPLE = Path(__file__).parent / "data" / "claims_sample.xlsx"
COLUMNS = [
    "claim_id", "policy_number", "date_filed", "property_address", "county", "state",
    "property_type", "form_damage_type", "form_occupancy_status", "form_damage_description",
    "estimated_loss", "photo_notes_ref", "field_photo_notes", "inspection_date", "handler_queue",
]


def load_claims(path=SAMPLE):
    """Return one dict per claim. Stops if a column, a value or a unique claim_id is missing."""
    tables = DocumentConverter().convert(path).document.tables
    if len(tables) != 1:  # Docling splits a sheet with blank rows or columns into several tables
        raise ValueError(f"Expected 1 table, found {len(tables)}")
    header, *rows = [[cell.text.strip() for cell in row] for row in tables[0].data.grid]
    if header != COLUMNS:
        raise ValueError(f"Unexpected columns: {header}")
    claims = [dict(zip(COLUMNS, row)) for row in rows]
    for claim in claims:
        empty = [c for c in COLUMNS if not claim[c]]
        if empty:
            raise ValueError(f"{claim['claim_id']}: empty {empty}")
        claim["estimated_loss"] = int(claim["estimated_loss"])
    if len({c["claim_id"] for c in claims}) != len(claims):
        raise ValueError("claim_id is not unique")
    return claims


def standard_address(address):
    """'Lk Charles' in Louisiana is Lake Charles. No other city is spelled two ways."""
    return address.replace(", Lk Charles, LA ", ", Lake Charles, LA ")


def shared(claims, field):
    """Map each value of `field` that is on more than one claim to its claim IDs."""
    groups = defaultdict(list)
    for claim in claims:
        value = claim[field]
        groups[standard_address(value) if field == "property_address" else value].append(claim["claim_id"])
    return {value: ids for value, ids in groups.items() if len(ids) > 1}


if __name__ == "__main__":
    claims = load_claims()
    print(f"{len(claims)} claims loaded")
    for field in ("policy_number", "property_address", "photo_notes_ref"):
        groups = shared(claims, field)
        print(f"{field}: {len(groups)} values shared by {sum(map(len, groups.values()))} claims")
