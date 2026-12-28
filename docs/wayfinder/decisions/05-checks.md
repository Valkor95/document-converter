---
parent: converter
created: "27.12.2026"
labels: ["wayfinder:grilling"]
status: closed
closed: "28.12.2026"
assignee: Valkor95
---
# Conversion acceptance checks

## Question

Which representative files and expected results demonstrate correct conversion and distinguish extraction errors from export errors?

## Test documents — 28.12.2026

The developer approved two types of test documents.

- Use generated PDFs to check individual features against known expected results.
- Use PDFs from actual use to evaluate conversion quality across different document layouts.

Compare all conversion engines with the same documents and [requirements](../../../REQUIREMENTS.md).
Keep private documents outside the public repository.
Include a test document in the public repository only if its license permits redistribution.

| Example document | What to check |
| --- | --- |
| Plain text | Text accuracy and paragraph structure |
| Technical manual | Headings, lists, and code |
| Scientific paper | Reading order across columns |
| Financial report | Complex tables |
| Illustrated manual | Images and captions |
| Scanned document | Optical character recognition accuracy |
| Mixed document | Pages with selectable text and scanned pages |
| Invalid document | Validation and error reporting |

## Conversion verification — 28.12.2026

The developer approved three checks to help identify the cause of conversion errors.

1. **Extraction** — Compare the extracted text, structure, reading order, tables, and images with the expected content of the source PDF.
2. **Markdown export** — Use known input to verify the Markdown and image references independently of PDF extraction.
3. **Complete conversion** — Convert the source PDF and compare the resulting Markdown and image files with the expected output.

For example, a missing heading in the extracted content indicates an extraction error.
If the exporter receives a level-two heading but produces an ordinary paragraph, the error occurs during export.

## Reference Markdown files — 28.12.2026

The developer approved a reference Markdown file for each generated test PDF.
Store each pair in a separate directory under `tests/fixtures/`.
Name the generated PDF `input.pdf` and the reference Markdown file `expected.md`.
For example, the heading test uses `tests/fixtures/headings/input.pdf` and `tests/fixtures/headings/expected.md`.

Compare the conversion result with the reference file to detect errors after changes to the application or its dependencies.

## Markdown comparison — 28.12.2026

Compare the structure and content of the output with `expected.md`.
Accept formatting differences only when they preserve both structure and content.
For example, indentation inside a code block can change the meaning of the code.

| Difference from the reference file | Result |
| --- | --- |
| Equivalent bullet markers (`-` or `*`) | Pass |
| Windows or Linux line endings | Pass |
| Missing paragraph | Fail |
| Incorrect heading level | Fail |
| Incorrect table contents | Fail |
| Changed code indentation | Fail |
| Missing image reference | Fail |

## OCR accuracy — 28.12.2026

Measure optical character recognition (OCR) accuracy separately from Markdown structure.
Compare the recognized text with the reference text for each scan.

| Measurement | Calculation |
| --- | --- |
| Character error rate (CER) | Minimum number of character substitutions, deletions, and insertions divided by the reference character count |
| Word error rate (WER) | Minimum number of word substitutions, deletions, and insertions divided by the reference word count |

Set acceptance limits for both rates after evaluating representative scanned documents.

## OCR languages — 28.12.2026

The developer approved [multilingual OCR](../../../REQUIREMENTS.md#first-version).
Include a scan for each supported language and a scan that combines supported languages in one document.
Compare each result with its reference text. Record both error rates for each sample so that differences between languages remain visible.

## Language detection — 28.12.2026

The developer approved [offline language detection and manual selection](../../../REQUIREMENTS.md#first-version).
Technical documents can contain English terms within Ukrainian or Russian explanations.

1. Use a scanned page with English, Ukrainian, and Russian text.
2. Disconnect from the network after setup.
3. Convert the page with automatic language detection.
4. Select all three languages manually and repeat the conversion.
5. Compare both results with the same reference text. Check that each passage remains in its original language.

## Scan quality — 28.12.2026

Evaluate each scan condition separately. Record the [OCR error rates](#ocr-accuracy--28122026) for each condition so that the results show where recognition accuracy decreases.

| Scan condition | What to check |
| --- | --- |
| High resolution | Establish a baseline for recognition accuracy. |
| Low resolution | Check which characters and words the converter recognizes. |
| Rotated pages | Check page orientation. |
| Skewed pages | Check text alignment. |
| Background noise | Measure recognition accuracy in the presence of noise. |
| Uneven lighting | Check text visibility in bright and dark areas. |
| Faded text | Identify where the converter can no longer recognize text. |

Set acceptable error rates after collecting and evaluating representative samples.

## Performance measurements — 28.12.2026

Use the same hardware and test documents for each conversion engine.
Record performance and resource use separately from conversion quality.

| Measurement | Unit |
| --- | --- |
| Conversion time | Seconds |
| Processing speed | Pages per minute |
| Peak memory use | MB |
| CPU use | % |
| Model storage requirements | MB or GB |
| Output file size | KB or MB |

## Conversion timing — 28.12.2026

Record cold and warm start times separately for the same document and hardware.

| Measurement | Start | End |
| --- | --- | --- |
| Cold start | Start the application before it loads the models. | The first conversion finishes. |
| Warm start | Start another conversion in the same process with the models already in memory. | That conversion finishes. |

The cold start includes application startup and model loading.
The warm start measures conversion time when the application can reuse the loaded models.

## Resolution — 28.12.2026

The developer approved the acceptance check plan and the following procedure for repeated measurements.

1. Use the same test conditions for each engine.
2. Run each performance test five times. For timing tests, run five cold starts and five warm starts separately.
3. Record all five results for each set.
4. Record the minimum, median, and maximum for each set.
5. Use the median to compare engines.

The median limits the effect of unusually high or low measurements.
The plan defines how to evaluate engines. Actual results and OCR acceptance limits still depend on representative samples.

## Blocked by

- [Markdown fidelity](04-quality.md)
- [File handling and errors](03-files.md)
