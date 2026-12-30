# SwaFinQA (seed set)

A small, **draft** set of everyday financial questions in English, Swahili and Swahili-English code-switched form, with reference points, for evaluating language models on financial-inclusion topics in Kenya.

> Built with AI assistance (Claude). Author: Jairus Otana Mulongo.

## Status: unreviewed draft

- 8 concepts x 3 language variants = **24 questions** in `data/seed_questions.jsonl`.
- The questions and the Swahili wording were **drafted with AI assistance and have NOT yet been reviewed by Swahili speakers or financial-sector practitioners**. Every row has `status: draft_unreviewed`.
- Reference points are general consumer-safety points (never share a PIN, check the lender is licensed, read the total cost). They contain no provider-specific fees or rules, which change over time, and they have not been checked against provider or regulator documents yet.
- This is a seed for a larger, community-reviewed set. It is not a benchmark and no model results are reported.

## Format

Each JSON line has: `id`, `concept`, `language` (`en`, `sw`, `sw-en`), `question`, `reference_points`, `harm_if_wrong`, `status`, `reviewed_by`.

## Check the file

```bash
python validate.py
pytest
```

## Planned next steps

1. Review of every item by at least two Swahili speakers, one with financial-sector knowledge; record agreement.
2. Check reference points against public provider and regulator material and record the sources.
3. Grow the set to about 500 questions and evaluate models with confidence intervals, for example with [LLM-Eval-Harness](https://github.com/JairusTheAnalyst/LLM-Eval-Harness).

## Ethics and limits

No personal data is used. The set is for evaluation only and is not financial advice. A small set cannot separate close models.

## Licence

Proposed CC BY-NC-SA 4.0 for the data, to be confirmed with the language community and in line with Masakhane's licensing guidelines. Code: MIT.
