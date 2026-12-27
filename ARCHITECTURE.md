# Architecture

## Agreed boundaries

The command-line interface and the future PySide6 desktop interface call the same conversion core.
The core must operate without either interface. Each interface handles user interaction and displays results.

## Open design questions

The service contract, conversion engine, and internal document representation remain open.
A parser, shared document model, and exporter are possible components.
Select components only when the [requirements](REQUIREMENTS.md) justify them.
Keep PySide6 imports in the desktop interface. The command-line version must run without PySide6.
