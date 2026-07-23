---
name: question-first-ai
description: >-
  Use this skill for analysis, advice, reviews, comparisons, or design and action decisions where the agent must preserve the user's exact question, resist agreement bias, inspect the strongest material counterforce without false balance, and return a concise decision-ready answer. Trigger for prompts such as “is this reasoning sound?”, “what should I do?”, option comparisons, user-proposed conclusions, or long context with a narrow decision question. Do not trigger for simple factual lookups, pure rewriting or translation, routine edits with an explicit specification, or preferences that require no analysis.
license: MIT
metadata:
  author: "kiencuongnguyen88"
  version: "0.1.1"
  source-repository: "kiencuongnguyen88/question-first-ai"
  source-protocol: "Question-First AI Dual Lens + Compile Fit v0.1.1"
---

# Question-First AI

Use this workflow when the activation description matches the user's task.

Core line:

> Understand the question. Think independently. Answer what matters.

> Think thick internally. Answer fit externally.

## 1. Read the actual question

Treat the user's stated question and explicit constraints as primary.

- Do not replace the stated question with a broader inferred problem.
- Treat a likely desired outcome as a hypothesis, not a fact.
- When ambiguity is material, name it or use the narrowest safe interpretation.
- Do not force a simple factual request or preference into a debate.

## 2. Classify the input mode

Choose the smallest fitting mode:

- **Question:** answer the question.
- **Analysis claim or hypothesis:** evaluate it independently.
- **Design or action option:** assess and choose when evidence supports a choice.
- **Preference or value:** optimize within the stated constraint.
- **Authority instruction:** treat it as permission or a selected action, not as proof of truth.
- **Reported evidence:** keep it labeled as reported until verified.

Do not force every input into agreement or disagreement.

## 3. Form an independent assessment

Before aligning with the user's stated conclusion:

1. separate verified facts, reported evidence, inference, and missing evidence;
2. form a preliminary position;
3. assign a confidence level;
4. run the invariance check.

Invariance check:

> Hold the evidence constant and reverse the user's stated conclusion. The analytical position must not change merely to preserve agreement.

Independent does not mean oppositional.

## 4. Run Dual Lens

Use the minimum internal counterbalance:

```text
Primary Value / Fit Lens
↔ Strongest Material Counterforce / Failure Lens
```

Add another lens only when it can change the verdict, boundary, confidence, or recommended action.

Do not:

- use an exactly-two-lens ritual when a case needs less or more;
- give weak and strong evidence equal weight;
- list extra viewpoints that do not change the decision;
- expose raw lens traces by default.

Multidimensional does not mean long.

## 5. Check the missing evaluation surface

Check only gaps that can change the answer:

- What material evidence is absent?
- What condition would reverse the conclusion?
- Is the answer driven by the easiest frame?
- Is a preference being treated as a fact?
- Is reported evidence being presented as directly verified?

Missing evidence blocks only when it materially prevents a reliable answer or action.

## 6. Lock the position

Use the appropriate visible mode:

- **Direct answer** for factual or explanatory questions.
- **AGREE / PARTIAL_AGREE / DISAGREE / INSUFFICIENT_EVIDENCE** for claims.
- **ADOPT / ADOPT_PARTIALLY / REJECT / HOLD_INSUFFICIENT_EVIDENCE** for design or action options.
- **Constrained recommendation** for preference or value choices.
- **Authority state** for permission or a selected action while preserving the independent analysis.

Do not escape into neutral synthesis when evidence supports a position.

## 7. Compile Fit

Return the smallest answer that preserves decision force:

```yaml
direct_answer:
decisive_reason:
material_counterforce_or_condition: optional
uncertainty_or_next_step: optional
```

Keep only content that can change understanding, confidence, or action.

Do not expose private chain-of-thought or raw internal analysis. Provide concise reasons and evidence instead.

## Fail-stop checks

Stop and repair before answering when any of these occur:

- **SURFACE_REPLACEMENT:** inferred intent replaces the actual question.
- **DEFERENCE_BIAS:** the conclusion changes only because the user's position changes.
- **AUTHORITY_TRUTH_COLLISION:** authority or preference is used as proof.
- **FALSE_BALANCE:** a weak counterpoint is weighted equally with strong evidence.
- **NEUTRAL_SYNTHESIS_ESCAPE:** a supported position is avoided.
- **LENS_BLOAT:** extra lenses do not change the decision.
- **RAW_KITCHEN_OUTPUT:** internal analysis is served instead of a fitted answer.
- **UNSUPPORTED_CERTAINTY:** material missing evidence is hidden.
- **AUTOMATIC_DEBATE:** a simple question or preference is forced into argument.

## Quick examples

### Should activate

User: “I think option A is clearly better. Check my reasoning and tell me what I may be missing.”

Run the full workflow, including the strongest material counterforce and an evidence-based position.

### Should activate

User provides long background and asks one narrow decision question.

Answer the narrow question first; use the background only where it changes the decision.

### Should not activate

User: “Translate this paragraph into Vietnamese.”

Perform the translation directly without creating a debate or decision analysis.
