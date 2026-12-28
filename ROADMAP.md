# Development roadmap

## Planning

Use the [Wayfinder map](docs/wayfinder/MAP.md) to settle requirements, architecture, and acceptance criteria.
Plan the complete architecture. Prepare detailed iterations only for the first version.

## First version

Deliver the [local PDF-to-Markdown command-line converter](REQUIREMENTS.md#first-version).
Start tests with the first observable behavior. Include each target platform in automated checks.

### Proposed sequence

The [iteration decision](docs/wayfinder/decisions/09-iterations.md) remains open. Each plan lists its prerequisites, changes, checks, and completion criteria.

| Iteration | Plan | Objective |
| --- | --- | --- |
| 1 | [Project setup](docs/iterations/001-setup.md) | Reproduce the development environment from a clean checkout. |
| 2 | [Output paths and first tests](docs/iterations/002-paths.md) | Determine the Markdown path without writing files. |
| 3 | [File validation and overwrite protection](docs/iterations/003-validation.md) | Reject invalid paths and protect existing files before conversion. |
| 4 | [First offline extraction](docs/iterations/004-engine.md) | Extract the text of one generated PDF on the CPU without network access. |
| 5 | [First command-line conversion](docs/iterations/005-cli.md) | Convert one text PDF to a local Markdown file from the command line. |
| 6 | [Automated platform checks](docs/iterations/006-automation.md) | Run the first conversion checks on all four target configurations. |
| 7 | [Text structure and code](docs/iterations/007-structure.md) | Keep reading order, headings, lists, and code in Markdown. |
| 8 | [Simple and complex tables](docs/iterations/008-tables.md) | Keep table contents and header relationships in the same document. |
| 9 | [Links and local images](docs/iterations/009-assets.md) | Keep links and referenced images usable when the output moves. |
| 10 | [Offline multilingual recognition](docs/iterations/010-ocr.md) | Recognize scanned and mixed pages in English, Ukrainian, and Russian. |
| 11 | [Engine evaluation and first-version review](docs/iterations/011-evaluation.md) | Decide whether the candidate meets the first-version requirements. |

Keep completed plans for reference. Record results and unresolved problems in [Progress](PROGRESS.md).

## Later work

Plan the PySide6 desktop interface after the first version.
Revisit batch conversion and additional formats when specific needs arise.
Defer packaging until the application is stable.
