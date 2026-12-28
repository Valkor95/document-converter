---
parent: converter
created: "27.12.2026"
labels: ["wayfinder:grilling"]
status: closed
closed: "28.12.2026"
assignee: Valkor95
---
# Project tools and automation

## Question

Which environment, command-line, test, and quality tools meet the platform and GitHub Actions requirements after compatibility and license review?

## Automation — 28.12.2026

Use [GitHub Actions runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) for Ubuntu LTS and Windows on x86-64 and macOS on Apple Silicon.
Run Fedora tests in a [container on a Linux runner](https://docs.github.com/en/actions/how-tos/write-workflows/choose-where-workflows-run/run-jobs-in-a-container).
This checks Fedora libraries and tools. The container shares the host kernel, so it cannot confirm native Fedora desktop behavior.

[uv supports the target architectures](https://docs.astral.sh/uv/reference/policies/platforms/).
Keep project settings in `pyproject.toml` and commit the [cross-platform lock file](https://docs.astral.sh/uv/concepts/projects/layout/) `uv.lock`.
Record the selected Python version in `.python-version`. Keep the local virtual environment in `.venv/`.
Use the [MIT-licensed setup-uv action](https://github.com/astral-sh/setup-uv/blob/main/LICENSE) and [uv sync --locked](https://docs.astral.sh/uv/guides/integration/github/) to reproduce the project environment.

Run tests on all four configurations. Check formatting, lint rules, and types on pull requests.
Automate [Python package builds](https://docs.astral.sh/uv/concepts/projects/build/) when the project has a build configuration.
Defer platform installers until the application is stable.

Exact versions and compatibility with the conversion dependencies remain open for [Python and operating system versions](10-versions.md).

## Development tools — 28.12.2026

| Tool | Role and reason | License | Compatibility |
| --- | --- | --- | --- |
| [uv](https://docs.astral.sh/uv/concepts/projects/layout/) | Manage the project environment. Use one `uv.lock` file for all platforms. | [MIT or Apache-2.0](https://pypi.org/project/uv/) | [Native packages for all target platforms](https://pypi.org/project/uv/#files) |
| [argparse](https://docs.python.org/3/library/argparse.html) | Parse the conversion command. Invalid arguments produce a message on `stderr` and exit code `2` by default. | [Python Software Foundation License 2](https://docs.python.org/3/license.html) | Included in the Python standard library |
| [pytest](https://docs.pytest.org/en/stable/how-to/capture-stdout-stderr.html) | Run conversion tests. Check `stdout` and `stderr` separately with `capsys`. | [MIT](https://pypi.org/project/pytest/) | [Platform-independent package](https://pypi.org/project/pytest/#files) |
| [Ruff](https://pypi.org/project/ruff/) | Check and format Python code with one tool. | MIT | [Native packages for all target platforms](https://pypi.org/project/ruff/#files) |
| [mypy](https://pypi.org/project/mypy/) | Check that callers use the types in the [conversion service contract](../../../ARCHITECTURE.md#conversion-service-contract). | MIT | [Platform-independent package available](https://pypi.org/project/mypy/#files) |

[Typer](https://typer.tiangolo.com/) supports groups of commands and has a [platform-independent package under the MIT license](https://pypi.org/project/typer/#files).
For one conversion command, `argparse` meets the [requirements for invalid arguments](../../../REQUIREMENTS.md#command-line-error-reporting) without an additional runtime dependency.

Package availability covers [Ubuntu LTS, Fedora, and Windows on x86-64 and macOS on Apple Silicon](../../../REQUIREMENTS.md#first-version-platforms).
Compatibility with specific Python releases, operating system releases, and dependencies remains open for the [version review](10-versions.md).

## Resolution — 28.12.2026

The developer approved the tools and GitHub Actions plan for initial development.
The shared configuration lets developers and automated checks use the same dependency versions.
Reconsider individual tools or automation steps when project needs change or compatibility problems arise.
The [version review](10-versions.md) remains open.

## Blocked by

- [Runtime and offline operation](02-runtime.md)
- [File handling and errors](03-files.md)
- [Conversion engine selection](06-engine.md)
