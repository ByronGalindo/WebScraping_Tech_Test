from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


DEFAULT_FILING_NUMBERS = (
    "KH/49633/12",
    "KH/59286/14",
    "KH/83498/19",
)


@dataclass(frozen=True, slots=True)
class Settings:
    """Runtime settings for the scraper."""

    base_url: str = "https://digitalip.cambodiaip.gov.kh/en/trademark-search"
    search_api_url: str = "https://digitalip.cambodiaip.gov.kh/api/v1/web/trademark-search"
    output_dir: Path = Path("output")
    request_timeout_seconds: float = 30.0
    browser_timeout_ms: int = 30_000
    max_retries: int = 3
    max_concurrent_tasks: int = 3

