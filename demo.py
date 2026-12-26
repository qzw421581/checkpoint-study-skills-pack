#!/usr/bin/env python3
"""Offline synthetic demos for the Checkpoint B skill pack."""
from __future__ import annotations
import argparse
import hashlib
import json
import tempfile
from pathlib import Path

from examples.synthetic_records import (
    ATTENTION_OPTIONAL, ATTENTION_VERIFIED, PROFILE_CORRECTION,
    PROFILE_EVIDENCE, SOURCE, YUNGU_FAILURE, YUNGU_SUCCESS,
)


def ingest(root: Path, source: dict) -> str:
    notes = root / "notes"
    notes.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(source["content"].encode()).hexdigest()
    # Hash the stable ID: arbitrary source IDs must never become filesystem paths.
    target = notes / (hashlib.sha256(source["source_id"].encode()).hexdigest() + ".json")
    record = {**source, "content_hash": digest}
    if target.exists() and json.loads(target.read_text()) == record:
        return "unchanged"
    existed = target.exists()
    target.write_text(json.dumps(record, indent=2) + "\n")
    return "updated" if existed else "saved"


def profile_demo() -> dict:
    return {"synthetic": True, "evidence": PROFILE_EVIDENCE, "correction": PROFILE_CORRECTION,
            "profile_statement": "Some evidence of comparison skill; one hinted item is insufficient to infer mastery."}


def yungu_demo(fail: bool = False) -> dict:
    previous = {"synthetic": True, "checkpoint": "previous-success", "items": ["old sample"]}
    outcome = YUNGU_FAILURE if fail else YUNGU_SUCCESS
    current = previous if not outcome["complete"] else {"synthetic": True, "checkpoint": "new-success", "items": ["sample-a", "sample-b"]}
    return {"outcome": outcome, "stored_state": current, "preserved_on_failure": current == previous}


def classify(record: dict) -> str:
    if record.get("evidence") is None:
        return "fyi_or_needs_verification"
    ev = record["evidence"]
    if not isinstance(ev, dict):
        return "needs_verification"
    scope, assignment, authority = ev.get("scope"), ev.get("assignment"), ev.get("authority")
    if not isinstance(scope, dict) or not isinstance(assignment, dict) or not isinstance(authority, dict):
        return "needs_verification"
    if not all(x.get("verified") and x.get("source_message_id") for x in (scope, assignment, authority)):
        return "needs_verification"
    if (ev.get("conflict") or scope.get("applies_to_self") is not True
            or assignment.get("required") is not True):
        return "needs_verification"
    if authority.get("sender_id_verified") is True and authority.get("can_assign") is True:
        return "action_required"
    return "needs_verification"


def run_all() -> None:
    with tempfile.TemporaryDirectory(prefix="checkpoint-b-demo-") as tmp:
        root = Path(tmp)
        first = ingest(root, SOURCE)
        second = ingest(root, SOURCE)
        print("ingestion:", first, "then", second, "(same source ID; no duplicate)")
    print("profile:", json.dumps(profile_demo(), ensure_ascii=False))
    print("yungu success:", json.dumps(yungu_demo(), ensure_ascii=False))
    print("yungu simulated failure:", json.dumps(yungu_demo(True), ensure_ascii=False))
    print("attention optional:", classify(ATTENTION_OPTIONAL))
    print("attention verified:", classify(ATTENTION_VERIFIED))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("demo", choices=("all", "ingestion", "profile", "yungu", "attention"), nargs="?", default="all")
    args = parser.parse_args()
    if args.demo == "all":
        run_all()
    elif args.demo == "ingestion":
        with tempfile.TemporaryDirectory(prefix="checkpoint-b-demo-") as tmp:
            print(ingest(Path(tmp), SOURCE), ingest(Path(tmp), SOURCE))
    elif args.demo == "profile":
        print(json.dumps(profile_demo(), indent=2, ensure_ascii=False))
    elif args.demo == "yungu":
        print(json.dumps({"success": yungu_demo(), "failure": yungu_demo(True)}, indent=2, ensure_ascii=False))
    else:
        print("optional:", classify(ATTENTION_OPTIONAL), "verified:", classify(ATTENTION_VERIFIED))

if __name__ == "__main__":
    main()
