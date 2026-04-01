from __future__ import annotations

import argparse
import asyncio

from unum_cambodia_trademark_scraper.config import DEFAULT_FILING_NUMBERS, Settings
from unum_cambodia_trademark_scraper.logging_utils import configure_logging
from unum_cambodia_trademark_scraper.scraper import CambodiaTrademarkScraper


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI parser used for local execution."""

    parser = argparse.ArgumentParser(
        description="Async scraper bootstrap for the Cambodia IP trademark portal."
    )
    parser.add_argument(
        "--filing-number",
        dest="filing_numbers",
        action="append",
        help="Filing number to process. Can be provided multiple times.",
    )
    return parser


async def async_main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    filing_numbers = args.filing_numbers or list(DEFAULT_FILING_NUMBERS)

    configure_logging()
    scraper = CambodiaTrademarkScraper(Settings())
    await scraper.run(filing_numbers)


def main() -> None:
    asyncio.run(async_main())


if __name__ == "__main__":
    main()

