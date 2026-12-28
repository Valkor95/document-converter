# Iteration 3 — File validation and overwrite protection

## Objective

Reject invalid paths and protect existing files before conversion.

## Prerequisite

Complete [Output paths and first tests](002-paths.md).

## Planned changes

1. Check source existence, file type, extension, read access, and size.
2. Check the output path and overwrite permission. Defer directory creation until PDF data validation succeeds.
3. Report failures through the [shared error structure](../../ARCHITECTURE.md#conversion-service-contract).

## Checks

Use temporary directories for missing, empty, unreadable, and non-PDF inputs. Test existing output with and without replacement permission.

## Completion criteria

Each failure identifies its cause and leaves the source and output unchanged. The next iteration covers PDF data validation.
