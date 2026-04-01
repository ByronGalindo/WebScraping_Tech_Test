from __future__ import annotations

import json
import re

import httpx
from playwright.sync_api import sync_playwright


TARGET_URL = "https://digitalip.cambodiaip.gov.kh/en/trademark-search"
SEARCH_API_URL = "https://digitalip.cambodiaip.gov.kh/api/v1/web/trademark-search"
SAMPLE_FILING_NUMBER = "KH/49633/12"
SAMPLE_APPLICATION_NUMBER = "KHT201249633"
DETAIL_URL = (
    "https://digitalip.cambodiaip.gov.kh/en/trademark-search/"
    "trademark-detail?afnb=KHT201249633&mdftyp=biblio"
)


def print_script_sources() -> None:
    response = httpx.get(TARGET_URL, timeout=30.0, follow_redirects=True)
    response.raise_for_status()

    print("=== SCRIPT SOURCES ===")
    for match in re.findall(r"""<script[^>]+src=['"]([^'"]+)['"]""", response.text):
        print(match)


def capture_initial_requests() -> None:
    print("=== INITIAL PLAYWRIGHT REQUESTS ===")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page()
        requests: list[tuple[str, str, str | None]] = []

        def on_request(request) -> None:
            url = request.url
            if any(token in url.lower() for token in ("api", "search", "trademark")):
                requests.append((request.method, url, request.post_data))

        page.on("request", on_request)
        page.goto(TARGET_URL, wait_until="networkidle", timeout=60_000)

        print(f"Title: {page.title()}")
        for method, url, post_data in requests[:100]:
            print(f"REQ {method} {url}")
            if post_data:
                print(post_data[:1000])

        browser.close()


def query_search_api(filing_number: str) -> None:
    payload = {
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

    response = httpx.post(SEARCH_API_URL, json=payload, timeout=30.0)
    response.raise_for_status()

    print("=== SEARCH API RESULT ===")
    print(json.dumps(response.json(), indent=2)[:12000])


def inspect_search_ui(filing_number: str) -> None:
    print("=== SEARCH UI INSPECTION ===")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page()
        requests: list[tuple[str, str, str | None]] = []
        responses: list[tuple[int, str, str]] = []

        def on_request(request) -> None:
            url = request.url
            if any(token in url.lower() for token in ("api", "search", "trademark")):
                requests.append((request.method, url, request.post_data))

        def on_response(response) -> None:
            url = response.url
            if any(token in url.lower() for token in ("api", "search", "trademark")):
                responses.append((response.status, response.request.method, url))

        page.on("request", on_request)
        page.on("response", on_response)
        page.goto(TARGET_URL, wait_until="networkidle", timeout=60_000)

        page.locator("input").nth(0).fill(filing_number)
        page.keyboard.press("Enter")
        page.wait_for_timeout(5_000)

        print(f"Final URL: {page.url}")
        print("Visible text snippet:")
        print(page.locator("body").inner_text()[:3000])

        print("Captured requests:")
        for method, url, post_data in requests[:100]:
            print(f"REQ {method} {url}")
            if post_data:
                print(post_data[:1000])

        print("Captured responses:")
        for status, method, url in responses[:100]:
            print(f"RES {status} {method} {url}")

        browser.close()


def inspect_result_navigation(filing_number: str) -> None:
    print("=== RESULT NAVIGATION INSPECTION ===")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page()
        requests: list[tuple[str, str, str | None]] = []
        responses: list[tuple[int, str, str]] = []

        def on_request(request) -> None:
            url = request.url
            if any(token in url.lower() for token in ("api", "search", "trademark", "detail", "logo")):
                requests.append((request.method, url, request.post_data))

        def on_response(response) -> None:
            url = response.url
            if any(token in url.lower() for token in ("api", "search", "trademark", "detail", "logo")):
                responses.append((response.status, response.request.method, url))

        page.on("request", on_request)
        page.on("response", on_response)
        page.goto(TARGET_URL, wait_until="networkidle", timeout=60_000)

        page.evaluate(
            """async ({ filingNumber }) => {
                const payload = {
                    data: {
                        page: 1,
                        perPage: 20,
                        search: { key: "filing_number", value: filingNumber },
                        filter: {
                            province: [],
                            country: [],
                            status: [],
                            applicationType: [],
                            markFeature: [],
                            classification: [],
                            date: [],
                            fillDate: [],
                            regisDate: [],
                            receptionDate: [],
                        },
                        advanceSearch: [
                            {
                                type: "all",
                                strategy: "contains_word",
                                selectedValues: [],
                                inputValue: "",
                                connectingOperator: "OR",
                            },
                        ],
                        isAdvanceSearch: false,
                        dateOption: "",
                    },
                };

                const response = await fetch("/api/v1/web/trademark-search", {
                    method: "POST",
                    credentials: "include",
                    headers: { "content-type": "application/json" },
                    body: JSON.stringify(payload),
                });

                window.__SEARCH_RESULT__ = await response.json();
            }""",
            {"filingNumber": filing_number},
        )

        search_result = page.evaluate("window.__SEARCH_RESULT__")
        print(json.dumps(search_result, indent=2)[:4000])

        links = page.locator("a")
        print(f"Anchor count: {links.count()}")
        for index in range(min(30, links.count())):
            href = links.nth(index).get_attribute("href")
            text = links.nth(index).inner_text().strip()
            if href or text:
                print(f"LINK {index} href={href!r} text={text!r}")

        print("Captured requests:")
        for method, url, post_data in requests[:100]:
            print(f"REQ {method} {url}")
            if post_data:
                print(post_data[:1000])

        print("Captured responses:")
        for status, method, url in responses[:100]:
            print(f"RES {status} {method} {url}")

        browser.close()


def inspect_detail_page_assets() -> None:
    print("=== DETAIL PAGE ASSET INSPECTION ===")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page()
        requests: list[tuple[str, str, str | None]] = []

        def on_request(request) -> None:
            url = request.url
            if any(token in url.lower() for token in ("logo", "image", "trademark", "detail", "api")):
                requests.append((request.method, url, request.post_data))

        page.on("request", on_request)
        page.goto(DETAIL_URL, wait_until="networkidle", timeout=60_000)

        print(f"Final URL: {page.url}")

        image_elements = page.locator("img")
        print(f"Image count: {image_elements.count()}")
        for index in range(min(20, image_elements.count())):
            src = image_elements.nth(index).get_attribute("src")
            alt = image_elements.nth(index).get_attribute("alt")
            print(f"IMG {index} src={src!r} alt={alt!r}")

        print("Captured requests:")
        for method, url, post_data in requests[:100]:
            print(f"REQ {method} {url}")
            if post_data:
                print(post_data[:1000])

        browser.close()


if __name__ == "__main__":
    print_script_sources()
    capture_initial_requests()
    query_search_api(SAMPLE_FILING_NUMBER)
    inspect_search_ui(SAMPLE_FILING_NUMBER)
    try:
        inspect_result_navigation(SAMPLE_FILING_NUMBER)
    except UnicodeEncodeError:
        print("Skipped part of anchor inspection due to console encoding limits.")
    inspect_detail_page_assets()
