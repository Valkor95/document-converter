# Local Document Converter

## Project work

- Read [Progress](PROGRESS.md) first. During planning, open the [Wayfinder map](docs/wayfinder/MAP.md).
- Use [Project terminology](GLOSSARY.md). Read only the documents necessary for the current task.
- Keep changes within the requested scope. Ask when missing information affects a decision.
- During planning, change only planning documents and project instructions. Wait for explicit approval before implementation.
- Do not install dependencies or download models during planning.
- Get explicit approval before creating branches, committing, pushing, or publishing issues.
- Run tests, builds, linters, formatters, type checks, and Git history or change inspections only on request.
- Use Simplified Technical English for project documents. Preserve identifiers and paths.

## Git workflow

Keep `main` unchanged as the initial project template. Use `develop` as the default branch on GitHub.

1. Create a branch from `develop` with the format `<type>/CV<four digits>/<short-hyphenated-description>`.
2. Use the same type and identifier in the commit message, for example `feat: [CV0001] create UI core for desktop presentation`.
3. Push the branch and open a pull request against `develop`. Leave the merge to the reviewer.

## Documentation

Use `DD.MM.YYYY` for dates in progress entries, decision records, headings, and dated filenames.

Keep [Requirements](REQUIREMENTS.md), [Architecture](ARCHITECTURE.md), and the [Roadmap](ROADMAP.md) separate.
Link to each decision from related documents. Keep its rationale in one place.
Use `docs/adr/` for significant architectural decisions that have no existing decision record.
Update [Progress](PROGRESS.md) at handoff. Keep the current task details in the session.
