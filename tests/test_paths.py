from pathlib import Path

import pytest

from document_converter.paths import get_output_path

test_cases = [
    ("docs/user.v2.PdF", "docs/user.v2.md", None),
    ("docs/User Guide.pdf", "docs/User Guide.md", None),
    ("docs/report.final.v3.PDF", "docs/report.final.v3.md", None),
    ("manual.pdf", "manual.md", None),
    ("docs/user.v2.PdF", "exports/user.v2.md", "exports"),
    ("docs/User Guide.pdf", "exports/User Guide.md", "exports"),
]


@pytest.mark.parametrize("source, expected, output_directory", test_cases)
def test_get_output_path(
    source: str, expected: str, output_directory: str | None
) -> None:
    source_path = Path(source)
    expected_path = Path(expected)
    output_dir = Path(output_directory) if output_directory is not None else None
    assert get_output_path(source_path, output_dir) == expected_path
