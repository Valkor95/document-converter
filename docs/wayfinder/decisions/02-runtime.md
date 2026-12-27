---
parent: converter
created: "27.12.2026"
labels: ["wayfinder:grilling"]
status: open
assignee: Valkor95
---
# Runtime and offline operation

## Question

Which operating system versions, Python versions, and hardware limits must the converter support?

## Offline operation — 27.12.2026

The developer approved the [offline requirements](../../../REQUIREMENTS.md#first-version).
Initial setup must provide all models necessary for conversion.
Include a scanned PDF in acceptance checks with the network disconnected.
Keep this decision open until we agree on the runtime and hardware limits.

## Hardware requirements — 28.12.2026

The developer approved [CPU-only operation](../../../REQUIREMENTS.md#first-version) to support computers without a dedicated GPU.
Conversion can take longer on less powerful computers.
For each target operating system, include an offline OCR check without GPU acceleration or GPU-specific dependencies.
Memory limits and supported operating system and Python versions remain open.
