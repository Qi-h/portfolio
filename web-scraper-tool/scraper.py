#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Web Scraper Tool / 通用网页爬虫工具
====================================
A professional web scraper that extracts titles, links, images, and text
from web pages using CSS selectors, with rate limiting and JSON/CSV output.

使用 requests + BeautifulSoup4 实现，支持 CSS 选择器、限速防封、JSON/CSV 输出。

Author: Portfolio Project
License: MIT
"""

import argparse
import csv
import json
import logging
import os
import sys
import time
from dataclasses import dataclass, field, asdict
from typing import List, Optional
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

# ---------------------------------------------------------------------------
# Logging configuration
# ---------------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------
@dataclass
class PageData:
    """Structured container for scraped page data."""
    url: str = ""
    title: str = ""
    links: List[str] = field(default_factory=list)
    images: List[str] = field(default_factory=list)
    texts: List[str] = field(default_factory=list)
    custom: List[str] = field(default_factory=list)

# ---------------------------------------------------------------------------
# Core scraper
# ---------------------------------------------------------------------------
class WebScraper:
    """
    General-purpose web scraper with rate limiting and CSS selector support.

    Parameters
    ----------
    delay : float
        Seconds to wait between consecutive requests (default 1.0).
    timeout : float
        Request timeout in seconds (default 15).
    user_agent : str | None
        Custom User-Agent header; a sensible default is provided.
    max_retries : int
        Number of retry attempts on transient failures (default 3).
    """

    DEFAULT_UA = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/125.0.0.0 Safari/537.36"
    )

    def __init__(
        self,
        delay: float = 1.0,
        timeout: float = 15,
        user_agent: Optional[str] = None,
        max_retries: int = 3,
    ):
        self.delay = delay
        self.timeout = timeout
        self.max_retries = max_retries
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": user_agent or self.DEFAULT_UA,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8",
        })
        self._last_request_time: float = 0

    # -- rate limiting ------------------------------------------------------
    def _respect_rate_limit(self) -> None:
        """Sleep if necessary to maintain the configured delay between requests."""
        elapsed = time.time() - self._last_request_time
        if elapsed < self.delay:
            wait = self.delay - elapsed
            logger.debug("Rate-limit: sleeping %.2f s", wait)
            time.sleep(wait)

    # -- HTTP fetch with retry ----------------------------------------------
    def fetch(self, url: str) -> Optional[BeautifulSoup]:
        """
        Download *url* and return a BeautifulSoup parse tree, or None on failure.
        Retries up to *max_retries* times on transient errors.
        """
        for attempt in range(1, self.max_retries + 1):
            self._respect_rate_limit()
            try:
                logger.info("Fetching [%d/%d]: %s", attempt, self.max_retries, url)
                resp = self.session.get(url, timeout=self.timeout)
                self._last_request_time = time.time()
                resp.raise_for_status()
                return BeautifulSoup(resp.text, "html.parser")
            except requests.exceptions.HTTPError as exc:
                status = exc.response.status_code if exc.response is not None else "?"
                logger.warning("HTTP %s for %s", status, url)
                if exc.response is not None and exc.response.status_code < 500:
                    return None  # client errors are not retried
            except requests.exceptions.RequestException as exc:
                logger.warning("Request error (%d/%d): %s", attempt, self.max_retries, exc)
            # backoff before next retry
            if attempt < self.max_retries:
                time.sleep(self.delay * attempt)
        logger.error("All %d attempts failed for %s", self.max_retries, url)
        return None

    # -- extraction helpers -------------------------------------------------
    @staticmethod
    def _abs_url(base: str, href: str) -> str:
        """Resolve *href* against *base*, returning an absolute URL."""
        return urljoin(base, href.strip())

    def extract_title(self, soup: BeautifulSoup) -> str:
        """Return the page <title> text, or empty string."""
        tag = soup.find("title")
        return tag.get_text(strip=True) if tag else ""

    def extract_links(self, soup: BeautifulSoup, base_url: str) -> List[str]:
        """Return deduplicated absolute URLs for all <a href> links."""
        seen: set = set()
        results: List[str] = []
        for a_tag in soup.find_all("a", href=True):
            url = self._abs_url(base_url, a_tag["href"])
            if url not in seen:
                seen.add(url)
                results.append(url)
        return results

    def extract_images(self, soup: BeautifulSoup, base_url: str) -> List[str]:
        """Return deduplicated absolute URLs for all <img src> images."""
        seen: set = set()
        results: List[str] = []
        for img in soup.find_all("img", src=True):
            url = self._abs_url(base_url, img["src"])
            if url not in seen:
                seen.add(url)
                results.append(url)
        return results

    def extract_text(self, soup: BeautifulSoup) -> List[str]:
        """Return non-empty text blocks from the page body."""
        body = soup.find("body")
        if body is None:
            body = soup
        texts: List[str] = []
        for element in body.stripped_strings:
            if element:
                texts.append(element)
        return texts

    def extract_custom(self, soup: BeautifulSoup, selector: str) -> List[str]:
        """Extract text from elements matching a CSS *selector*."""
        results: List[str] = []
        for el in soup.select(selector):
            text = el.get_text(strip=True)
            if text:
                results.append(text)
        return results

    # -- high-level scrape --------------------------------------------------
    def scrape(
        self,
        url: str,
        css_selector: Optional[str] = None,
        extract_all: bool = True,
    ) -> Optional[PageData]:
        """
        Scrape *url* and return a PageData object.

        Parameters
        ----------
        url : str
            Target URL.
        css_selector : str | None
            Optional CSS selector for custom extraction.
        extract_all : bool
            If True (default), extract title + links + images + text.
        """
        soup = self.fetch(url)
        if soup is None:
            return None

        data = PageData(url=url)
        if extract_all:
            data.title = self.extract_title(soup)
            data.links = self.extract_links(soup, url)
            data.images = self.extract_images(soup, url)
            data.texts = self.extract_text(soup)
        if css_selector:
            data.custom = self.extract_custom(soup, css_selector)
        return data

# ---------------------------------------------------------------------------
# Output helpers
# ---------------------------------------------------------------------------
def save_json(data: PageData, filepath: str) -> None:
    """Write *data* to a JSON file."""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(asdict(data), f, ensure_ascii=False, indent=2)
    logger.info("Saved JSON → %s", filepath)


def save_csv(data: PageData, filepath: str) -> None:
    """
    Write *data* to a CSV file.
    Each section (links, images, texts, custom) is written as a column block.
    """
    max_len = max(
        len(data.links), len(data.images),
        len(data.texts), len(data.custom), 1,
    )
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["url", "title"])
        writer.writerow([data.url, data.title])
        writer.writerow([])
        writer.writerow(["links", "images", "texts", "custom"])
        for i in range(max_len):
            writer.writerow([
                data.links[i] if i < len(data.links) else "",
                data.images[i] if i < len(data.images) else "",
                data.texts[i] if i < len(data.texts) else "",
                data.custom[i] if i < len(data.custom) else "",
            ])
    logger.info("Saved CSV  → %s", filepath)

# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    """Build and return the argument parser."""
    parser = argparse.ArgumentParser(
        prog="scraper",
        description="通用网页爬虫工具 / General-purpose Web Scraper Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples / 使用示例:
  python scraper.py https://example.com
  python scraper.py https://example.com -o result.json
  python scraper.py https://example.com -s "div.article p" -o out.csv
  python scraper.py https://example.com --delay 2 --retries 5
        """,
    )
    parser.add_argument("url", help="Target URL to scrape / 目标网址")
    parser.add_argument(
        "-s", "--selector",
        help="CSS selector for custom extraction / CSS 选择器",
    )
    parser.add_argument(
        "-o", "--output",
        help="Output file path (.json or .csv) / 输出文件路径",
    )
    parser.add_argument(
        "-f", "--format", choices=["json", "csv"], default="json",
        help="Output format (default: json) / 输出格式",
    )
    parser.add_argument(
        "--delay", type=float, default=1.0,
        help="Delay between requests in seconds (default: 1.0) / 请求间隔秒数",
    )
    parser.add_argument(
        "--timeout", type=float, default=15,
        help="Request timeout in seconds (default: 15) / 超时秒数",
    )
    parser.add_argument(
        "--retries", type=int, default=3,
        help="Max retry attempts (default: 3) / 最大重试次数",
    )
    parser.add_argument(
        "--user-agent",
        help="Custom User-Agent string / 自定义 UA",
    )
    parser.add_argument(
        "-q", "--quiet", action="store_true",
        help="Suppress log output / 静默模式",
    )
    return parser


def main() -> None:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args()

    if args.quiet:
        logging.getLogger().setLevel(logging.WARNING)

    # Determine output format
    fmt = args.format
    if args.output:
        ext = os.path.splitext(args.output)[1].lower()
        if ext == ".csv":
            fmt = "csv"
        elif ext == ".json":
            fmt = "json"

    # Scrape
    scraper = WebScraper(
        delay=args.delay,
        timeout=args.timeout,
        user_agent=args.user_agent,
        max_retries=args.retries,
    )
    data = scraper.scrape(args.url, css_selector=args.selector)

    if data is None:
        logger.error("Failed to scrape %s", args.url)
        sys.exit(1)

    # Summary to stdout
    print(f"\n{'='*60}")
    print(f"  URL:    {data.url}")
    print(f"  Title:  {data.title}")
    print(f"  Links:  {len(data.links)}")
    print(f"  Images: {len(data.images)}")
    print(f"  Texts:  {len(data.texts)}")
    if data.custom:
        print(f"  Custom: {len(data.custom)}")
    print(f"{'='*60}\n")

    # Save or print
    if args.output:
        if fmt == "csv":
            save_csv(data, args.output)
        else:
            save_json(data, args.output)
    else:
        # Default: print JSON to stdout
        print(json.dumps(asdict(data), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
