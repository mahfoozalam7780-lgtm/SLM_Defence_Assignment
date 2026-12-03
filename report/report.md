# Defence Acronym Expansion Assistant

## 1. Objective

The aim of this project is to build a lightweight offline assistant for detecting and expanding acronyms used in Indian defence procurement and related technology text. For each recognized acronym, the program returns its configured expansion and a brief explanation.

The implementation is a transparent rule-based baseline. It runs locally without an internet connection and does not use a trained language model.

## 2. Data Sources and Provenance

The acronym inventory is currently embedded in `src/acronym_resolver.py`. The repository does not yet contain a source register or citations that verify each entry against an official publication. Relevant references to consult when validating the definitions include:

- Defence Acquisition Procedure (DAP 2020)
- Ministry of Defence publications
- Public procurement and defence acquisition documentation

Before treating the entries as authoritative, each definition should be checked against a reliable source and its source details recorded. The evaluation sentences in `data/test_set.csv` are project-authored examples rather than excerpts from those publications.

## 3. Data Preparation

The resolver's knowledge base is a structured Python dictionary. Each entry contains an acronym, its expansion, and a short meaning. For example:

| Acronym | Expansion | Meaning |
| --- | --- | --- |
| AoN | Acceptance of Necessity | Formal approval before procurement. |

The labeled evaluation dataset contains 100 examples, covering 20 acronyms with five examples per acronym. Each sentence is intended to contain one supported acronym and has one expected expansion.

## 4. Methodology

### Rule-Based Resolver

The program uses Python regular expressions to detect configured acronym strings at word boundaries, then retrieves the corresponding expansion and meaning from a dictionary.

```text
Input sentence
      |
      v
Regex acronym detection
      |
      v
Dictionary lookup
      |
      v
Acronym + expansion + meaning
```

Matching is case-sensitive. If multiple supported acronyms appear in a sentence, the resolver returns all matches in the order they appear in the dictionary.

**Example input:**

```text
The DAC approved the AoN.
```

**Example output:**

```text
AoN -> Acceptance of Necessity
DAC -> Defence Acquisition Council
```

## 5. Evaluation

Evaluation was performed using `src/evaluate.py` against the 100 labeled examples in `data/test_set.csv`. A prediction is counted as correct only when exactly one acronym is detected and its expansion exactly matches the expected answer.

| Metric | Value |
| --- | ---: |
| Test samples | 100 |
| Correct predictions | 100 |
| Accuracy on this test set | 100.00% |

The result demonstrates correctness on the included examples and covered acronym set. Since the dataset is small and was constructed to exercise the resolver's known entries, it does not estimate performance on unseen or naturally occurring defence documents.

## 6. Error Analysis

No errors occurred on the included evaluation dataset. The test set is designed around the resolver's known acronyms and one-acronym-per-sentence cases; it does not thoroughly test ambiguity, unknown terms, noisy text, or multiple acronyms in one sentence.

Potential failure cases include:

- Acronyms not included in the dictionary
- Acronyms whose meaning depends on context
- Different capitalization or malformed acronym spellings
- OCR errors or other text extraction noise
- Multiple acronym matches where a downstream evaluation expects only one

## 7. Limitations

- The acronym database is static and must be updated manually.
- The resolver does not disambiguate context-dependent terms.
- Only configured, case-matching acronyms are detected.
- The project does not summarize documents or process PDFs.
- The current evaluation set is small and not representative of real-world document distributions.
- Definitions have not yet been documented with per-entry source citations in this repository.

The system should be treated as an educational prototype, not an authoritative source for procurement, policy, or operational decisions.

## 8. Future Work

Possible improvements include:

- Add cited sources and review dates for every acronym definition.
- Expand the evaluation data with independently sourced and reviewed examples.
- Add context-aware disambiguation for terms with multiple meanings.
- Test processing of defence PDFs and OCR-extracted text.
- Explore retrieval-augmented generation or a small language model as a separate, carefully evaluated extension.
- Add tests for multiple matches, punctuation, and capitalization behavior.

## 9. Conclusion

This project demonstrates a simple offline method for detecting and expanding a fixed list of defence and technology acronyms. On its project-authored 100-item evaluation set, the resolver achieved 100 correct predictions. That result is limited to the included examples; broader, independently sourced testing and documented verification of definitions are needed before making claims about real-world performance or authoritative accuracy.
