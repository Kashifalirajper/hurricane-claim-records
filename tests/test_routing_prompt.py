import json
import re

from build_records import OUTPUT

PROMPT = (OUTPUT.parent.parent / "ROUTING_PROMPT.md").read_text(encoding="utf-8")
EXAMPLES = [json.loads(block) for block in re.findall(r"```json\n(.*?)\n```", PROMPT, re.S)]
ANSWERS = re.findall(r"^Queue: ([A-Z].*)\nReason: (.*)$", PROMPT, re.M)
QUEUES = {"Urgent Unlivable", "Major Structural", "Routine Repair", "Minor Cosmetic"}


def test_examples_are_copied_from_the_records():
    records = {r["claim_id"]: r for r in json.loads(OUTPUT.read_text(encoding="utf-8"))}
    assert [e["claim_id"] for e in EXAMPLES] == ["LM-GC-0004", "LM-GC-0150", "LM-GC-0001"]
    for example in EXAMPLES:
        record = records[example["claim_id"]]
        assert example["form"] == record["form"]
        assert example["photo"]["notes"] == record["photo"]["notes"]
        assert example["flags"] == record["flags"]


def test_example_answers_follow_the_format():
    assert [queue for queue, _ in ANSWERS] == ["Urgent Unlivable", "Minor Cosmetic", "Major Structural"]
    for example, (_, reason) in zip(EXAMPLES, ANSWERS):
        assert len(reason.split()) <= 20
        text = " ".join([example["photo"]["notes"], example["form"]["description"]])
        assert all(quote in text for quote in re.findall(r'"([^"]+)"', reason))


def test_queue_names_are_spelled_one_way():
    for queue in QUEUES:
        assert len(re.findall(queue, PROMPT, re.I)) == PROMPT.count(queue) >= 3


def test_the_model_never_sees_the_handler_queue():
    assert "handler" not in PROMPT.lower()
    assert "reference_only" not in PROMPT
