#!/usr/bin/env python3
"""knowledge_updater.py — Cross-border E-commerce Tax & Compliance (idea 209).

Crawls authoritative indirect-tax / customs sources and appends dated, deduplicated
entries to SECOND-KNOWLEDGE-BRAIN.md so the skill stays current with rate/threshold
changes (EU OSS/IOSS, US Wayfair nexus, WCO HS, national GST/VAT).

Production features:
  * Primary crawler: crawl4ai (AsyncWebCrawler)
  * Fallback crawler: requests + BeautifulSoup
  * Offline mode: built-in seed entries for installs without network/crawl4ai
  * Deduplication: SHA-256 URL hash stored in HTML comment
  * CLI: --offline, --dry-run, --max-entries, --verbose
"""
from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import logging
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

from datetime import date
from pathlib import Path
from typing import Any, Iterable, Optional

try:
    from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, CacheMode

    CRAWL4AI_AVAILABLE = True
except Exception:
    AsyncWebCrawler = BrowserConfig = CrawlerRunConfig = CacheMode = None  # type: ignore
    CRAWL4AI_AVAILABLE = False

try:
    import requests
    from bs4 import BeautifulSoup

    BS4_AVAILABLE = True
except Exception:
    requests = None  # type: ignore
    BeautifulSoup = None  # type: ignore
    BS4_AVAILABLE = False

BRAIN = Path(__file__).resolve().parent.parent / "SECOND-KNOWLEDGE-BRAIN.md"

SOURCES = {
    "oecd_tax": "https://www.oecd.org/tax/consumption/",
    "eu_taxud": "https://taxation-customs.ec.europa.eu/taxation/vat/vat-e-commerce_en",
    "wco_hs": "https://www.wcoomd.org/en/topics/nomenclature/instrument-and-tools.aspx",
    "hmrc_vat": "https://www.gov.uk/topic/business-tax/vat",
    "ato_gst": "https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes",
    "cra_gst": "https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses.html",
    "ssrn_tax": "https://www.ssrn.com/index.cfm/en/jpt/",
}

KEYWORDS = [
    "vat", "gst", "sales tax", "nexus", "oss", "ioss", "de minimis",
    "customs", "duty", "harmonized system", "marketplace facilitator", "threshold",
    "registration", "filing", "taxable turnover",
]

JURISDICTION_HINTS = {
    "oecd_tax": "OECD",
    "eu_taxud": "EU",
    "wco_hs": "WCO",
    "hmrc_vat": "UK",
    "ato_gst": "AU",
    "cra_gst": "CA",
    "ssrn_tax": "SSRN",
}


def setup_logging(verbose: bool) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def url_hash(url: str) -> str:
    return hashlib.sha256(url.encode("utf-8")).hexdigest()[:12]


def hashes_in_brain(text: str) -> set[str]:
    return set(re.findall(r"<!--h:([0-9a-f]{12})-->", text))


def score(entry: dict[str, Any]) -> float:
    text = (entry.get("title", "") + " " + entry.get("summary", "")).lower()
    relevance = sum(1 for k in KEYWORDS if k in text)
    recency = 1.0 if entry.get("year", 0) >= date.today().year - 1 else 0.4
    return float(relevance) * recency


def extract_date(text: str) -> Optional[str]:
    """Heuristically extract an effective date from a sentence."""
    iso_match = re.search(r"\b(20\d{2})-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])\b", text)
    if iso_match:
        return iso_match.group(0)
    month_match = re.search(
        r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\s+(20\d{2})\b",
        text,
        re.IGNORECASE,
    )
    if month_match:
        return f"{month_match.group(1)} {month_match.group(2)}"
    year_match = re.search(r"\b(20\d{2})\b", text)
    if year_match:
        return year_match.group(1)
    return None


def build_seed_entries() -> list[dict[str, Any]]:
    """Authoritative seed entries used in --offline mode or when crawlers fail."""
    return [
        {
            "title": "EU VAT e-commerce package — OSS/IOSS thresholds",
            "jurisdiction": "EU",
            "rate_or_threshold": "OSS €10,000 EU-wide B2C distance sales; IOSS imports ≤€150; duty de minimis €150",
            "effective_date": "2021-07-01",
            "url": "https://taxation-customs.ec.europa.eu/taxation/vat/vat-e-commerce_en",
            "year": 2021,
            "summary": "EU-wide distance sales threshold and import one-stop shop rules.",
        },
        {
            "title": "UK VAT registration threshold and standard rate",
            "jurisdiction": "UK",
            "rate_or_threshold": "registration £85,000; standard rate 20%; reduced 5%",
            "effective_date": "2024-04-01",
            "url": "https://www.gov.uk/topic/business-tax/vat",
            "year": 2024,
            "summary": "UK VAT registration threshold and standard rate.",
        },
        {
            "title": "California economic nexus for remote sellers",
            "jurisdiction": "US-CA",
            "rate_or_threshold": "$100,000 sales OR 200 transactions",
            "effective_date": "2019-04-01",
            "url": "https://www.cdtfa.ca.gov/",
            "year": 2019,
            "summary": "California remote seller economic nexus threshold post-Wayfair.",
        },
        {
            "title": "New York economic nexus for remote sellers",
            "jurisdiction": "US-NY",
            "rate_or_threshold": "$500,000 sales AND 100 transactions",
            "effective_date": "2018-06-21",
            "url": "https://www.tax.ny.gov/",
            "year": 2018,
            "summary": "New York remote seller economic nexus threshold.",
        },
        {
            "title": "Australia GST registration threshold",
            "jurisdiction": "AU",
            "rate_or_threshold": "A$75,000 turnover; standard rate 10%",
            "effective_date": "ongoing",
            "url": "https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes",
            "year": date.today().year,
            "summary": "Australian GST registration threshold and vendor collection model.",
        },
        {
            "title": "New Zealand GST registration threshold",
            "jurisdiction": "NZ",
            "rate_or_threshold": "NZ$60,000 turnover; standard rate 15%",
            "effective_date": "ongoing",
            "url": "https://www.ird.govt.nz/gst",
            "year": date.today().year,
            "summary": "New Zealand GST registration threshold for overseas suppliers.",
        },
        {
            "title": "Canada GST/HST registration threshold",
            "jurisdiction": "CA",
            "rate_or_threshold": "C$30,000 in any 4-quarter period; GST 5% + HST/PST",
            "effective_date": "ongoing",
            "url": "https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses.html",
            "year": date.today().year,
            "summary": "Canada GST/HST small supplier threshold.",
        },
        {
            "title": "US CBP Section 321 de minimis",
            "jurisdiction": "US",
            "rate_or_threshold": "$800 CIF per day per shipper",
            "effective_date": "ongoing",
            "url": "https://www.cbp.gov/trade/programs-administration/entry-summary/321",
            "year": date.today().year,
            "summary": "US customs de minimis threshold for duty/VAT-free importation.",
        },
    ]


async def crawl_with_crawl4ai(url: str) -> str:
    if not CRAWL4AI_AVAILABLE:
        return ""
    browser_cfg = BrowserConfig(headless=True, java_script_enabled=True)
    run_cfg = CrawlerRunConfig(cache_mode=CacheMode.BYPASS)
    async with AsyncWebCrawler(config=browser_cfg) as crawler:
        result = await crawler.arun(url=url, config=run_cfg)
        return getattr(result, "markdown", "") or getattr(result, "html", "") or ""


def fetch_with_requests(url: str, timeout: int = 25) -> str:
    if not BS4_AVAILABLE:
        return ""
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; idea209-tax-knowledge/1.0; +https://github.com)",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    }
    response = requests.get(url, headers=headers, timeout=timeout)
    response.raise_for_status()
    return response.text


def parse_html(url: str, html: str, source_name: str) -> list[dict[str, Any]]:
    """Extract candidate knowledge entries from raw HTML."""
    if not BS4_AVAILABLE:
        return []
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()
    text = soup.get_text(separator=" ", strip=True)
    sentences = re.split(r"(?<=[.!?])\s+", text)
    entries: list[dict[str, Any]] = []
    jurisdiction = JURISDICTION_HINTS.get(source_name, source_name.upper())
    for sentence in sentences:
        if len(sentence) < 20 or len(sentence) > 400:
            continue
        s_lower = sentence.lower()
        if not any(k in s_lower for k in KEYWORDS):
            continue
        title = sentence.strip().split(".")[0][:120]
        effective = extract_date(sentence)
        year = date.today().year
        year_match = re.search(r"20\d{2}", effective or "")
        if year_match:
            year = int(year_match.group(0))
        entries.append({
            "title": title,
            "jurisdiction": jurisdiction,
            "rate_or_threshold": "",
            "effective_date": effective or "ongoing",
            "url": url,
            "year": year,
            "summary": sentence.strip()[:240],
        })
    return entries[:15]


async def crawl_source(name: str, url: str) -> list[dict[str, Any]]:
    raw = ""
    if CRAWL4AI_AVAILABLE:
        try:
            raw = await crawl_with_crawl4ai(url)
            logging.debug("crawl4ai fetched %s (%d chars)", url, len(raw))
        except Exception as exc:
            logging.warning("crawl4ai failed for %s: %s", url, exc)
    if not raw and BS4_AVAILABLE:
        try:
            raw = fetch_with_requests(url)
            logging.debug("requests fetched %s (%d chars)", url, len(raw))
        except Exception as exc:
            logging.warning("requests failed for %s: %s", url, exc)
    if not raw:
        logging.warning("no raw content for %s", url)
        return []
    return parse_html(url, raw, name)


async def run_all_crawls() -> list[dict[str, Any]]:
    tasks = [crawl_source(name, url) for name, url in SOURCES.items()]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    entries: list[dict[str, Any]] = []
    for result in results:
        if isinstance(result, list):
            entries.extend(result)
        else:
            logging.error("crawl error: %s", result)
    return entries


def append_entries(entries: Iterable[dict[str, Any]]) -> int:
    if not BRAIN.exists():
        logging.error("%s not found; cannot append", BRAIN)
        return 0
    text = BRAIN.read_text(encoding="utf-8")
    seen = hashes_in_brain(text)
    new_lines: list[str] = []
    added = 0
    for e in sorted(entries, key=score, reverse=True):
        h = url_hash(e.get("url", ""))
        if not e.get("url") or h in seen:
            continue
        line = (
            f"- {date.today().isoformat()} — [{e.get('jurisdiction','?')}] {e.get('title','(untitled)')} — "
            f"{e.get('rate_or_threshold','')} (eff. {e.get('effective_date','?')}) {e.get('url')} <!--h:{h}-->"
        )
        new_lines.append(line)
        seen.add(h)
        added += 1
    if added:
        BRAIN.write_text(text.rstrip() + "\n" + "\n".join(new_lines) + "\n", encoding="utf-8")
    return added


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="knowledge_updater.py",
        description="Crawl authoritative tax sources and append dated entries to SECOND-KNOWLEDGE-BRAIN.md.",
    )
    parser.add_argument("--offline", action="store_true", help="Use built-in seed entries; do not crawl.")
    parser.add_argument("--dry-run", action="store_true", help="Print entries that would be appended without writing.")
    parser.add_argument("--max-entries", type=int, default=100, help="Maximum entries to append.")
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose logging.")
    args = parser.parse_args(argv)

    setup_logging(args.verbose)

    if args.offline:
        entries = build_seed_entries()
        logging.info("offline mode: loaded %d seed entries", len(entries))
    else:
        if not CRAWL4AI_AVAILABLE and not BS4_AVAILABLE:
            logging.error(
                "No crawler available. Install crawl4ai or requests+beautifulsoup4, or use --offline."
            )
            return 1
        entries = asyncio.run(run_all_crawls())
        if not entries:
            logging.warning("crawl produced no entries; falling back to seed entries")
            entries = build_seed_entries()

    entries = sorted(entries, key=score, reverse=True)[: args.max_entries]

    if args.dry_run:
        print(json.dumps(entries, indent=2, ensure_ascii=False))
        return 0

    n = append_entries(entries)
    print(f"[209] appended {n} new tax/compliance entries to {BRAIN.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
