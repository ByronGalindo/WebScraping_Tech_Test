from __future__ import annotations

import asyncio
import logging
from pathlib import Path
from typing import Any

import httpx
from playwright.async_api import async_playwright
from tenacity import AsyncRetrying, retry_if_exception_type, stop_after_attempt, wait_fixed

from unum_cambodia_trademark_scraper.config import Settings
from unum_cambodia_trademark_scraper.filenames import build_output_paths
from unum_cambodia_trademark_scraper.models import FilingTarget, TrademarkSearchResult

logger = logging.getLogger(__name__)


class ScraperError(Exception):
    """Base exception for scraper-specific failures."""


class NotFoundError(ScraperError):
    """Raised when a filing number cannot be resolved."""


class InvalidResponseError(ScraperError):
    """Raised when the site returns an unexpected payload."""


class CambodiaTrademarkScraper:
    """Async scraper for the Cambodia IP trademark portal.

    The implementation uses direct HTTP requests for the heavy work because the
    target site exposes the search endpoint and SSR detail page over normal
    requests. Playwright is kept as a fallback to bootstrap browser cookies only
    if an asset download starts requiring browser state.
    """

    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    async def run(self, filing_numbers: list[str]) -> None:
        self._settings.output_dir.mkdir(parents=True, exist_ok=True)
        semaphore = asyncio.Semaphore(self._settings.max_concurrent_tasks)

        async with httpx.AsyncClient(
            timeout=self._settings.request_timeout_seconds,
            follow_redirects=True,
            headers={
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/145.0.0.0 Safari/537.36"
                )
            },
        ) as client:
            tasks = [
                self._process_filing_number(client, semaphore, filing_number)
                for filing_number in filing_numbers
            ]
            await asyncio.gather(*tasks)

    async def _process_filing_number(
        self,
        client: httpx.AsyncClient,
        semaphore: asyncio.Semaphore,
        filing_number: str,
    ) -> None:
        async with semaphore:
            target = FilingTarget(filing_number=filing_number)
            output_paths = build_output_paths(self._settings.output_dir, target)

            logger.info("Processing filing number %s", filing_number)

            try:
                search_result = await self._search_by_filing_number(client, filing_number)
                await self._download_detail_html(
                    client=client,
                    search_result=search_result,
                    destination=output_paths.detail_html,
                )

                if not search_result.has_logo:
                    logger.warning(
                        "No trademark image available for filing number %s",
                        filing_number,
                    )
                    return

                await self._download_detail_image(
                    client=client,
                    search_result=search_result,
                    destination=output_paths.image_jpg,
                )
            except NotFoundError:
                logger.error("No result found for filing number %s", filing_number)
            except ScraperError as exc:
                logger.error(
                    "Scraper error while processing %s: %s",
                    filing_number,
                    exc,
                )
            except httpx.HTTPError as exc:
                logger.error("HTTP error while processing %s: %s", filing_number, exc)

    async def _search_by_filing_number(
        self,
        client: httpx.AsyncClient,
        filing_number: str,
    ) -> TrademarkSearchResult:
        payload = self._build_search_payload(filing_number)
        response_json = await self._request_json(
            client=client,
            method="POST",
            url=self._settings.search_api_url,
            json_body=payload,
        )

        rows = response_json.get("data", {}).get("data", [])
        if not rows:
            raise NotFoundError(filing_number)

        for row in rows:
            number = row.get("number", "")
            normalized_number = number.split(" ")[0]
            if normalized_number == filing_number:
                return self._build_search_result(row, filing_number)

        raise NotFoundError(filing_number)

    async def _download_detail_html(
        self,
        client: httpx.AsyncClient,
        search_result: TrademarkSearchResult,
        destination: Path,
    ) -> None:
        response_text = await self._request_text(
            client=client,
            method="GET",
            url=search_result.detail_url,
        )
        if "__NUXT__" not in response_text:
            raise InvalidResponseError(
                f"Detail page for {search_result.filing_number} did not contain Nuxt data."
            )
        destination.write_text(response_text, encoding="utf-8")
        logger.info("Saved detail HTML for %s to %s", search_result.filing_number, destination)

    async def _download_detail_image(
        self,
        client: httpx.AsyncClient,
        search_result: TrademarkSearchResult,
        destination: Path,
    ) -> None:
        try:
            image_bytes = await self._request_bytes(
                client=client,
                method="GET",
                url=search_result.detail_image_url,
            )
        except httpx.HTTPStatusError as exc:
            logger.warning(
                "Direct image download failed for %s with %s. Trying browser session fallback.",
                search_result.filing_number,
                exc.response.status_code,
            )
            image_bytes = await self._download_image_with_browser_fallback(search_result)

        if not image_bytes.startswith(b"\xff\xd8\xff"):
            raise InvalidResponseError(
                f"Image payload for {search_result.filing_number} is not a JPEG file."
            )

        destination.write_bytes(image_bytes)
        logger.info("Saved image for %s to %s", search_result.filing_number, destination)

    async def _download_image_with_browser_fallback(
        self,
        search_result: TrademarkSearchResult,
    ) -> bytes:
        async with async_playwright() as playwright:
            browser = await playwright.chromium.launch(headless=True)
            context = await browser.new_context()
            page = await context.new_page()
            await page.goto(search_result.detail_url, wait_until="networkidle")

            cookies = await context.cookies()
            cookie_header = "; ".join(f"{cookie['name']}={cookie['value']}" for cookie in cookies)
            await browser.close()

        async with httpx.AsyncClient(
            timeout=self._settings.request_timeout_seconds,
            follow_redirects=True,
            headers={"Cookie": cookie_header},
        ) as fallback_client:
            return await self._request_bytes(
                client=fallback_client,
                method="GET",
                url=search_result.detail_image_url,
            )

    async def _request_json(
        self,
        client: httpx.AsyncClient,
        method: str,
        url: str,
        json_body: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        async for attempt in self._retry_policy():
            with attempt:
                response = await client.request(method=method, url=url, json=json_body)
                response.raise_for_status()
                return response.json()

        raise RuntimeError("Retry policy exhausted unexpectedly")

    async def _request_text(
        self,
        client: httpx.AsyncClient,
        method: str,
        url: str,
    ) -> str:
        async for attempt in self._retry_policy():
            with attempt:
                response = await client.request(method=method, url=url)
                response.raise_for_status()
                content_type = response.headers.get("content-type", "")
                if "text/html" not in content_type:
                    raise InvalidResponseError(
                        f"Expected HTML response from {url}, got {content_type!r}."
                    )
                return response.text

        raise RuntimeError("Retry policy exhausted unexpectedly")

    async def _request_bytes(
        self,
        client: httpx.AsyncClient,
        method: str,
        url: str,
    ) -> bytes:
        async for attempt in self._retry_policy():
            with attempt:
                response = await client.request(method=method, url=url)
                response.raise_for_status()
                content_type = response.headers.get("content-type", "")
                if not content_type.startswith("image/"):
                    raise InvalidResponseError(
                        f"Expected image response from {url}, got {content_type!r}."
                    )
                return response.content

        raise RuntimeError("Retry policy exhausted unexpectedly")

    def _retry_policy(self) -> AsyncRetrying:
        return AsyncRetrying(
            stop=stop_after_attempt(self._settings.max_retries),
            wait=wait_fixed(2),
            retry=retry_if_exception_type((httpx.HTTPError,)),
            reraise=True,
        )

    def _build_search_payload(self, filing_number: str) -> dict[str, Any]:
        return {
            "data": {
                "page": 1,
                "perPage": 20,
                "search": {
                    "key": "filing_number",
                    "value": filing_number,
                },
                "filter": {
                    "province": [],
                    "country": [],
                    "status": [],
                    "applicationType": [],
                    "markFeature": [],
                    "classification": [],
                    "date": [],
                    "fillDate": [],
                    "regisDate": [],
                    "receptionDate": [],
                },
                "advanceSearch": [
                    {
                        "type": "all",
                        "strategy": "contains_word",
                        "selectedValues": [],
                        "inputValue": "",
                        "connectingOperator": "OR",
                    }
                ],
                "isAdvanceSearch": False,
                "dateOption": "",
            }
        }

    def _build_search_result(
        self,
        row: dict[str, Any],
        filing_number: str,
    ) -> TrademarkSearchResult:
        application_number = row.get("application_number")
        if not application_number:
            raise InvalidResponseError(
                f"Search result for {filing_number} did not include an application number."
            )

        return TrademarkSearchResult(
            filing_number=filing_number,
            application_number=application_number,
            file_type=row.get("file_type", "biblio"),
            title=row.get("title", ""),
            owner=row.get("owner", ""),
            has_logo=bool(row.get("logo")),
        )

