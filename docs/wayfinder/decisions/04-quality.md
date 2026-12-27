---
parent: converter
created: "27.12.2026"
labels: ["wayfinder:grilling"]
status: open
assignee: Valkor95
---
# Markdown fidelity

## Question

Which reading order, headings, lists, tables, links, images, and code must the Markdown preserve?

## Reading order — 28.12.2026

The developer approved the [reading order requirement](../../../REQUIREMENTS.md#markdown-fidelity).

For the acceptance check, use a page with a heading across two columns.
The text continues from paragraphs 1 and 2 in the left column to paragraphs 3 and 4 in the right column.
The Markdown must contain the heading followed by paragraphs 1, 2, 3, and 4 in that order.
The sequence 1, 3, 2, 4 fails this check because it mixes the columns.

## Heading hierarchy — 28.12.2026

The developer approved the [heading requirements](../../../REQUIREMENTS.md#markdown-fidelity).
Preserving the hierarchy lets Markdown tools generate a table of contents.

For the acceptance check, use a PDF with a title, numbered headings, and bold text within a paragraph.
For this example, the expected Markdown headings are `# Manual`, `## 1 Setup`, `### 1.1 Installation`, and `#### 1.1.1 Windows`.
Check levels five and six with two deeper headings. The bold text must remain part of the paragraph.

## Blocked by

- [PDF input scope](01-input.md)
