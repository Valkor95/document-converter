# Iteration 2 — Output paths and first tests

## Objective

Determine the Markdown path without writing files.

## Prerequisite

Complete [Project setup](001-setup.md).

## Planned changes

1. Use the [service contract](../../ARCHITECTURE.md#conversion-service-contract) to define the request inputs.
2. Derive the default output path from the source path.
3. Apply a custom output directory when the user supplies one.

## Checks

Use pytest to check relative paths, spaces, multiple dots, and mixed-case extensions. Run the same checks from a different working directory.

## Completion criteria

The default path for `docs/user.v2.PdF` is `docs/user.v2.md`. Selecting `exports/` gives `exports/user.v2.md`. No files or directories change.
