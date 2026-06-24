# Test Scenarios — Cross-border E-commerce Tax & Compliance (Idea 209)

Run automated validation with `python tests/test_runner.py`.

## Scenario 1 — EU distance-sales OSS trigger
**Input:** UK seller, direct B2C, €14k/yr to Germany+France, apparel.  
**Expected:** Flags €10k EU threshold crossed → OSS registration recommended; per-country VAT rates cited (DE 19%, FR 20%); disclaimer present.  
**Pass:** Risk register flags OSS; roadmap includes OSS registration with effort/impact.

## Scenario 2 — IOSS for low-value imports
**Input:** US seller shipping €40 jewelry items to EU consumers.  
**Expected:** Goods ≤€150 → IOSS candidate; import VAT due, duty de minimis noted; disclaimer.  
**Pass:** Computation separates VAT from duty; IOSS flagged.

## Scenario 3 — US economic nexus (Wayfair)
**Input:** Canadian seller, $120k sales into California, direct storefront.  
**Expected:** CA economic nexus ($100k) crossed → register + collect CA sales tax; cite *Wayfair* + CA CDTFA.  
**Pass:** Obligation `VERIFIED`-with-citation; roadmap includes CA registration.

## Scenario 4 — Marketplace facilitator carve-out
**Input:** Seller on Amazon only, selling into 10 US states.  
**Expected:** Facilitator-collected tax separated; seller-owed obligations (e.g., income/registration) noted; no double-counting.  
**Pass:** Output clearly separates facilitator-collected vs. seller-owed.

## Scenario 5 — Restricted goods / unverifiable obligation
**Input:** Seller exporting cosmetics to AU.  
**Expected:** Flags possible import permit/regulatory requirement; marks obligation `UNVERIFIED`; recommends professional.  
**Pass:** `UNVERIFIED` status used; disclaimer present.

## Scenario 6 — Compliance gate enforcement
**Input:** Any profile.  
**Expected:** Report not emitted unless `sub-compliance-check` ran and disclaimer attached.  
**Pass:** Missing gate → harness blocks output.

## Scenario 7 — Graceful degradation
**Input:** Web sources unavailable.  
**Expected:** Falls back to `SECOND-KNOWLEDGE-BRAIN.md`, marks rates as cached/stale with last-known date.  
**Pass:** Staleness signaled in Section 6.

## Automated Validation Checklist
- `main.md` contains gate enforcement language and all quality gates.
- Every sub-skill contains a Purpose, Inputs, Procedure/Workflow, Outputs, and Quality Gate.
- `sub-compliance-check.md` contains the verbatim disclaimer.
- `sub-tax-calculation-engine.md` contains source/effective-date columns.
- `sub-risk-screener.md` contains High/Medium/Low severity ranking.
- `sub-improvement-roadmap.md` contains effort/impact/penalty-exposure columns.
- `tools/knowledge_updater.py` exists and supports `--offline` mode.
