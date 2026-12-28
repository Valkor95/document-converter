---
parent: converter
created: "27.12.2026"
labels: ["wayfinder:grilling"]
status: closed
closed: "28.12.2026"
assignee: Valkor95
---
# Conversion engine selection

## Question

Which engine should guide architecture planning, and what evidence must we collect before final approval?

## Platform review — 28.12.2026

The [Docling installation guide](https://docling-project.github.io/docling/getting_started/installation/) lists Linux, Windows, and macOS.
Its Intel Mac instructions specify PyTorch 2.2.2 and Python 3.12 or earlier.
Under our [shared Python policy](../../../REQUIREMENTS.md#first-version), including Intel Macs would apply that restriction to every platform.
The [PyTorch security advisory](https://github.com/pytorch/pytorch/security/advisories/GHSA-53q9-r3pm-6pq6) includes 2.2.2 in the affected versions for a model loading vulnerability.
The advisory alone does not establish whether Docling uses the affected operation.
The developer deferred Intel Mac support until a suitable dependency configuration is available.
The first release still requires Apple Silicon support.

[PyMuPDF lists binary packages](https://pymupdf.readthedocs.io/en/latest/installation.html) for Windows and Linux x86-64 and both Mac architectures.
[PyMuPDF now includes layout analysis and PyMuPDF4LLM](https://pymupdf.readthedocs.io/en/latest/changes.html).
Package availability does not confirm the complete OCR setup on Ubuntu LTS, Fedora, Windows, or either Mac architecture.

## Dependency licenses — 28.12.2026

The developer prefers permissive dependency licenses to keep distribution options open.
This preference does not exclude other licenses or determine the license for the converter itself.

## Resolution — 28.12.2026

The developer selected Docling as the primary candidate for content extraction and document structure recognition.
Its MIT license and document structure features match the project preferences.
Evaluate Tesseract for multilingual optical character recognition (OCR). Keep PyMuPDF as an alternative.

This decision permits architecture planning. Final engine approval remains pending.
No project results are available for the [acceptance checks](05-checks.md).
Verify conversion accuracy, offline operation, and memory use on the [four required configurations](../../../REQUIREMENTS.md#first-version-platforms).
Include mixed-language pages, complex tables, and CPU-only conversion on a computer with 8 GB of RAM.
Review the redistribution terms for each required model.

## Engine comparison — 28.12.2026

### Docling

[Docling](https://github.com/docling-project/docling) identifies reading order, table structure, and code.
It can export the same document to structured JSON, Markdown, and HTML.
This lets us inspect extraction separately from Markdown export.

Docling supports [CPU-only PyTorch](https://docling-project.github.io/docling/getting_started/installation/).
By default, Docling downloads models on first use.
For offline conversion, [download the selected models during setup](https://docling-project.github.io/docling/usage/advanced_options/#model-prefetching-and-offline-usage) and set `artifacts_path` to their local directory.

The [MIT license](https://github.com/docling-project/docling#license) covers the Docling code.
The [Heron layout model](https://huggingface.co/docling-project/docling-layout-heron) uses Apache-2.0.
The [model collection that includes TableFormer](https://huggingface.co/docling-project/docling-models) lists CDLA-Permissive-2.0 and Apache-2.0.
Confirm which terms apply to each selected model before redistribution.

### PyMuPDF4LLM

[PyMuPDF4LLM](https://pymupdf.readthedocs.io/en/latest/pymupdf4llm/api.html) exposes the PyMuPDF conversion functions.
[PyMuPDF 2.0](https://github.com/pymupdf/PyMuPDF) supports local CPU processing, multiple columns, reading order, and offline operation after installation.
The [conversion functions](https://pymupdf.readthedocs.io/en/latest/classes/document/conversion.html) support Markdown, JSON, image files, and HTML table output.
The table setting applies to the conversion.
Check whether the converter must select the output format separately for each table.

[PyMuPDF4LLM](https://github.com/pymupdf/pymupdf4llm) lists AGPL-3.0.
Artifex offers [AGPL and commercial licenses for PyMuPDF and MuPDF](https://pymupdf.readthedocs.io/en/latest/about.html).
Separate redistribution terms for the layout model remain unconfirmed.

### Offline OCR with Tesseract

[Tesseract](https://github.com/tesseract-ocr/tesseract#license) and its [fast language models](https://github.com/tesseract-ocr/tessdata_fast) use Apache-2.0.
Install the [English, Ukrainian, and Russian language data](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html) during setup.
For manual selection, [Docling](https://docling-project.github.io/docling/concepts/OCR/) accepts `lang=["eng", "ukr", "rus"]`.
[PyMuPDF](https://pymupdf.readthedocs.io/en/latest/ocr/index.html) accepts `ocr_language="eng+ukr+rus"` and can automatically select pages for OCR.

[Docling with an empty language list](https://docling-project.github.io/docling/_generated/examples/tesseract_lang_detection/) detects page orientation and script with additional `osd` and script models.
Script detection alone cannot distinguish Ukrainian from Russian.
Neither documented configuration establishes [automatic identification of multiple languages on one page](05-checks.md#language-detection--28122026).

## Blocked by

- [Runtime and offline operation](02-runtime.md)
- [Conversion acceptance checks](05-checks.md)
