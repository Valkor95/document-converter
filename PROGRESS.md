# Project progress

## 27.12.2026

- Confirmed the planning scope and documentation structure.
- Created the [local Wayfinder map](docs/wayfinder/MAP.md) and initial decision records.
- Added the [project overview](README.md).
- Selected PySide6 for the future desktop interface.
- Confirmed that the first version must support all [PDF input types](docs/wayfinder/decisions/01-input.md).
- Published the initial plan on the [public GitHub repository](https://github.com/Valkor95/document-converter).
- Adopted the [branch and pull request workflow](AGENTS.md#git-workflow).
- Confirmed [offline operation after setup](REQUIREMENTS.md#first-version), including OCR.

## 28.12.2026

- Confirmed [CPU-only conversion](REQUIREMENTS.md#first-version), including OCR. GPU acceleration is optional.
- Set the [minimum system RAM target](REQUIREMENTS.md#first-version) to 8 GB.
- Confirmed the [operating systems and processor architectures](REQUIREMENTS.md#first-version-platforms) for the first version.
- Approved the [Python version policy](docs/wayfinder/decisions/02-runtime.md#resolution--28122026). Exact versions still require compatibility checks.

- Approved the [default output location and custom output directory](docs/wayfinder/decisions/03-files.md#output-location--28122026).
- Approved [overwrite protection](docs/wayfinder/decisions/03-files.md#overwrite-protection--28122026) for existing output files.
- Approved [automatic creation of missing output directories](docs/wayfinder/decisions/03-files.md#missing-output-directories--28122026).
- Approved [source PDF validation](docs/wayfinder/decisions/03-files.md#source-pdf-validation--28122026) before conversion or output creation.
- Approved [command-line error reporting](REQUIREMENTS.md#command-line-error-reporting) and closed [File handling and errors](docs/wayfinder/decisions/03-files.md).
- Approved [logical reading order](docs/wayfinder/decisions/04-quality.md#reading-order--28122026) for documents with multiple columns.
- Approved [heading hierarchy](docs/wayfinder/decisions/04-quality.md#heading-hierarchy--28122026) for all six Markdown heading levels.
- Approved [numbered and bulleted lists](docs/wayfinder/decisions/04-quality.md#numbered-and-bulleted-lists--28122026), including mixed and nested lists.
- Approved [Markdown for simple tables and embedded HTML for complex tables](docs/wayfinder/decisions/04-quality.md#tables--28122026).
- Approved [hyperlink handling](docs/wayfinder/decisions/04-quality.md#hyperlinks--28122026) for external and internal links.
- Approved [local image extraction](docs/wayfinder/decisions/04-quality.md#image-extraction--28122026) with relative paths and alternative text.
- Approved [source code formatting](REQUIREMENTS.md#markdown-fidelity) and closed [Markdown fidelity](docs/wayfinder/decisions/04-quality.md).
- Approved [test document selection and redistribution rules](docs/wayfinder/decisions/05-checks.md#test-documents--28122026).
- Approved [separate checks for extraction, Markdown export, and complete conversion](docs/wayfinder/decisions/05-checks.md#conversion-verification--28122026).
- Approved [reference Markdown files](docs/wayfinder/decisions/05-checks.md#reference-markdown-files--28122026) for generated test PDFs.
- Approved [Markdown comparison rules](docs/wayfinder/decisions/05-checks.md#markdown-comparison--28122026) that permit equivalent formatting.
- Approved [character and word error rates](docs/wayfinder/decisions/05-checks.md#ocr-accuracy--28122026) for scanned documents. Acceptance limits remain open.
- Approved [OCR for English, Ukrainian, and Russian](docs/wayfinder/decisions/05-checks.md#ocr-languages--28122026), including multilingual documents.
- Approved [offline language detection and manual selection](docs/wayfinder/decisions/05-checks.md#language-detection--28122026) for multilingual pages.
- Approved [separate checks for seven scan conditions](docs/wayfinder/decisions/05-checks.md#scan-quality--28122026). Error limits remain open.
- Approved [six performance and resource measurements](docs/wayfinder/decisions/05-checks.md#performance-measurements--28122026) for comparing conversion engines.
- Approved [separate cold and warm start measurements](docs/wayfinder/decisions/05-checks.md#conversion-timing--28122026).
- Approved [five runs per performance test](docs/wayfinder/decisions/05-checks.md#resolution--28122026) and completed the acceptance check plan.
- Confirmed a [preference for permissive dependency licenses](docs/wayfinder/decisions/06-engine.md#dependency-licenses--28122026).
- Deferred [Intel Mac support](docs/wayfinder/decisions/06-engine.md#platform-review--28122026). Apple Silicon remains a first-release requirement.
- Selected [Docling for evaluation](docs/wayfinder/decisions/06-engine.md#resolution--28122026). Final approval remains pending.
- Approved the [shared conversion service, Docling adapter, and initial document model](docs/wayfinder/decisions/07-core.md#conversion-core-architecture--28122026).
- Approved the [conversion service contract](ARCHITECTURE.md#conversion-service-contract) for both interfaces.
- Approved the [initial development tools and automation plan](docs/wayfinder/decisions/08-tools.md#resolution--28122026). We can revise these choices as needed.
- Approved [CPython 3.14.11 and four initial test systems](docs/wayfinder/decisions/10-versions.md). Compatibility checks remain pending.
- Approved the [11 first-version iterations](ROADMAP.md#approved-sequence) and completed all ten [Wayfinder decisions](docs/wayfinder/MAP.md).

## 29.12.2026

Completed [Iteration 1 — Project setup](docs/iterations/001-setup.md) on Ubuntu with uv 0.14.0.

- Recorded the CPython version in `.python-version` and the dependency versions in `uv.lock`.
- Configured pytest, Ruff, and mypy in `pyproject.toml`. Excluded `.venv/` from Git.
- Checked the lock file with `uv lock --check`.
- Copied only `.python-version`, `pyproject.toml`, and `uv.lock` to a temporary directory.
- Created a second environment with `uv sync --locked`. Both environments used the same versions.

| Component | Verified version |
| --- | --- |
| CPython | 3.14.11 |
| pytest | 9.2.0 |
| Ruff | 0.17.8 |
| mypy | 2.5.0 |

`diff` returned exit code `0`. The original and copied lock files were identical after setup.
Verification on Fedora, Windows, and macOS remains pending.

## 02.01.2027

Completed [Iteration 2 — Output paths and first tests](docs/iterations/002-paths.md) on Ubuntu.

- Added `get_output_path` to `document_converter/paths.py`. It selects the default or custom output directory without writing files or creating directories.
- Added six test cases in `tests/test_paths.py` for relative paths, spaces, multiple dots, mixed-case extensions, and custom output directories.
- Set `pythonpath = ["."]` in `pyproject.toml` so pytest can import `document_converter` from both working directories.
- All six cases passed with `uv run pytest -v` from the project root and `uv run pytest -v ../tests` from `docs/`.
- Ruff and mypy reported no errors before the pytest configuration change.

### Next step

Start [Iteration 3 — File validation and overwrite protection](docs/iterations/003-validation.md).
Reject invalid paths and protect existing files before conversion.
