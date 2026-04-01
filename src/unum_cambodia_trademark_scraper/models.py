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


@dataclass(frozen=True, slots=True)
class TrademarkSearchResult:
    """Normalized search data needed for downstream downloads."""

    filing_number: str
    application_number: str
    file_type: str
    title: str
    owner: str
    has_logo: bool

    @property
    def detail_url(self) -> str:
        return (
            "https://digitalip.cambodiaip.gov.kh/en/trademark-search/"
            f"trademark-detail?afnb={self.application_number}&mdftyp={self.file_type}"
        )

    @property
    def detail_image_url(self) -> str:
        return (
            "https://digitalip.cambodiaip.gov.kh/trademark-detail-logo/"
            f"{self.application_number}?type=ts_logo_detail_screen"
        )

