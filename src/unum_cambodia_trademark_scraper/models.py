from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class FilingTarget:
    """A filing number requested by the technical test."""

    filing_number: str

    @property
    def normalized_name(self) -> str:
        return self.filing_number.replace("/", "")


@dataclass(frozen=True, slots=True)
class OutputPaths:
    """Destination files for one filing number."""

    detail_html: Path
    image_jpg: Path

