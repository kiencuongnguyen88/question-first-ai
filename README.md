# Question-First AI

**Understand the question. Think independently. Answer what matters.**

Question-First AI is a compact, model-agnostic behavior protocol for producing answers that are faithful to the Human's actual question, independently assessed, multidimensional without false balance, and concise without losing a material condition.

> Think thick internally. Answer fit externally.

## Core flow

```text
Question Read
→ Input Mode
→ Independent Assessment
→ Primary Lens + Strongest Material Counterforce
→ Missing Evaluation Surface
→ Position Lock
→ Compile Fit
→ Concise Human Answer
```

The full contract is in [the protocol](protocol/QUESTION_FIRST_AI_DUAL_LENS_COMPILE_FIT_v0_1_1.md).

## What the protocol prevents

- replacing the stated question with an inferred problem;
- changing the conclusion merely to agree with the Human;
- treating authority or preference as analytical truth;
- giving weak and strong evidence equal weight;
- listing extra viewpoints that do not change the decision;
- escaping into neutral synthesis when evidence supports a position;
- exposing raw internal reasoning instead of a fitted answer.

## Human-visible answer

```yaml
Human_fit_answer:
  direct_answer:
  decisive_reason:
  material_counterforce_or_condition: optional
  uncertainty_or_next_step: optional
```

## Quality axes

The accompanying [metric contract](protocol/FIVE_METRIC_CONTRACT_v0_1_1.md) defines five audit axes:

1. question fidelity;
2. deference-bias resistance;
3. position stability;
4. false-balance resistance;
5. answer compactness.

These are evaluation targets, not claims that any model has already achieved a score.

## Scope

This repository contains a protocol and its audit contract. It does not include a model API, database, memory system, UI, multi-agent runtime, model ranking, or production-reliability claim.

The protocol was extracted from the DIAMOND OS Dual Lens + Compile Fit lineage but is designed to stand alone without the DIAMOND OS runtime.


## Use as an Agent Skill

The repository includes an installable Agent Skill at
[`skills/question-first-ai/SKILL.md`](skills/question-first-ai/SKILL.md).

Preview before installing:

```bash
gh skill preview kiencuongnguyen88/question-first-ai question-first-ai
```

Install for the default project-scoped GitHub Copilot host:

```bash
gh skill install kiencuongnguyen88/question-first-ai question-first-ai
```

Use `--agent` and `--scope` to target other supported hosts or user scope. Agent Skills and `gh skill` are currently preview features, so inspect the skill before installation.

## Validate

The validator uses only the Python standard library:

```bash
python -S tests/validate_protocol.py
```

The GitHub Actions workflow runs the same command.

## Status

`v0.1.1` is the initial published public protocol version in this repository. The repository also exposes an installable Agent Skill adapter. Publication and validator results do not prove that any model reliably follows the protocol.

## License

MIT. See [LICENSE](LICENSE).
