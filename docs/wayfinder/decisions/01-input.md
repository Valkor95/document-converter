---
parent: converter
created: "27.12.2026"
closed: "27.12.2026"
labels: ["wayfinder:grilling"]
status: closed
assignee: user
---
# PDF input scope

## Question

Which PDF types must the first version support, including scans, multiple columns, and complex tables?

## Resolution — 27.12.2026

The developer selected all PDF types so the converter can process varied documents.
The first version must accept text-based, scanned, and mixed PDFs.
Examples include code listings, complex tables, images, and scientific papers with multiple columns.
These examples do not limit the scope.

Evaluate optical character recognition (OCR) on image-only pages, including those in otherwise text-based documents.
Use representative examples of each layout when evaluating engines.
[Markdown fidelity](04-quality.md) will define what the output must preserve.
