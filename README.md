# Defence Acronym Resolver

A small offline Python project that detects supported defence and technology acronyms in a sentence and returns each acronym's expansion and a short explanation.

## Features

- Recognizes 20 configured acronyms, including `AoN`, `DAC`, `DRDO`, `HAL`, `OEM`, `AI`, and `NLP`.
- Uses exact, case-sensitive acronym matching with word boundaries.
- Returns every recognized acronym found in the input sentence.
- Includes an interactive demo and a 100-row labeled evaluation dataset.
- Uses only the Python standard library; no external packages are required.

## Project Structure

```text
.
|-- data/
|   `-- test_set.csv
|-- src/
|   |-- acronym_resolver.py
|   |-- demo.py
|   `-- evaluate.py
|-- model_card.md
|-- README.md
`-- requirements.txt
```

## Requirements

Python 3.13.1 was used to run this project. The scripts use only the standard library, so there are no packages to install.

## Run the Demo

From the project root, enter the source directory and start the interactive demo:

```powershell
cd src
python demo.py
```

Enter a sentence when prompted, for example:

```text
The DAC approved the AoN and sent an RFI to the OEM.
```

The demo prints each recognized acronym, its expansion, and its short meaning. If no configured acronym is found, it prints `No acronym found`.

## Evaluate the Test Set

Run the evaluator from the `src` directory:

```powershell
python evaluate.py
```

The evaluator reads `../data/test_set.csv` relative to the current working directory. The current dataset contains 100 examples, with one expected acronym expansion per sentence. The observed result is:

```text
Total Samples : 100
Correct       : 100
Accuracy      : 100.00%
```

This is the score on this project's small, curated test set only. It should not be interpreted as a general accuracy estimate for unseen documents.

## Dataset Format

`data/test_set.csv` has three columns:

| Column | Description |
| --- | --- |
| `id` | Sequential example identifier |
| `sentence` | Sentence containing a supported acronym |
| `answer` | Expected full expansion |

## Limitations

- Only acronyms explicitly listed in `ACRONYMS` are recognized.
- Matching is case-sensitive, so differently capitalized forms may not be detected.
- The resolver does not disambiguate acronyms whose meaning depends on context.
- The evaluation set is small and was constructed to cover the configured entries; additional independent and real-world testing is needed before relying on results in operational settings.
