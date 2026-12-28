---
parent: converter
created: "27.12.2026"
labels: ["wayfinder:grilling"]
status: open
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

## Blocked by

- [Markdown fidelity](04-quality.md)
- [File handling and errors](03-files.md)
