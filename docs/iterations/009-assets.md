# Iteration 9 — Links and local images

## Objective

Keep links and referenced images usable when the output moves.

## Prerequisite

Complete [Simple and complex tables](008-tables.md).

## Planned changes

1. Convert supported links and keep the text of unresolved links. Exclude executable actions.
2. Save images beside the Markdown file in the approved assets directory. Apply overwrite protection to image files.
3. Keep descriptions and reading order. Generate relative image paths.

## Checks

Use the [link and image examples](../wayfinder/decisions/04-quality.md#hyperlinks--28122026). Move the output and its assets together. Check a text-only PDF and an existing image path.

## Completion criteria

Images remain visible after the move. Text-only input creates no image directory. Conversion makes no network requests and preserves protected files.
