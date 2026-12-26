# GBrain ingestion skill

## When to use
Use when deciding whether an authorized learning source should become a retrievable note, and when checking that it was saved once with provenance.

## Inputs
A source record with stable source ID, observed date, content, source kind, and an explicit authorization/relevance decision. Never infer authorization from content. The demo fixture is synthetic.

## Steps
1. Screen for relevance and authorization; reject secrets, unrelated personal data, and unbounded chat dumps.
2. Preserve the source ID and observation date. Keep claims distinct from interpretation and uncertainty.
3. Create or update one note keyed by source ID and content hash. A changed source updates that identity; an unchanged repeat is a no-op.
4. In a real deployment, separately verify file write, Git commit, GBrain sync, embedding, and a fresh-chat query returning the source note and citation. Distinguish keyword fallback from semantic/vector retrieval; a local file or query hit alone proves none of the other stages.
5. Never write credentials or raw unrelated conversation into the note.

## Outputs
A provenance-bearing note or a skip reason; repeat runs report `unchanged` without adding a duplicate. The offline demo reports a local note only and does not claim GBrain indexing.

## How to test
Run `python3 demo.py ingestion` and `python3 -m unittest discover -s tests -v`. Test stable IDs, changed content, unchanged rerun, and source retention.

## Known limits
The demo does not connect to GBrain, commit, embed, or query a live index. Production ingestion must use the authorized parent pipeline and verify each stage independently; do not start a second collector.