# Local Document Converter requirements

## First version

- Convert one local PDF file to Markdown through a command-line interface (CLI).
- Before conversion, verify that the source file exists and is a regular file.
- Require a `.pdf` extension. Accept uppercase, lowercase, and mixed case.
- Verify that the converter can read the file, that the file is not empty, and that it contains valid PDF data.
- If validation fails, report the specific error and stop before creating output files or directories.
- By default, save the Markdown file in the source PDF directory. Replace the `.pdf` extension with `.md`.
- Let the user specify a different output directory through the CLI.
- If the specified output directory does not exist, create it and all missing parent directories automatically.
- If directory creation fails, stop and report an error.
- If an error occurs, keep the source PDF unchanged.
- If the output file does not exist, create it.
- If the output file exists, replace it only when the user specifies `--overwrite`. Otherwise, leave the file unchanged, stop, and display an error.
- Support all [PDF input types](docs/wayfinder/decisions/01-input.md). Use optical character recognition (OCR) for text on image-only pages.
- Support OCR for English, Ukrainian, and Russian, including documents that combine these languages.
- Automatically identify supported languages offline, including multiple languages on the same page.
- Let the user select one or more OCR languages manually. Keep the original text without translation.
- Run conversion locally on Windows, Linux, and macOS.
- Permit dependency and model downloads during initial setup.
- After setup, all application functions must work offline, including OCR.
- All conversions, including OCR, must work on the central processing unit (CPU) alone.
- Graphics processing unit (GPU) acceleration is optional. Installation must not require GPU-specific software.
- Target computers with at least 8 GB of system RAM.
- Keep document content on the local computer. Do not require external API keys.
- Maintain one Python codebase. Use platform-independent Python APIs when possible.
- Prefer dependencies with [permissive licenses](docs/wayfinder/decisions/06-engine.md#dependency-licenses--28122026), such as MIT or Apache 2.0.
- Use the same Python version on all required platforms. Select the latest stable release that all required dependencies support.
- Verify compatibility with the conversion engine, OCR libraries, and PySide6 before selecting the release. Exclude prereleases and experimental builds.
- Verify dependency compatibility on each required operating system and processor architecture combination.
- Automate tests and builds with GitHub Actions.

## Markdown fidelity

Preserve the logical reading order of documents with multiple columns.
Write the text in sequence without reproducing the visual column layout.

Preserve the original heading hierarchy, text, and numbering. Support all six Markdown heading levels.
Use the available PDF structure and formatting to identify headings. Bold text alone does not establish a heading.

Preserve numbered and bulleted lists, including nesting and combinations of both types.
Keep the original numbering when possible. Join wrapped lines within the same list item.
Distinguish list markers from ordinary punctuation.

Use Markdown for simple tables. Embed an HTML table in the Markdown file if a table has any of these features.

- Merged cells
- Multiple header levels
- Nested tables
- Multiline cells

Keep cell contents, row and column order, merged cells, and the relationships between headers and cells.
Keep text formatting within cells when possible.

Keep the original link text and destination for external hyperlinks, including email links.
Use `mailto:` for email addresses and angle brackets for visible URLs.
Convert internal links to Markdown anchors when possible.
If the destination is unknown, keep the original text without a link.
Make no network requests during conversion. Do not run executable PDF actions or include them in the output.

Extract images to a local directory beside the Markdown file. Replace the `.md` extension with `_assets` to name this directory.
Create the directory only when saving images. Use consistent file names, such as `image_001.png` and `image_002.jpg`.
Use paths relative to the Markdown file. Keep images in the original reading order.
Use available image descriptions as alternative text. Preserve the original image quality when possible.

Use backticks for inline code and fenced Markdown blocks for multiline code.
Keep the original indentation, whitespace, and line breaks.
Include the programming language identifier when the converter can identify the language with confidence. Otherwise, omit it.
Never execute extracted code.

## Command-line error reporting

Send successful results to standard output (`stdout`). Send descriptive error messages to standard error (`stderr`).
Return the exit code that matches the outcome.

| Exit code | Meaning |
| --- | --- |
| `0` | Successful conversion |
| `1` | Unexpected error |
| `2` | Invalid command-line arguments |
| `3` | Invalid source PDF |
| `4` | File system or permission error |
| `5` | Conversion failure |
| `6` | Output file already exists and the user did not specify `--overwrite` |

## First-version platforms

Support only releases that receive security updates. Limit Linux support to Ubuntu long-term support (LTS) releases and Fedora.

| Operating system | x86-64 | ARM64 |
| --- | --- | --- |
| Ubuntu LTS | Required | Deferred |
| Fedora | Required | Deferred |
| Windows | Required | Deferred |
| macOS | Deferred (Intel) | Required (Apple Silicon) |

Exclude 32-bit systems. Use the [approved Python and operating system versions](docs/wayfinder/decisions/10-versions.md) for initial development and compatibility checks.

## Extensions and distribution

- Allow additional OCR language models in future versions. Keep language selection independent of the conversion core when possible.

- Use PySide6 for the later desktop interface. Connect it to the same conversion core.
- Permit new conversion formats without a rewrite of either interface.
- After the application is stable, distribute platform-specific packages through GitHub Releases.
- Provide `.deb` packages for Ubuntu and `.rpm` packages for Fedora.

The [Wayfinder map](docs/wayfinder/MAP.md) tracks unresolved requirements.
