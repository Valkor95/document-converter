---
parent: converter
created: "27.12.2026"
labels: ["wayfinder:grilling"]
status: open
assignee: Valkor95
---
# File handling and errors

## Question

How should the command-line interface validate input, select output paths, prevent accidental overwrites, and report failures?

## Output location — 28.12.2026

The developer approved the [output location rules](../../../REQUIREMENTS.md#first-version).
For example, the default output for `documents/manual.pdf` is `documents/manual.md`, even when the user runs the command from another directory.
If the user selects `exports/`, the output is `exports/manual.md`.

## Overwrite protection — 28.12.2026

The developer approved [explicit permission for file replacement](../../../REQUIREMENTS.md#first-version) to prevent accidental data loss.
The same rule applies to the default directory and any directory the user selects.
For example, if `exports/manual.md` exists, the command must preserve it and report an error unless the user specifies `--overwrite`.

## Missing output directories — 28.12.2026

The developer approved [automatic directory creation](../../../REQUIREMENTS.md#first-version) so scripts can select a new output path without a separate setup step.
For example, if the user selects `exports/manuals/` and neither directory exists, create `exports/` first, then `manuals/` inside it.
If either step fails, report the error and leave the source PDF unchanged.

## Source PDF validation — 28.12.2026

The developer approved [source validation before conversion](../../../REQUIREMENTS.md#first-version).
For example, a valid PDF named `manual.PdF` passes the extension check.
A text file renamed to `manual.pdf` passes the extension check but fails the PDF data check.
In the second case, report invalid PDF data and leave the output path unchanged.
