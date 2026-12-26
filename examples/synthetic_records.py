# Synthetic example data only. No real learner or platform records.

SOURCE = {
    "source_id": "demo:lesson-note:001",
    "observed_date": "2026-12-01",
    "kind": "synthetic lesson note",
    "content": "A made-up learner used a table to compare two sample cases.",
}

PROFILE_EVIDENCE = {
    "evidence_id": "demo:evidence:001",
    "source_reference": "demo:assignment:001",
    "date": "2026-12-02",
    "skill": "compare sample cases",
    "observation": "Completed a new comparison correctly after one strategy hint.",
    "assistance": "hinted",
    "confidence": "low; one practice item only",
}

PROFILE_CORRECTION = {
    "date": "2026-12-03",
    "actor": "synthetic learner",
    "source_reference": "demo:evidence:001",
    "field": "review_need",
    "before": "no review reminder",
    "after": "review reminder requested",
    "correction": "Keep a review reminder; the hint was needed.",
}

YUNGU_SUCCESS = {"synthetic": True, "complete": True, "items": 2, "failures": []}
YUNGU_FAILURE = {"synthetic": True, "complete": False, "items": 0, "failures": ["simulated timeout"]}

ATTENTION_OPTIONAL = {"synthetic": True, "text": "Optional practice session; sign-up closes Friday.", "evidence": None}
ATTENTION_VERIFIED = {
    "synthetic": True,
    "text": "Please submit the sample worksheet by Friday.",
    "evidence": {
        "scope": {"verified": True, "source_message_id": "demo:scope", "applies_to_self": True},
        "assignment": {"verified": True, "source_message_id": "demo:assign", "required": True},
        "authority": {"verified": True, "source_message_id": "demo:authority", "sender_id_verified": True, "can_assign": True},
    },
}
