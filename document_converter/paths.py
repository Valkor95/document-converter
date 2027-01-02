from pathlib import Path


def get_output_path(source_path: Path, output_directory: Path | None = None) -> Path:
    markdown_path = source_path.with_suffix(".md")
    if output_directory is not None:
        return output_directory / markdown_path.name
    return markdown_path
