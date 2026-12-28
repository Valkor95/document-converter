# Local Document Converter

Local Document Converter is a planned Python application for converting PDF files to Markdown on Windows, Linux, and macOS.

**Project status** — Planning is complete. Implementation has not started. There is no executable or installation package yet.

## First release

The command-line interface will convert one local PDF file at a time.
The [PDF input scope](docs/wayfinder/decisions/01-input.md) includes text, scanned pages, and documents that combine both.
Examples include technical manuals with code, reports with tables and images, and scientific papers with multiple columns.

Scanned pages require optical character recognition (OCR). The project has not yet selected a conversion engine or defined Markdown quality criteria.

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
