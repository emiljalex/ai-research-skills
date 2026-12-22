# Using the library

[Library](../README.md) · [Skill index](../catalog/skill-index.md) · [Evaluation and limitations](report-0.3.1.md)

## Read or install one skill

1. Choose a method in the [skill index](../catalog/skill-index.md). Open its specification to see the inputs, working steps and criteria for checking an answer.
2. Where a ZIP is available, download it and inspect the contents. Each archive contains a single folder with `SKILL.md`, a method reference and `assets/example.json`.
3. For a host that accepts an Agent Skills ZIP, use its skill import control. For project-based discovery, extract the **individual skill folder** under `.agents/skills/` for Codex or `.claude/skills/` for Claude Code. Keep the folder name and both subdirectories intact.
4. Try the fictional example first. Confirm that your host can see the skill, follows its instructions and reaches the same evidence limits you would expect on review.

Hosted ChatGPT and Claude import and execution have not been verified. A host that reads the instructions may still lack the ability to execute Python. Commands that reference `research_skills` and links starting with `../../docs/` refer to the full library.

## Run the Python companions

Download [the complete collection](https://airesearchstrategy.com/downloads/skills/0.3.1/ai-research-skills-0.3.1.zip) and extract it. Open a terminal at the directory containing `research_skills/` and `skills/`. Python 3.10 or later is sufficient for the included skill inputs. There is no model or API key requirement for those local runs.

```sh
python3 -m research_skills --help
python3 -m research_skills route "frame the decision"
python3 -m research_skills run R001 skills/rs-001-decision-first-research-architect/assets/example.json
```

The first query should return R001. The example compares central dispatch with delegated after-hours work at a fictional maintenance service. Look for the coverage and training questions in the output, then compare the proposed sequence with the decision deadline.

For a different skill, substitute its ID and the matching path from the [index](../catalog/skill-index.md). The router matches known phrases and explicit IDs. When several methods could fit, read their specifications before choosing one.

## Work with your own inputs

Start with a separate copy of the example JSON. Replace its contents with information authorized for your purpose and audience, then pass the file path to the same command. Keep study material and outputs in a location approved for those records. The tools rely on the permissions, definitions and source references you provide.

| Task | Guide |
| --- | --- |
| Review material from an older study | [Archive intake](archive-pilot.md) |
| Check media timing or read screenshots | [Paired media](raw-media.md) · [Screenshots](media-0.3.0.md) |
| Check what happened to withdrawn records | [Withdrawal receipts](local-withdrawal.md) |
| Compare human and assisted work | [Operator trials](operator-trials.md) |
| Assess a grader or collect method reviews | [Calibration](grader-calibration.md) · [Review packets](review-packets.md) |

## Versions and file verification

Version 0.3.1 updates packaging and documentation. The companion implementation still reports version 0.3.0. Individual skills retain their own version numbers. The [distribution catalog](../catalog/distribution.json) lists each ZIP filename, dependencies and SHA-256 digest. To verify a download on macOS, run `shasum -a 256` followed by the path to the ZIP and compare the output with the matching catalog entry.
