# Evaluation and limitations

[Library](../README.md) · [Skill index](../catalog/skill-index.md) · [Setup](installation.md)

**Collection 0.3.1** updates the distribution and documentation. It preserves the individual skill packages and their method implementations. The findings below describe the 0.3.0 evaluation conducted on December 13, 2026.

## What the checks established

The collection contains 36 experimental packages and 40 additional method specifications. The earlier evaluation reported 190 passing regression tests, 108 passing specification checks and nine passing held-out checks. These checks cover behavior on selected inputs. Most tasks in a separate 64-task expansion lacked independent model evaluation.

For a concrete example, [R058](../skills/rs-058-evidence-provenance-claim-auditor/SKILL.md) can flag a quotation that differs from its cited source. A researcher must still decide whether the original statement supports the interpretation and how far the finding can reasonably be generalized.

## How did the skills compare with a conventional prompt?

A small comparison used three fictional tasks covering study design, reflexive thematic analysis and strategic UX. Each task ran once in each of four conditions, for 12 trials. All runs used the same Codex configuration. Two AI reviewers independently scored anonymized answers.

| Condition | Trials | Mean score out of 1 | Median reported input tokens | Median elapsed time |
| --- | ---: | ---: | ---: | ---: |
| Unassisted | 3 | 0.944 | 20,994 | 15.2 s |
| Strong conventional prompt | 3 | 1.000 | 21,035 | 17.9 s |
| Full workspace | 3 | 1.000 | 135,147 | 31.8 s |
| Skill instructions alone | 3 | 0.944 | 65,161 | 25.4 s |

Both the strong prompt and the full workspace reached the scoring ceiling. The workspace used more reported input tokens and took longer. Token counts include accumulated context and may include cached inputs. They do not directly measure cost.

The target skill was observed being read in two of three full-workspace trials. With one run per task and condition, this comparison cannot establish repeatability, isolate the contribution of the Python companions or show a general performance advantage. Researcher correction effort and performance on real projects remain unmeasured.

## Where to apply caution

- **Host support.** Codex recognized all 36 original packages locally. Project links were checked for Claude Code. Hosted Claude and ChatGPT upload, activation and execution remain unverified.
- **Media.** A local text recognition check covered one fictional screenshot. Speaker identification, automatic transcription and free-form video interpretation remain unverified.
- **Permissions.** Local checks depend on declared identities and policies. Confirm authorization, source versions and intended audience independently.
- **Study decisions.** Review methods, conflicting evidence, sample limits and any consequences of a proposed action with the responsible researcher before relying on the result.
