# SECOND-KNOWLEDGE-BRAIN — Cross-border E-commerce Tax & Compliance

## Core Concepts & Frameworks
- **Destination principle (OECD)** — VAT/GST accrues where consumption occurs; the default for B2C cross-border.
- **EU VAT e-commerce package (2021)** — €10,000 EU-wide distance-sales threshold; **OSS** (One-Stop Shop) for intra-EU B2C; **IOSS** (Import One-Stop Shop) for imported goods ≤ €150; abolition of the low-value import VAT exemption.
- **US economic nexus (*South Dakota v. Wayfair*, 2018)** — states may require collection on economic activity (commonly $100k sales or 200 transactions/state); **marketplace-facilitator laws** shift collection to platforms.
- **Customs** — WCO Harmonized System (HS) classification; ICC Incoterms 2020 allocate duty/VAT responsibility (DDP vs. DAP); **de minimis** thresholds (e.g., US $800, EU €150 for duty).
- **GST regimes** — AU (A$75k registration; GST on low-value imported goods), NZ, Canada GST/HST (and provincial PST/QST).

## Key Reference Frameworks (citable)
| Framework | Issuer | Use |
|-----------|--------|-----|
| International VAT/GST Guidelines | OECD | Destination principle, B2C place-of-supply |
| VAT e-commerce package / OSS-IOSS | EU TAXUD | EU registration & filing |
| SSUTA (Streamlined Sales Tax) | SST Governing Board | US multistate simplification |
| Harmonized System | WCO | Customs classification |
| Incoterms 2020 | ICC | Duty/VAT responsibility allocation |

## Key Research Papers
| Title | Authors | Year | Venue | Link | Relevance |
|-------|---------|------|-------|------|-----------|
| Taxing the Digital Economy | OECD | 2021 | OECD/G20 BEPS | https://www.oecd.org/tax/beps/ | Pillar framework context |
| The Wayfair Decision and Online Sales Tax | various | 2019 | SSRN | https://www.ssrn.com/index.cfm/en/jpt/ | US nexus shift |

## State-of-the-Art Methods & Tools
Real-time tax engines (Avalara, TaxJar, Vertex); HS-code AI classifiers; OSS/IOSS quarterly filing portals.

## Authoritative Data Sources
- OECD tax portal: https://www.oecd.org/tax/consumption/
- EU TAXUD VAT e-commerce: https://taxation-customs.ec.europa.eu/taxation/vat/vat-e-commerce_en
- UK HMRC VAT: https://www.gov.uk/topic/business-tax/vat
- AU ATO GST: https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes
- NZ IRD GST: https://www.ird.govt.nz/gst
- Canada CRA GST/HST: https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses.html
- WCO HS: https://www.wcoomd.org/en/topics/nomenclature/instrument-and-tools.aspx
- ICC Incoterms: https://iccwbo.org/business-solutions/incoterms-rules/
- SSRN tax law: https://www.ssrn.com/index.cfm/en/jpt/

## Analytical Frameworks
OECD destination principle; nexus-threshold matrix; HS-classification + de minimis decision tree; Incoterms responsibility map.

## Self-Update Protocol
`knowledge_updater.py` runs weekly: crawl OECD/EU/national authority change-logs + SSRN tax-law working papers; extract jurisdiction, rate/threshold, effective date; dedup by URL hash; append below.

## Seed Rate/Threshold Entries
- 2026-06-18 — [EU] EU-wide distance-sales OSS threshold €10,000 (eff. 2021-07-01) https://taxation-customs.ec.europa.eu/taxation/vat/vat-e-commerce_en <!--h:edafa45c4fae-->
- 2026-06-18 — [EU] IOSS import VAT for goods ≤€150, duty de minimis €150 (eff. 2021-07-01) https://taxation-customs.ec.europa.eu/taxation/vat/vat-e-commerce_en <!--h:edafa45c4fae-->
- 2026-06-18 — [UK] UK VAT registration threshold £85,000; standard rate 20% (eff. 2024-04-01) https://www.gov.uk/topic/business-tax/vat <!--h:3607dbc34ae5-->
- 2026-06-18 — [US-CA] CA economic nexus $100,000 sales OR 200 transactions (eff. 2019-04-01) https://www.cdtfa.ca.gov/ <!--h:68d8418f83f6-->
- 2026-06-18 — [US-NY] NY economic nexus $500,000 sales + 100 transactions (eff. 2018-06-21) https://www.tax.ny.gov/ <!--h:99d225a8e6b9-->
- 2026-06-18 — [AU] GST registration threshold A$75,000; standard rate 10% (eff. ongoing) https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes <!--h:96dab69bdd0e-->
- 2026-06-18 — [NZ] GST registration threshold NZ$60,000; standard rate 15% (eff. ongoing) https://www.ird.govt.nz/gst <!--h:dfb1d37fd7be-->
- 2026-06-18 — [CA] GST/HST registration threshold C$30,000 in any 4-quarter period; GST 5% + HST/PST (eff. ongoing) https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses.html <!--h:cfb2bad39e68-->
- 2026-06-18 — [US] CBP Section 321 de minimis $800 CIF/day/shipper (eff. ongoing) https://www.cbp.gov/trade/programs-administration/entry-summary/321 <!--h:06a79abba57c-->
- 2026-06-18 — [WCO] HS Nomenclature 2022 edition for tariff classification (eff. 2022-01-01) https://www.wcoomd.org/en/topics/nomenclature/instrument-and-tools.aspx <!--h:daa460c71cdf-->

## Knowledge Update Log
- 2026-06-18 — Seed entry: frameworks and thresholds above captured at scaffold time. Verify EU/US thresholds each quarter.
- 2026-06-24 — Phase 3 completion: `knowledge_updater.py` hardened with crawl4ai/requests fallback, dedup, offline mode, and seed entries above.
