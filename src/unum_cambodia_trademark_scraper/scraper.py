from __future__ import annotations

import logging

from unum_cambodia_trademark_scraper.config import Settings
from unum_cambodia_trademark_scraper.filenames import build_output_paths
from unum_cambodia_trademark_scraper.models import FilingTarget

logger = logging.getLogger(__name__)


class CambodiaTrademarkScraper:
    """Bootstrap scraper service.

    The actual site integration will be implemented incrementally after the
    network investigation phase. For now, this class validates the requested
    filing numbers and prepares the output targets that the final scraper must
    produce.
    """

    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    async def run(self, filing_numbers: list[str]) -> None:
        self._settings.output_dir.mkdir(parents=True, exist_ok=True)

        for filing_number in filing_numbers:
            target = FilingTarget(filing_number=filing_number)
            output_paths = build_output_paths(self._settings.output_dir, target)
            logger.info(
                "Prepared output targets for %s -> html=%s image=%s",
                filing_number,
                output_paths.detail_html,
                output_paths.image_jpg,
            )

