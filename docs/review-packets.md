# Method review packets

[Library](../README.md) · [Method index](../catalog/skill-index.md) · [Setup](installation.md)

Generate a packet from the acceptance and held-out reports you prepared
for the same candidate. The packet includes the rubric question and actual
observation for each requested review, plus any deterministic failure in
either suite. The packet excludes elapsed runtime from its content hash so a
repeat with equivalent evidence on the same host and model produces the same
review identifiers.

`build_review_packet([acceptance_report, held_out_report])` returns a local
packet. Supply it to `assess_reviews(packet, submission)` with the candidate
version, the packet's SHA-256, and an array of case adjudications. An empty
array reports all requested cases as unscored. Each adjudication needs the
case's `suite`, `id`, and `case_sha256`, the reviewer's `id`, `kind` and
`expertise`, a 0, 1 or 2 `score`, a `rationale`, one or more
`evidence_refs`, and a boolean `critical_failure` flag. Use the case ID to find the original stimulus in the acceptance or held-out
fixtures. The packet binds the saved observation and review question. Keep the
source fixture and any approved materials the reviewer checked with the
review record so someone can reproduce the judgment.

Supply your own JSON reports. Each report needs a `suite` of `acceptance` or `held-out`, an `implementation_version` shared by both reports and a nonempty `cases` array. Each case needs a unique `id`, a `review` value of `pending` or `not-scored`, and a `deterministic` result of `pass`, `fail` or `review-only`. Provide a `review_question` for pending cases and an `observed` result for each automated check.

From the library root, choose an unused output path for the packet. First generate it, then prepare your submission and validate it against that packet.

```sh
python3 -m research_skills build-review-packet acceptance.json held-out.json > packet.json
python3 -m research_skills assess-reviews packet.json submission.json
```

Save the packet and submission only where their evidence is authorized.

A stated human score of 2 counts as satisfactory for that case. A score of
0 or 1 calls for correction. Model reviews remain provisional. Any critical
flag or saved deterministic failure blocks this method review gate. A fresh
run changing the observation, rubric question, host context or candidate
requires re-binding the adjudication. A change limited to elapsed timing or
record order preserves the binding. The submitted packet and the underlying
reports stay unchanged.

Generate the packet from trusted local reports for the intended candidate.
The content hashes identify evidence and versions, and the reviewer fields
are claims from the submitted record. The project owner verifies the identity,
expertise, authority, and independence of the reviewers. Check the approved
dataset and indicated deployment conditions separately. For review outcomes,
record the case, exact evidence, rationale and remaining limits before making
a release decision.
