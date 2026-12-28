# Architecture

## Agreed boundaries

The command-line interface and the future PySide6 desktop interface call the same conversion core.
The core must operate without either interface. Each interface handles user interaction and displays results.
Keep PySide6 imports in the desktop interface. The command-line version must run without PySide6.

## Conversion core

Both interfaces call one conversion service. The service coordinates input validation, conversion, and file operations.
The service calls a small adapter that contains all operations specific to Docling.
The adapter uses the Docling document model internally. Neither interface depends on Docling.
See the [conversion core decision](docs/wayfinder/decisions/07-core.md#conversion-core-architecture--28122026) for the rationale.

## Open design questions

The service inputs, results, and errors remain open.
[Docling](docs/wayfinder/decisions/06-engine.md#resolution--28122026) remains a candidate pending evaluation.
