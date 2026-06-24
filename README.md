# Cross-border E-commerce Tax & Compliance Automation (Idea 209)

A production-grade AI skill for analyzing indirect-tax obligations of cross-border e-commerce sellers across the EU, UK, US, Australia, New Zealand, and Canada.

## What it does
- Captures a seller's business model, jurisdictions, volumes, and product categories.
- Screens for nexus/threshold exposure (EU OSS/IOSS, US *Wayfair* economic nexus, GST/VAT registration thresholds).
- Computes per-jurisdiction VAT/GST/sales-tax and customs-duty estimates, each tied to a named framework and effective date.
- Runs a mandatory compliance gate that verifies registration/filing obligations and attaches a non-advice disclaimer.
- Produces a prioritized registration & remediation roadmap scored by effort, impact, and penalty exposure.

## Repository structure
| Path | Purpose |
|------|---------|
| `skills/main.md` | Main harness and report synthesis rules |
| `skills/sub-*.md` | Sub-skills: intake, risk screen, tax engine, compliance gate, roadmap |
| `tools/knowledge_updater.py` | Crawler/updater for `SECOND-KNOWLEDGE-BRAIN.md` (crawl4ai + requests fallback, offline mode) |
| `tests/test-scenarios.md` | Human-readable scenario descriptions |
| `tests/test_runner.py` | Executable test harness that validates deliverables and runs scenario logic offline |
| `SECOND-KNOWLEDGE-BRAIN.md` | Cached authoritative rate/threshold data with SHA-256 URL hashes for dedup |
| `PROJECT-detail.md` | Detailed architecture, rate matrix, and design decisions |
| `CLAUDE.md` | Skill overview and cross-skill contracts for the legal-compliance cluster |
| `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` | Phase-by-phase completion tracker |

## Quick start
```bash
# Validate all deliverables and run the 7 test scenarios
python tests/test_runner.py

# Append seed/offline knowledge entries (no network, no model runs)
python tools/knowledge_updater.py --offline

# Dry-run a live crawl (requires optional dependencies)
python tools/knowledge_updater.py --dry-run
```

## Optional dependencies
Live crawling needs either `crawl4ai` (primary) or `requests` + `beautifulsoup4` (fallback):
```bash
pip install -r requirements.txt
```
The skill and test harness are fully functional in offline mode without these packages.

## Quality gates
- Every tax figure cites a source + effective date.
- Compliance gate and disclaimer are mandatory before report emission.
- Unverifiable obligations are explicitly flagged `UNVERIFIED`.
- Marketplace-facilitator-collected tax is separated from seller-owed tax.
- Roadmap items carry effort, impact, and penalty-exposure scores.
- Cached rates signal staleness when live sources are unavailable.

## Cross-skill contracts
`sub-compliance-check` and `sub-risk-screener` are shared with the legal-compliance cluster (Idea 212, 142, 126). See `CLAUDE.md` for contract details.

## Disclaimer
This skill provides an automated, informational first-pass analysis based on cited public sources. It is **not legal or tax advice**. Tax law changes frequently and varies by specific facts. Consult a qualified tax professional or attorney before acting.

## License
Open-source — production-grade code, no placeholders.
