---
parent: converter
created: "28.12.2026"
labels: ["wayfinder:grilling"]
status: closed
closed: "28.12.2026"
assignee: Valkor95
---
# Python and operating system versions

## Question

Which Python and operating system versions support the selected dependencies on all [required platforms](../../../REQUIREMENTS.md#first-version-platforms)?

## Initial Python version — 28.12.2026

Use standard CPython 3.14.11 on all four configurations for the initial compatibility checks.
The [Python release list](https://www.python.org/downloads/) identifies 3.14.11 as the latest patch in the 3.14 series on the review date.
[Docling](https://docling-project.github.io/docling/faq/) explicitly supports Python 3.14.
Its [Python 3.15 review](https://github.com/docling-project/docling/issues/4936) remains open and reports additional source builds for some dependencies.
Reconsider Python 3.15 when the selected dependencies have documented support across the target platforms.

[PyTorch](https://pypi.org/project/torch/), [Docling Parse](https://pypi.org/project/docling-parse/), and [PySide6](https://pypi.org/project/PySide6/) list Python 3.14.
So do [pytest](https://pypi.org/project/pytest/), [Ruff](https://pypi.org/project/ruff/), and [mypy](https://pypi.org/project/mypy/).
Use the [CPU packages](https://download.pytorch.org/whl/cpu/torch/) for PyTorch on Linux and Windows.

These sources describe individual packages. The combined environment, offline OCR, and the 8 GB memory target still require verification.

## Operating systems for initial tests

| Test system | Security updates | [GitHub runner](https://github.com/actions/runner-images#available-images) and test coverage |
| --- | --- | --- |
| Ubuntu 24.04 LTS x86-64 | [Standard security maintenance until May 2029](https://ubuntu.com/about/release-cycle) | Use `ubuntu-24.04`. |
| [Fedora 44](https://fedoramagazine.org/announcing-fedora-linux-44/) x86-64 | [About 13 months](https://fedoraproject.org/wiki/FedoraMyths) from April 2026 | Use a [Fedora 44 container](https://docs.github.com/en/actions/how-tos/write-workflows/choose-where-workflows-run/run-jobs-in-a-container) on `ubuntu-24.04`. Check desktop behavior on native Fedora separately. |
| Windows 11 25H2 x86-64 | [Home and Pro support until October 2027](https://learn.microsoft.com/en-us/lifecycle/products/windows-11-home-and-pro) | `windows-2025` runs Windows Server 2025. Test Windows 11 separately. |
| macOS Tahoe 26 on Apple Silicon | [Apple lists security updates for Tahoe](https://support.apple.com/en-us/100100). | Use `macos-26` on ARM64. |

## Resolution — 28.12.2026

The developer approved CPython 3.14.11 for initial development and the four test systems listed above.
The selected packages document support for Python 3.14. Verify that they work together on each target system during implementation.

## Blocked by

- [Conversion engine selection](06-engine.md)
- [Project tools and automation](08-tools.md)
