---
parent: converter
created: "27.12.2026"
labels: ["wayfinder:grilling"]
status: closed
closed: "28.12.2026"
assignee: Valkor95
---
# First-version iteration sequence

## Question

Which sequence of small changes gives each iteration an observable result and clear acceptance checks?

## Resolution — 28.12.2026

The developer approved all 11 iterations in the [roadmap](../../ROADMAP.md#approved-sequence).
The sequence puts file handling before the first engine dependency.
This lets us test path behavior independently and identify offline setup problems before adding complex document features.
The first command-line conversion provides a working example for automated checks.
Later iterations use it to distinguish extraction errors from export errors.

Docling remains a candidate. If the initial offline checks fail, revisit [engine selection](06-engine.md) before continuing.

## Blocked by

- [Conversion core contract](07-core.md)
- [Project tools and automation](08-tools.md)
