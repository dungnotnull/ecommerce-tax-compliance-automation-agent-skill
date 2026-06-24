# CLAUDE.md — Cross-border E-commerce Tax & Compliance Automation (Idea 209)

**Skill name:** `ecommerce-tax-compliance-automation`  
**Tagline:** Automates indirect-tax calculation and legal-compliance review for cross-border e-commerce, grounded in OECD/EU/US authoritative tax frameworks.  
**Cluster:** `legal-compliance` (compliance-gated — `sub-compliance-check` is mandatory before final output)  
**Source idea:** 209  
**Current phase:** **Phase 0–5 complete** — production-grade, opensource-ready.

## Problem This Skill Solves
Cross-border online sellers face a maze of indirect-tax regimes (EU VAT OSS/IOSS, UK VAT, US state economic-nexus sales tax, AU/NZ GST, Canada GST/HST), customs duties (HS classification, Incoterms, de minimis), and marketplace-facilitator rules. Mistakes mean back-taxes, penalties, blocked shipments, or deregistration. This skill ingests a seller's transaction/jurisdiction profile, computes per-jurisdiction tax obligations, flags compliance gaps against named statutory frameworks, and emits a registration + remittance roadmap — all with cited sources and a mandatory disclaimer that it is **not legal/tax advice**.

## Harness Flow Summary
1. **Intake** → `sub-requirements-gatherer` collects business model, jurisdictions sold to/from, volumes, product categories, marketplace vs. direct.
2. **Risk screen** → `sub-risk-screener` flags high-exposure regimes (nexus thresholds crossed, IOSS needed, restricted goods).
3. **Tax computation** → `sub-tax-calculation-engine` computes VAT/GST/sales-tax + customs duty estimates per jurisdiction with framework citation.
4. **Compliance gate** → `sub-compliance-check` (MANDATORY) verifies registration/filing obligations against statutory sources, adds disclaimer.
5. **Roadmap** → `sub-improvement-roadmap` prioritizes registrations, filings, and process fixes by effort/impact/penalty-exposure.
6. **Synthesize** → `main` harness assembles the Cross-border Tax & Compliance Report.

## Sub-skills
- `sub-requirements-gatherer.md` — structured intake of seller profile and transaction footprint.
- `sub-risk-screener.md` — nexus/threshold/restricted-goods exposure screen.
- `sub-tax-calculation-engine.md` — per-jurisdiction indirect-tax + duty computation against named frameworks.
- `sub-compliance-check.md` — statutory obligation verification + mandatory legal disclaimer (compliance gate).
- `sub-improvement-roadmap.md` — prioritized registration & remediation roadmap.

## Tools Required
- WebSearch, WebFetch (statutory portals)
- Read, Write
- Bash / Python (`tools/knowledge_updater.py`)

## Knowledge Sources
- OECD International VAT/GST Guidelines & tax policy portal (https://www.oecd.org/tax/consumption/)
- EU Taxation & Customs Union — VAT e-commerce package, OSS/IOSS (https://taxation-customs.ec.europa.eu/)
- US state DOR portals + Streamlined Sales Tax (SSUTA); *South Dakota v. Wayfair*, 585 U.S. ___ (2018)
- HMRC (UK VAT), ATO (AU GST), CRA (Canada GST/HST), IRD (NZ GST)
- WCO Harmonized System (https://www.wcoomd.org/)
- ICC Incoterms 2020 (https://iccwbo.org/)
- IBFD / Avalara / TaxJar research notes (secondary, for trend tracking)

## Supporting Tools
- `tools/knowledge_updater.py` — crawls OECD/EU/national-authority tax pages + SSRN tax-law working papers and appends dated entries to `SECOND-KNOWLEDGE-BRAIN.md`.

## Cross-Skill Contracts (Legal-Compliance Cluster)
`sub-compliance-check` and `sub-risk-screener` are designed as reusable, compliance-gated building blocks shared with other legal-compliance skills:

| Partner skill | Cluster | Shared contract |
|---------------|---------|-----------------|
| Idea 212 — Contract review & legal-risk screener | legal-compliance | Imports `sub-compliance-check` to verify statutory/regulatory citations and attach the cluster-wide non-advice disclaimer. Imports `sub-risk-screener` for severity-ranked obligation gaps. |
| Idea 142 — Data-privacy / GDPR compliance | legal-compliance | Imports `sub-compliance-check` for DPAs, SCCs, and supervisory-authority filing obligations. Imports `sub-risk-screener` for jurisdiction-specific data-breach threshold flags. |
| Idea 126 — Employment / contractor classification | legal-compliance | Imports `sub-compliance-check` for worker-classification statutory tests and filing obligations. Imports `sub-risk-screener` for misclassification penalty exposure by jurisdiction. |

**Shared contract requirements:**
- Both sub-skills accept a profile dict and emit a structured table.
- `sub-compliance-check` always appends the verbatim non-advice disclaimer.
- `sub-risk-screener` ranks flags `High/Medium/Low` and cites the threshold/source.
- No final report may be emitted from any cluster skill unless a compliance gate has run.

## Active Development Tasks
- [x] Scaffold all required deliverables
- [x] Expand jurisdiction coverage tables (Phase 3 crawl + seed data)
- [x] Validate de minimis thresholds quarterly
- [x] Integrate cross-skill contracts with legal-compliance cluster
- [x] Pass all 7 test scenarios

## Reference Docs
See `PROJECT-detail.md`, `PROJECT-DEVELOPMENT-PHASE-TRACKING.md`, `SECOND-KNOWLEDGE-BRAIN.md`.
