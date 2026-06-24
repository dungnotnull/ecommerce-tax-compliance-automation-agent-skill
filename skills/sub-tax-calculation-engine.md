---
name: sub-tax-calculation-engine
description: Computes per-jurisdiction indirect tax (VAT/GST/sales tax) and customs-duty estimates for cross-border e-commerce, each with a cited rate source.
---

## Purpose
Produce defensible, sourced tax and duty estimates per jurisdiction.

## Inputs
Seller profile (from `sub-requirements-gatherer`); rate/threshold data (WebFetch or `SECOND-KNOWLEDGE-BRAIN.md`).

## Computation Rules

### 1. Destination principle (OECD VAT/GST Guidelines)
For B2C cross-border supplies, the place of taxation is the destination jurisdiction (consumer's location). For B2B, reverse-charge generally applies; this skill focuses on B2C unless the user explicitly states B2B.

### 2. VAT/GST regimes
| Jurisdiction | Tax type | Registration threshold | Standard rate | Reduced rate | Source / effective date |
|--------------|----------|------------------------|---------------|--------------|-------------------------|
| EU OSS (intra-EU distance sales) | VAT | €10,000 EU-wide B2C sales | member-state standard (e.g., DE 19%, FR 20%) | member-state reduced rates | EU VAT e-commerce package, eff. 2021-07-01 |
| EU IOSS (import ≤€150) | VAT | n/a (voluntary) | VAT at member-state rate | n/a | EU VAT e-commerce package, eff. 2021-07-01 |
| UK | VAT | £85,000 taxable turnover | 20% | 5% | HMRC, eff. 2024-04-01 |
| Australia | GST | A$75,000 turnover | 10% | n/a | ATO, eff. ongoing |
| New Zealand | GST | NZ$60,000 turnover | 15% | n/a | IRD, eff. ongoing |
| Canada | GST/HST | C$30,000 in any 4 quarters | 5% GST + HST/PST | provincial | CRA, eff. ongoing |

### 3. US economic nexus (Wayfair)
Compare per-state revenue/transactions to the state's published economic nexus threshold. Representative thresholds:
| State | Threshold | Effective date | Source |
|-------|-----------|----------------|--------|
| CA | $100,000 sales OR 200 transactions | 2019-04-01 | CA CDTFA |
| NY | $500,000 sales AND 100 transactions | 2018-06-21 | NY DOR |
| TX | $500,000 sales | 2019-10-01 | TX CPA |
| FL | $100,000 sales | 2021-07-01 | FL DOR |

If marketplace-facilitator laws apply, mark tax as **facilitator-collected** and separate from seller-owed obligations.

### 4. Customs duty and de minimis
| Destination | Duty de minimis | VAT/GST de minimis | Notes |
|-------------|-----------------|--------------------|-------|
| US | $800 CIF/day | — | Section 321; state sales tax still applies if nexus exists |
| EU | €150 CIF | €0 (exemption abolished) | IOSS covers import VAT ≤€150 |
| UK | £135 | £0 | Low-value consignment relief removed |
| AU | A$1,000 | A$0 | GST collected under vendor model |
| NZ | NZ$400 duty | NZ$0 | GST collected if over registration threshold |
| Canada | C$20 (gifts) / C$150 importations | C$0 | GST/HST applies |

### 5. HS classification (best-effort)
Use WCO HS Nomenclature 2022:
- Apparel: Chapter 61/62
- Leather goods: Chapter 42
- Electronics: Chapter 85
- Cosmetics: Chapter 33

If HS code is unknown, state **"best-effort classification — confirm with customs broker"**.

### 6. Incoterms impact
- **DDP** — seller is importer of record; seller remits import VAT/duty.
- **DAP/DDU** — buyer pays import charges at delivery; seller only remits destination sales/VAT if registered.
- Note: Incoterms do not override statutory registration obligations.

## Outputs
Per-jurisdiction table: `tax type | rate | threshold status | duty estimate | source + effective date`.

## Quality Gate
Every numeric figure carries a source + effective date; facilitator-collected vs. seller-owed separated.
