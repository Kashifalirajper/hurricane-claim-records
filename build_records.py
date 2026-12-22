"""Pair each claim form with its photo notes and save one record per claim.

Run: python build_records.py
"""
import json
from pathlib import Path

from claims import load_claims, shared, standard_address

OUTPUT = Path(__file__).parent / "records" / "claim_records.json"
MASK = "[masked]"
SHARED_FLAGS = {
    "policy_number": "repeated_policy_number",
    "property_address": "repeated_address",
    "photo_notes_ref": "shared_photo_reference",
}
# Found by reading the form descriptions, so listed here rather than worked out in code.
OCCUPANCY_MISMATCH = {"LM-GC-0009", "LM-GC-0051", "LM-GC-0107"}


def build_records(claims):
    """Return one public record per claim. Form and photo text is copied word for word."""
    groups = {field: shared(claims, field) for field in SHARED_FLAGS}
    return [build_record(claim, groups) for claim in claims]


def build_record(claim, groups):
    claim_id = claim["claim_id"]
    address = standard_address(claim["property_address"])
    city = address.split(", ")[1]  # "street, city, ST zip"

    flags = []
    for field, name in SHARED_FLAGS.items():
        ids = groups[field].get(address if field == "property_address" else claim[field], [])
        if ids:
            flags.append({"type": name, "other_claims": [i for i in ids if i != claim_id]})
    if claim["form_occupancy_status"] == "Unknown":
        flags.append({"type": "occupancy_unknown"})
    if claim_id in OCCUPANCY_MISMATCH:
        flags.append({"type": "occupancy_does_not_match_description"})
    if address != claim["property_address"]:
        flags.append({"type": "city_spelling_changed"})

    return {
        "claim_id": claim_id,
        "policy_number": MASK,
        "date_filed": claim["date_filed"],
        "inspection_date": claim["inspection_date"],
        "property_type": claim["property_type"],
        "street_address": MASK,
        "city": city,
        "county": claim["county"],
        "state": claim["state"],
        "form": {
            "damage_type": claim["form_damage_type"],
            "occupancy_status": claim["form_occupancy_status"],
            "description": claim["form_damage_description"],
            "estimated_loss": claim["estimated_loss"],
        },
        "photo": {
            "reference": claim["photo_notes_ref"],
            "notes": claim["field_photo_notes"],
        },
        "flags": flags,
        "reference_only": {"handler_queue": claim["handler_queue"]},
    }


if __name__ == "__main__":
    records = build_records(load_claims())
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(records)} records saved to {OUTPUT.relative_to(Path(__file__).parent)}")
