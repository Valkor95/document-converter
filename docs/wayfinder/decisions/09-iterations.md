---
parent: converter
created: "27.12.2026"
labels: ["wayfinder:grilling"]
status: open
assignee: Valkor95
---
# First-version iteration sequence

## Question

Which sequence of small changes gives each iteration an observable result and clear acceptance checks?

## Proposed sequence — 28.12.2026

The [roadmap](../../ROADMAP.md#proposed-sequence) puts file handling before the first engine dependency.
This lets us test path behavior independently and identify offline setup problems before adding complex document features.
The first command-line conversion provides a working example for automated checks.
Later iterations use it to distinguish extraction errors from export errors.

Docling remains a candidate. If the initial offline checks fail, revisit [engine selection](06-engine.md) before continuing.
The developer must approve the sequence before implementation starts.

## Blocked by

- [Conversion core contract](07-core.md)
- [Project tools and automation](08-tools.md)
