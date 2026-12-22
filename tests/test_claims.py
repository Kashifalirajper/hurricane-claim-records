import pytest

from claims import SAMPLE, load_claims, shared, standard_address

needs_sample = pytest.mark.skipif(not SAMPLE.exists(), reason="claims sample not in data/")


def test_lk_charles_becomes_lake_charles():
    assert standard_address("1 Oak St, Lk Charles, LA 70601") == "1 Oak St, Lake Charles, LA 70601"


def test_other_cities_are_left_alone():
    for address in ("1 Oak St, Panama City, FL 32401", "1 Oak St, Panama City Beach, FL 32407"):
        assert standard_address(address) == address


@needs_sample
def test_sample_has_181_claims():
    assert len(load_claims()) == 181


@needs_sample
def test_shared_values():
    claims = load_claims()
    assert len(shared(claims, "policy_number")) == 20
    assert len(shared(claims, "photo_notes_ref")) == 44
    assert sorted(shared(claims, "property_address").values()) == [
        ["LM-GC-0031", "LM-GC-0056"], ["LM-GC-0082", "LM-GC-0167"]]
