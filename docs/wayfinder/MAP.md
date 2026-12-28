---
id: converter
labels: ["wayfinder:map"]
created: "27.12.2026"
status: closed
closed: "28.12.2026"
---
# Local Document Converter planning

## Destination

Agree on the [requirements](../../REQUIREMENTS.md), [architecture](../../ARCHITECTURE.md), and [roadmap](../../ROADMAP.md).
Finish when the first version has small, testable iterations and no unresolved decisions that prevent implementation.

## Notes

Use Wayfinder. For discussions, use Grilling and Domain Modeling.
Use the [glossary](../../GLOSSARY.md) for project terms.
The [architecture](../../ARCHITECTURE.md) records the initial constraints. Candidate tools require separate approval.

### Local Markdown tracker

Each file in [Decisions](decisions/) is a child issue. Its filename without the extension is its permanent identifier.
Select open records with no assignee and all prerequisites closed. Use filename order unless the developer selects another available record.
Set the assignee before work. Resolve one discussion per session with the developer.
Append a resolution comment with the choice, reason, evidence, consequences, and remaining uncertainty.
Close the record and add a named link with a short summary below.

## Decisions so far

- 27.12.2026 — [PDF input scope](decisions/01-input.md) includes all PDF types, including scanned and mixed documents.
- 28.12.2026 — [Runtime and offline operation](decisions/02-runtime.md) defines offline, hardware, platform, and Python version requirements.
- 28.12.2026 — [File handling and errors](decisions/03-files.md) defines validation, output paths, overwrite protection, and command-line error reporting.

- 28.12.2026 — [Markdown fidelity](decisions/04-quality.md) defines how to preserve document structure, tables, links, images, and code.
- 28.12.2026 — [Conversion acceptance checks](decisions/05-checks.md) defines the test documents, expected results, and performance comparison method.

- 28.12.2026 — [Conversion engine selection](decisions/06-engine.md) identifies Docling as the primary candidate. Final approval requires evaluation.
- 28.12.2026 — [Conversion core contract](decisions/07-core.md) defines the shared service, adapter, and structures for requests, results, and errors.
- 28.12.2026 — [Project tools and automation](decisions/08-tools.md) records the initial tool selection and GitHub Actions plan.
- 28.12.2026 — [Python and operating system versions](decisions/10-versions.md) sets CPython 3.14.11 and four initial test systems.
- 28.12.2026 — [First-version iteration sequence](decisions/09-iterations.md) records approval of 11 iterations from project setup through evaluation.

## Not yet specified

No planning decisions remain open. The [first-version roadmap](../../ROADMAP.md#approved-sequence) includes platform checks, sample evaluation, and final engine review.

## Out of scope

Application implementation, dependency installation, and packaging are outside this planning effort.
Detailed plans for the desktop interface, batch conversion, and other formats belong to later work.
