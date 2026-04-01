from __future__ import annotations

from pathlib import Path

from unum_cambodia_trademark_scraper.models import FilingTarget, OutputPaths


def build_output_paths(output_dir: Path, target: FilingTarget) -> OutputPaths:
    """Build the required output filenames for a filing number."""

    stem = target.normalized_name
    return OutputPaths(
        detail_html=output_dir / f"{stem}_1.html",
        image_jpg=output_dir / f"{stem}_2.jpg",
    )

