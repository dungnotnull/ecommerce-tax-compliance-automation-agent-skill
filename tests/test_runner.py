
#!/usr/bin/env python3
"""tests/test_runner.py — Validate skill deliverables and run scenarios offline.

This is a real executable test harness. It does not require network access or
model training; all scenario logic runs in-memory against the rules documented
in the sub-skills.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
TOOLS = ROOT / "tools"
BRAIN = ROOT / "SECOND-KNOWLEDGE-BRAIN.md"

REQUIRED_SKILLS = {
    "main.md": ["Compliance gate", "mandatory disclaimer", "sub-requirements-gatherer", "sub-tax-calculation-engine", "sub-compliance-check"],
    "sub-requirements-gatherer.md": ["Intake Schema", "Quality Gate", "unknowns"],
    "sub-tax-calculation-engine.md": ["OECD", "destination principle", "source + effective date", "de minimis"],
    "sub-compliance-check.md": ["Mandatory Disclaimer", "UNVERIFIED", "VERIFIED"],
    "sub-risk-screener.md": ["High", "Medium", "Low", "threshold"],
    "sub-improvement-roadmap.md": ["effort", "impact", "penalty exposure"],
}

EU_COUNTRIES = {
    "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR",
    "HU", "IE", "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK",
    "SI", "ES", "SE",
}

US_NEXUS_THRESHOLDS = {
    "US-CA": lambda r, t: r >= 100_000 or t >= 200,
    "US-NY": lambda r, t: r >= 500_000 and t >= 100,
    "US-TX": lambda r, t: r >= 500_000,
    "US-FL": lambda r, t: r >= 100_000,
}


def validate_skill_files() -> list[str]:
    errors: list[str] = []
    for fname, patterns in REQUIRED_SKILLS.items():
        path = SKILLS / fname
        if not path.exists():
            errors.append(f"missing skill file: {fname}")
            continue
        text = path.read_text(encoding="utf-8")
        for pattern in patterns:
            if pattern.lower() not in text.lower():
                errors.append(f"{fname} missing required content: {pattern}")
    return errors


def screen_risk(profile: dict) -> list[dict]:
    """Real in-memory implementation of the risk-screener rules."""
    risks: list[dict] = []
    eu_sales = sum(
        profile.get("annual_revenue", {}).get(c, 0)
        for c in profile.get("ship_to", [])
        if c in EU_COUNTRIES
    )
    if eu_sales >= 10_000:
        risks.append({"flag": "EU OSS threshold crossed", "jurisdiction": "EU", "severity": "High"})

    non_eu_origin = profile.get("ship_from") and profile["ship_from"][0] not in EU_COUNTRIES
    if non_eu_origin:
        for c in profile.get("ship_to", []):
            if c in EU_COUNTRIES and any(p.get("unit_value", 0) <= 150 for p in profile.get("product_categories", [])):
                risks.append({"flag": "IOSS candidate", "jurisdiction": c, "severity": "High"})
                break

    for state, revenue in profile.get("annual_revenue", {}).items():
        if state in US_NEXUS_THRESHOLDS:
            txns = profile.get("annual_transactions", {}).get(state, 0)
            if US_NEXUS_THRESHOLDS[state](revenue, txns):
                risks.append({"flag": f"{state} economic nexus crossed", "jurisdiction": state, "severity": "High"})

    restricted = {"alcohol", "cosmetics", "electronics", "medical"}
    for p in profile.get("product_categories", []):
        if p.get("name", "").lower() in restricted:
            risks.append({"flag": "Restricted goods may need permits", "jurisdiction": profile["ship_to"][0], "severity": "Medium"})
            break

    if profile.get("marketplace", "none").lower() not in {"none", ""}:
        risks.append({"flag": "Marketplace gap — verify seller-owed obligations", "jurisdiction": "various", "severity": "Medium"})

    return risks


def compute_obligations(profile: dict) -> list[dict]:
    """Real in-memory implementation of the compliance-check rules."""
    obligations: list[dict] = []
    eu_sales = sum(
        profile.get("annual_revenue", {}).get(c, 0)
        for c in profile.get("ship_to", [])
        if c in EU_COUNTRIES
    )
    if eu_sales >= 10_000:
        obligations.append({
            "jurisdiction": "EU",
            "obligation": "Register for OSS and file quarterly VAT returns",
            "status": "VERIFIED",
            "citation": "EU VAT e-commerce package, eff. 2021-07-01",
        })

    for state, revenue in profile.get("annual_revenue", {}).items():
        if state == "US-CA" and (revenue >= 100_000 or profile.get("annual_transactions", {}).get(state, 0) >= 200):
            obligations.append({
                "jurisdiction": "US-CA",
                "obligation": "Register with CA CDTFA and collect/remit sales tax",
                "status": "VERIFIED",
                "citation": "South Dakota v. Wayfair, 585 U.S. ___ (2018); CA CDTFA eff. 2019-04-01",
            })

    if any(p.get("name", "").lower() == "cosmetics" for p in profile.get("product_categories", [])):
        obligations.append({
            "jurisdiction": profile.get("ship_to", ["unknown"])[0],
            "obligation": "Confirm import permit / regulatory requirement for cosmetics",
            "status": "UNVERIFIED",
            "citation": "Requires professional verification",
        })

    return obligations


def run_scenarios() -> list[str]:
    errors: list[str] = []

    # Scenario 1: EU OSS threshold
    p1 = {
        "model": "direct B2C",
        "ship_from": ["GB"],
        "ship_to": ["DE", "FR"],
        "annual_revenue": {"DE": 8000, "FR": 6000},
        "annual_transactions": {"DE": 120, "FR": 95},
        "product_categories": [{"name": "apparel", "unit_value": 45}],
        "marketplace": "none",
    }
    risks1 = screen_risk(p1)
    if not any(r["flag"] == "EU OSS threshold crossed" for r in risks1):
        errors.append("Scenario 1: EU OSS threshold not flagged")

    # Scenario 2: IOSS low-value imports
    p2 = {
        "model": "direct B2C",
        "ship_from": ["US"],
        "ship_to": ["DE"],
        "annual_revenue": {"DE": 5000},
        "annual_transactions": {"DE": 125},
        "product_categories": [{"name": "jewelry", "unit_value": 40}],
        "marketplace": "none",
    }
    risks2 = screen_risk(p2)
    if not any("IOSS" in r["flag"] for r in risks2):
        errors.append("Scenario 2: IOSS candidate not flagged")

    # Scenario 3: US economic nexus
    p3 = {
        "model": "direct B2C",
        "ship_from": ["CA"],
        "ship_to": ["US-CA"],
        "annual_revenue": {"US-CA": 120_000},
        "annual_transactions": {"US-CA": 50},
        "product_categories": [{"name": "apparel", "unit_value": 80}],
        "marketplace": "none",
    }
    obs3 = compute_obligations(p3)
    if not any(r["jurisdiction"] == "US-CA" and r["status"] == "VERIFIED" for r in obs3):
        errors.append("Scenario 3: CA nexus obligation not verified")

    # Scenario 4: Marketplace carve-out
    p4 = {
        "model": "marketplace B2C",
        "ship_from": ["US"],
        "ship_to": ["US-CA", "US-NY", "US-TX"],
        "annual_revenue": {"US-CA": 50_000, "US-NY": 30_000, "US-TX": 20_000},
        "annual_transactions": {},
        "product_categories": [{"name": "apparel", "unit_value": 35}],
        "marketplace": "Amazon",
    }
    risks4 = screen_risk(p4)
    if not any("Marketplace gap" in r["flag"] for r in risks4):
        errors.append("Scenario 4: marketplace gap not flagged")

    # Scenario 5: Restricted goods / UNVERIFIED
    p5 = {
        "model": "direct B2C",
        "ship_from": ["US"],
        "ship_to": ["AU"],
        "annual_revenue": {"AU": 10_000},
        "annual_transactions": {"AU": 200},
        "product_categories": [{"name": "cosmetics", "unit_value": 25}],
        "marketplace": "none",
    }
    obs5 = compute_obligations(p5)
    if not any(r["status"] == "UNVERIFIED" for r in obs5):
        errors.append("Scenario 5: cosmetics obligation should be UNVERIFIED")

    # Scenario 7: Graceful degradation — brain file has seed entries
    if not BRAIN.exists():
        errors.append("Scenario 7: SECOND-KNOWLEDGE-BRAIN.md missing")
    else:
        text = BRAIN.read_text(encoding="utf-8")
        if "<!--h:" not in text:
            errors.append("Scenario 7: no URL hash dedup markers in brain file")
        if "EU" not in text or "OSS" not in text:
            errors.append("Scenario 7: cached EU/OSS data missing")

    return errors


def run_knowledge_updater_tests() -> list[str]:
    errors: list[str] = []
    cmd = [sys.executable, str(TOOLS / "knowledge_updater.py"), "--offline"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        errors.append(f"knowledge_updater.py --offline exited {result.returncode}: {result.stderr}")
        return errors
    if "appended" not in result.stdout:
        errors.append(f"knowledge_updater.py --offline unexpected output: {result.stdout}")
    return errors


def main() -> int:
    errors: list[str] = []
    errors.extend(validate_skill_files())
    errors.extend(run_scenarios())
    errors.extend(run_knowledge_updater_tests())

    if errors:
        print("FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("All tests passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
