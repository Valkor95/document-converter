# Architecture

## Agreed boundaries

The command-line interface and the future PySide6 desktop interface call the same conversion core.
The core must operate without either interface. Each interface handles user interaction and displays results.

## Open design questions

Use [Docling as the primary candidate](docs/wayfinder/decisions/06-engine.md#resolution--28122026) when planning the conversion core.
The service contract, internal document representation, and final engine approval remain open.
A parser, shared document model, and exporter are possible components.
Select components only when the [requirements](REQUIREMENTS.md) justify them.
Keep PySide6 imports in the desktop interface. The command-line version must run without PySide6.
