# Local Document Converter

Local Document Converter is a planned Python application for converting PDF files to Markdown on Windows, Linux, and macOS.

**Project status** — [Iteration 2](docs/iterations/002-paths.md) is complete.
The conversion core calculates the Markdown output path without creating files or directories.
The converter and installation packages are not yet available.

## Development setup

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/). We used uv 0.14.0 on Ubuntu.
2. Open a terminal in the root directory of a fresh checkout.
3. Create the virtual environment and install the development tools.

   ```sh
   uv sync --locked
   ```

   uv reads the Python version from `.python-version` and creates `.venv/`.
   If `uv.lock` needs an update, the command stops without changing the file.

4. Check the versions in the project environment. You can use `uv run` without activating the environment.

   ```sh
   uv run --locked python --version
   uv run --locked pytest --version
   uv run --locked ruff --version
   uv run --locked mypy --version
   ```

5. Compare the results with the [versions verified in Iteration 1](PROGRESS.md#29122026).

## Output path tests

Run the [output path tests](tests/test_paths.py) from the project root.

```sh
uv run pytest -v
```

To check the same paths from a different working directory, run these commands from the project root.

```sh
cd docs
uv run pytest -v ../tests
cd ..
```

## First release

The command-line interface will convert one local PDF file at a time.
The [PDF input scope](docs/wayfinder/decisions/01-input.md) includes text, scanned pages, and documents that combine both.
Examples include technical manuals with code, reports with tables and images, and scientific papers with multiple columns.

Scanned pages require optical character recognition (OCR).
We will evaluate [Docling](docs/wayfinder/decisions/06-engine.md) against the [Markdown requirements](REQUIREMENTS.md#markdown-fidelity).

## Desktop interface

A later release will add a PySide6 desktop interface. Both interfaces will use the same conversion core.
After the application is stable, GitHub Releases will provide separate packages for each operating system.

## Project documents

| Document | Contents |
| --- | --- |
| [Requirements](REQUIREMENTS.md) | Supported platforms and planned behavior |
| [Architecture](ARCHITECTURE.md) | Responsibilities of the core and interfaces |
| [Roadmap](ROADMAP.md) | Release sequence and iteration plans |
| [Progress](PROGRESS.md) | Dated updates and next steps |
| [Wayfinder map](docs/wayfinder/MAP.md) | Planning decisions |
| [Glossary](GLOSSARY.md) | Project terminology |
