# Model Card: Defence Acronym Resolver

## Summary

The Defence Acronym Resolver is an offline, deterministic Python program that searches input text for a fixed list of defence and technology acronyms. For each match, it returns the acronym, its configured expansion, and a short explanatory meaning.

Despite the project context, this implementation is **not a trained machine-learning model or a large language model**. It uses a hand-maintained dictionary and regular-expression word-boundary matching.

## Model Details

- **System type:** Rule-based acronym lookup
- **Implementation:** Python standard library (`re` module)
- **Acronym inventory:** 20 entries defined in `src/acronym_resolver.py`
- **Matching behavior:** Case-sensitive; matches configured acronym strings at word boundaries
- **Output:** A list of dictionaries containing `acronym`, `expansion`, and `meaning`
- **External services:** None; processing runs locally and offline

## Intended Use

The resolver is intended as an educational prototype and demonstration of basic acronym detection and expansion. It can help users inspect text containing one or more acronyms from its configured inventory.

## Out-of-Scope Use

Do not use the output as authoritative procurement, legal, policy, intelligence, or operational advice. Do not rely on it as the sole means of interpreting official documents or making decisions. A human with appropriate subject-matter knowledge should verify expansions and their interpretation.

## Data

The acronym definitions are stored directly in the source code. The accompanying `data/test_set.csv` contains 100 project-authored examples: five sentences for each configured acronym, with one expected expansion per sentence. It is a small functional test set, not a representative sample of real defence documents. It contains no external user submissions or private records.

## Evaluation

`src/evaluate.py` checks each row in the CSV. A row is counted as correct only when the resolver finds exactly one acronym and its expansion exactly matches the expected answer.

| Metric | Result |
| --- | ---: |
| Test examples | 100 |
| Correct | 100 |
| Exact-match accuracy on this test set | 100.00% |

This result measures performance on the included examples only. Since the dataset was written to exercise the resolver's known acronym list and matching behavior, it does not establish performance on unseen or naturally occurring text.

## Limitations and Risks

- Unlisted acronyms are not detected.
- Acronym detection is case-sensitive.
- The system does not use context to resolve ambiguous or domain-dependent meanings.
- Punctuation and word-boundary behavior follows Python regular expressions and may not cover every text format or writing convention.
- A match indicates only that a configured string was found; it does not confirm that the expansion is correct for that particular context.
- The evaluation set is limited in size and variety, so broader testing is needed before any consequential use.

## Maintenance

Add or update entries in `ACRONYMS` in `src/acronym_resolver.py`, then add representative examples to `data/test_set.csv` and rerun the evaluator from the `src` directory. Definitions should be checked against reliable, current sources before being used in formal materials.
