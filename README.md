# AI Research Skills

Practical methods for planning studies, checking evidence and making product decisions. Each method explains what information you need, how to work through the question and where a researcher needs to make a judgment.

**[Browse 76 methods](catalog/skill-index.md)**  ·  **[Download the full library](https://airesearchstrategy.com/downloads/skills/0.3.1/ai-research-skills-0.3.1.zip)**  ·  [Setup](docs/installation.md)  ·  [Evaluation and limitations](docs/report-0.3.1.md)

## Start with the question in front of you

| Research question | Method | What you get |
| --- | --- | --- |
| Which decision would these interviews change? | [R001 · Decision framing](skills/rs-001-decision-first-research-architect/SKILL.md) | Alternatives, missing evidence and an order for investigating them |
| Do interviews and usage data tell the same story? | [R020 · Mixed methods](skills/rs-020-mixed-methods-triangulation/SKILL.md) | A comparison that preserves differences in samples, settings and measures |
| Can I trace this claim back to the source? | [R058 · Claim audit](skills/rs-058-evidence-provenance-claim-auditor/SKILL.md) | Links to supporting and conflicting evidence, with exceptions called out |
| If a coding rule changes, which findings need another look? | [R059 · Process provenance](skills/rs-059-process-provenance-architect/SKILL.md) | A record of how the analysis ran and which outputs the change affects |

## Try a claim audit

A study team is about to share a finding about a missed alert. In the [fictional interview](skills/rs-058-evidence-provenance-claim-auditor/assets/example.json), the speaker says “I did **not** receive the alert.” A quotation in the report drops one word and reverses the meaning.

With the full library extracted, run this command from the folder containing `research_skills`. The example runs locally with Python 3.10 or later.

```sh
python3 -m research_skills run R058 skills/rs-058-evidence-provenance-claim-auditor/assets/example.json
```

Look for `blocked` in the claim ledger. The companion flags the quotation mismatch. A researcher still needs to read the interview in context, correct the claim and check where it was reused.

## Choose a format

- **76 specifications** describe the method, required inputs, outputs, examples and checks. You can read all of them without installing anything.
- **36 skill downloads** each include instructions, method notes and a fictional input. [Choose an individual ZIP](catalog/skill-index.md) to inspect a skill or use it in a compatible host.
- **The full library** adds the Python companions, shared schemas and supporting guides. Choose this for the command-line examples or any step that calls `python3 -m research_skills`.

The 40 specification-only entries have no executable package. The 36 packages are experimental. Check the [scope of the evaluation](docs/report-0.3.1.md) before applying a result to a study or a decision.

[AI Research Strategy](https://airesearchstrategy.com/)  ·  [Interactive skills library](https://airesearchstrategy.com/skills/)  ·  [Method references](docs/sources.md)  ·  [Package checksums](catalog/distribution.json)

**Collection 0.3.1** · No general reuse license is included. Referenced works retain their own terms.
