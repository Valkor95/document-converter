---
parent: converter
created: "27.12.2026"
labels: ["wayfinder:grilling"]
status: open
assignee: Valkor95
---
# Conversion core contract

## Question

What inputs, outputs, errors, and document representation does the shared core need for both interfaces?

## Conversion core architecture — 28.12.2026

The developer approved the [shared conversion service and Docling adapter](../../../ARCHITECTURE.md#conversion-core).
The service keeps validation and file handling consistent across both interfaces.
The adapter isolates changes to the conversion engine from the interfaces.
Use the Docling document model initially to avoid duplicating its representation.
Introduce a custom document model only when a specific requirement justifies it.

## Blocked by

- [Conversion engine selection](06-engine.md)
