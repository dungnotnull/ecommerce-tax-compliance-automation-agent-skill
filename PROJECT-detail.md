# PROJECT-detail.md — Cross-border E-commerce Tax & Compliance Automation

## Executive Summary
A research-first harness that turns a cross-border e-commerce seller's transaction footprint into a defensible indirect-tax and trade-compliance report. It computes VAT/GST/sales-tax and customs-duty estimates per jurisdiction, screens nexus/threshold exposure, runs a mandatory compliance gate against statutory sources, and produces a prioritized registration + remediation roadmap. Every figure is tied to a named framework (OECD VAT/GST Guidelines, EU OSS/IOSS, *Wayfair* economic nexus, WCO Harmonized System, Incoterms 2020). Output always carries a "not legal/tax advice" disclaimer.

## Problem Statement
E-commerce sellers shipping across borders must manage: (1) destination-based VAT/GST with widely varying thresholds and registration regimes; (2) US sales tax with per-state economic nexus post-*Wayfair* (2018); (3) marketplace-facilitator laws that shift collection duties; (4) customs duty, HS classification, Incoterms allocation, and de minimis exemptions. Errors create penalty, interest, and shipment-seizure risk. SMEs cannot afford Big-4 advisory for every market; they need a structured, citeable first-pass analysis.

## Target Users & Use Cases
- **Solo/SME online seller** — "I sell handmade goods to the EU and US. What taxes do I owe and where must I register?" → skill maps obligations + thresholds.
- **Marketplace seller** — "Amazon collects EU VAT for me — what's still my responsibility?" → skill separates facilitator-collected vs. seller-owed.
- **Finance ops** — "We crossed €10k EU distance-sales — do we need OSS?" → skill confirms OSS trigger + filing cadence.
- **Product/logistics** — "What HS code and duty applies to leather wallets into Canada?" → skill estimates duty + de minimis.
- **Pre-launch founder** — "Compliance checklist before selling to AU/NZ?" → skill emits registration roadmap.

## Harness Architecture
```
/ecommerce-tax-compliance-automation
  Stage 1 Intake          → sub-requirements-gatherer  → seller/transaction profile
  Stage 2 Risk screen     → sub-risk-screener          → exposure flags
  Stage 3 Computation   → sub-tax-calculation-engine → per-jurisdiction tax+duty table
  Stage 4 Compliance gate → sub-compliance-check (REQ) → obligations + disclaimer
  Stage 5 Roadmap         → sub-improvement-roadmap    → prioritized actions
  Stage 6 Synthesize      → main.md                    → final report
```

## Full Sub-Skill Catalog
| Sub-skill | Purpose | Inputs | Outputs | Tools | Quality gate |
|-----------|---------|--------|---------|-------|--------------|
| requirements-gatherer | Capture profile | user answers | structured profile JSON | Read | All jurisdictions + product cats captured |
| tax-calculation-engine | Compute tax/duty | profile, rates | per-jurisdiction table | WebSearch/WebFetch | Each figure cites a rate source |
| compliance-check | Verify obligations | profile, computation | obligations + disclaimer | WebFetch | Statutory cite per obligation; disclaimer present |
| risk-screener | Flag exposure | profile | risk register | — | Nexus thresholds checked |
| improvement-roadmap | Prioritize actions | all prior | roadmap table | — | Each action effort+impact+penalty-exposure |

## Skill File Format Specification
Frontmatter: `name`, `description`. Sections: Role & Persona, Workflow, Sub-skills Available, Tools, Output Format, Quality Gates. See `skills/main.md`.

## E2E Execution Flow
1. Invoke → load persona.  
2. Run intake; if jurisdictions unknown, ask.  
3. Risk screen.  
4. Compute taxes (fall back to `SECOND-KNOWLEDGE-BRAIN.md` if web unavailable, signal staleness).  
5. Compliance gate — if obligation cannot be verified, mark `UNVERIFIED` and advise professional review.  
6. Roadmap.  
7. Emit report with disclaimer.  
8. Error handling: missing rate → flag + cite last-known date.

## Reference Rate/Threshold Matrix (verified as of seed date; always re-check live)
| Jurisdiction | Tax type | Registration / Nexus threshold | Standard rate | Key framework | Notes |
|--------------|----------|-------------------------------|---------------|---------------|-------|
| EU (OSS) | VAT | €10,000 EU-wide distance sales (B2C) | 19–27% member-state rates | EU VAT e-commerce package (2021) | OSS optional for intra-EU; IOSS for imports ≤€150 |
| UK | VAT | £85,000 taxable turnover | 20% standard | HMRC VAT Notice 700/1 | Digital services / distance sales register via HMRC |
| US — CA | Sales tax | $100,000 sales OR 200 transactions | 7.25% state base + local | CA DOR + *Wayfair* | Marketplace facilitator law shifts collection |
| US — NY | Sales tax | $500,000 sales + 100 transactions | 4% state + local | NY DOR + *Wayfair* | Higher threshold than many states |
| AU | GST | A$75,000 turnover | 10% | ATO GST Act 1999 | GST on low-value imported goods (vendor collection model) |
| NZ | GST | NZ$60,000 turnover | 15% | IRD GST Act 1985 | Overseas supplier registration required |
| Canada | GST/HST | C$30,000 taxable supplies in any 4-quarter period | 5% GST + provincial HST/PST | CRA | Non-resident digital economy rules expanded |
| US de minimis | Customs duty | $800 CIF/day/shipper | — | CBP 19 USC 1321 | Section 321; used/loophole changes proposed |
| EU de minimis | Customs duty | €150 CIF for duty; €0 VAT exemption abolished | — | EU 2021 e-commerce package | IOSS covers import VAT ≤€150 |
| Incoterms | Duty/VAT allocation | DDP = seller pays; DAP/DDU = buyer pays import charges | — | ICC Incoterms 2020 | DDP requires non-resident importer capability |

## SECOND-KNOWLEDGE-BRAIN Integration
Crawl config in `tools/knowledge_updater.py`. Sources: OECD, EU TAXUD, national DORs, WCO, SSRN tax. Append format: dated entries with jurisdiction tag, rate/threshold, source URL, effective date, and URL hash comment for dedup.

## Quality Gates
- Every tax figure cites a rate/threshold source with effective date.
- Compliance gate run; disclaimer present.
- Unverifiable obligations explicitly flagged.
- Roadmap items carry effort/impact/penalty-exposure.
- Marketplace-facilitator-collected tax separated from seller-owed.
- Staleness signaled when rates come from cached brain.

## Test Scenarios
See `tests/test-scenarios.md` (7 scenarios) and executable `tests/test_runner.py`.

## Key Design Decisions
1. Indirect tax only (no income/corporate tax) to keep scope defensible.
2. Destination-principle default per OECD Guidelines.
3. Mandatory disclaimer — never positioned as legal advice.
4. Staleness signaling when rates come from cached brain.
5. Marketplace-facilitator carve-out always separated from seller-owed tax.
