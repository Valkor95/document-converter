# Iteration 7 — Text structure and code

## Objective

Keep reading order, headings, lists, and code in Markdown.

## Prerequisite

Complete [Automated platform checks](006-automation.md).

## Planned changes

1. Prepare separate examples for columns, headings, mixed lists, and code.
2. Check the extracted structure before changing the exporter.
3. Preserve the [approved formatting](../../REQUIREMENTS.md#markdown-fidelity) in the output.

## Checks

Use the [Markdown comparison rules](../wayfinder/decisions/05-checks.md#markdown-comparison--28122026). Include wrapped list items, ordinary bold text, and indented code with an unknown language.

## Completion criteria

Columns read in order. Heading levels and list nesting match the references. Code keeps its whitespace and never executes.
