# Project progress

## 27.12.2026

- Confirmed the planning scope and documentation structure.
- Created the [local Wayfinder map](docs/wayfinder/MAP.md) and initial decision records.
- Added the [project overview](README.md).
- Selected PySide6 for the future desktop interface.
- Confirmed that the first version must support all [PDF input types](docs/wayfinder/decisions/01-input.md).
- Published the initial plan on the [public GitHub repository](https://github.com/Valkor95/document-converter).
- Adopted the [branch and pull request workflow](AGENTS.md#git-workflow).
- Confirmed [offline operation after setup](REQUIREMENTS.md#first-version), including OCR.

## 28.12.2026

- Confirmed [CPU-only conversion](REQUIREMENTS.md#first-version), including OCR. GPU acceleration is optional.
- Set the [minimum system RAM target](REQUIREMENTS.md#first-version) to 8 GB.
- Confirmed the [operating systems and processor architectures](REQUIREMENTS.md#first-version-platforms) for the first version.

### Current phase

Planning. Implementation has not started.

### Current discussion

[Runtime and offline operation](docs/wayfinder/decisions/02-runtime.md) remains open for Python version selection and compatibility checks for specific operating system releases.
