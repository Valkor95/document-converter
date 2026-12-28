---
parent: converter
created: "27.12.2026"
labels: ["wayfinder:grilling"]
status: closed
closed: "28.12.2026"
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

## Numbered and bulleted lists — 28.12.2026

The developer approved the [list requirements](../../../REQUIREMENTS.md#markdown-fidelity).
For the acceptance check, use a numbered list that starts at 3 and contains a nested bulleted list.
Wrap the first bullet across two lines in the PDF. Include the sentence “Version 2.1 is available.” after the list.
The Markdown must keep items 3 and 4 at the same level and the bullets under item 3.
The wrapped text must form one bullet. The sentence after the list must remain a separate paragraph.

## Tables — 28.12.2026

The developer approved the [table format rules](../../../REQUIREMENTS.md#markdown-fidelity).
Embedded HTML can represent a header that spans multiple columns.

For the acceptance check, use a simple table and a second table with a merged header above two columns.
The first table must use Markdown. The second must use HTML with the merged header above both columns.
Check that each value remains under the correct header in both tables.

## Hyperlinks — 28.12.2026

The developer approved the [hyperlink requirements](../../../REQUIREMENTS.md#markdown-fidelity).
For the acceptance check, use a document with the following examples.

| Source | Expected Markdown |
| --- | --- |
| Website link | `[Website](https://example.com)` |
| Email link | `[Email](mailto:user@example.com)` |
| Link to the Installation heading | `[Installation](#installation)` |
| Visible URL | `<https://example.com>` |
| Unknown destination labeled Appendix | `Appendix` |

Check that conversion makes no network requests and that executable actions do not run or appear in the output.

## Image extraction — 28.12.2026

The developer approved the [image extraction requirements](../../../REQUIREMENTS.md#markdown-fidelity).
Relative paths let users move the Markdown file and its image directory together.

For the acceptance check, use a PDF with a diagram between two paragraphs and the description “System architecture”.
Select `exports/` as the output directory for `manual.pdf`.
Expect `![System architecture](manual_assets/image_001.png)` between the paragraphs in `exports/manual.md` for a PNG diagram.
Move the Markdown file and its image directory together. Check that the diagram still appears.
For a text-only PDF, check that the converter creates no image directory.

## Resolution — 28.12.2026

The developer approved the [source code formatting rules](../../../REQUIREMENTS.md#markdown-fidelity).
Indentation can affect the meaning of code. An incorrect language identifier can mislead readers.

For the acceptance check, use inline code, an indented Python example, and a block with an unknown language.
Check the backticks, block fences, and whitespace. Only the Python block should have a language identifier.
Verify that conversion does not execute either example or the inline code.

This completes the Markdown fidelity decisions. The [conversion acceptance checks](05-checks.md) will define the sample files and expected results.

## Blocked by

- [PDF input scope](01-input.md)
