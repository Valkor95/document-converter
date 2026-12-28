# Iteration 4 — First offline extraction

## Objective

Extract the text of one generated PDF on the CPU without network access.

## Prerequisite

Complete [File validation and overwrite protection](003-validation.md).

## Planned changes

1. Prepare a [reference pair](../wayfinder/decisions/05-checks.md#reference-markdown-files--28122026) with a heading and two paragraphs.
2. Review required model licenses and prepare Docling with local models during setup.
3. Isolate Docling in the adapter. Validate PDF data before writing output.
4. Extract the document and inspect the text separately from Markdown export.

## Checks

Disconnect from the network after setup. Compare the extracted heading and paragraphs with the source. Try a text file renamed to `input.pdf`.

## Completion criteria

The text appears in order. Invalid data produces a source error without output. If offline extraction fails, review the candidate before extending the adapter.
