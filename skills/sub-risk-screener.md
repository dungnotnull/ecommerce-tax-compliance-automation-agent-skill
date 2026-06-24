---
name: sub-risk-screener
description: Flags high-exposure tax/compliance situations (crossed nexus thresholds, IOSS need, restricted goods) for cross-border e-commerce. Shared across legal-compliance cluster.
---

## Purpose
Surface the highest-penalty-risk exposures early so computation and roadmap focus on what matters.

## Inputs
Seller profile.

## Screening Matrix

| Exposure | Trigger | Severity | Rationale |
|----------|---------|----------|-----------|
| EU OSS threshold crossed | EU-wide B2C distance sales ≥€10,000 | High | Retroactive registration + interest possible |
| EU IOSS candidate | Imports to EU B2C ≤€150 | High | Without IOSS, import VAT collected at customs = bad UX; possible delays |
| US economic nexus | State revenue/transactions exceed threshold | High | Penalties for uncollected sales tax; retroactive liability |
| Backdated exposure | Thresholds likely crossed in prior periods | High/Medium | Voluntary disclosure programs may be needed |
| Restricted goods | Alcohol, cosmetics, electronics, medical | Medium/High | Import permits / excise / safety marking required |
| Marketplace gap | Obligations not covered by facilitator | Medium | Income tax, income reporting, state income nexus |
| Near-threshold | ≥80% of threshold | Low/Medium | Monitor quarterly |

## Procedure
1. Compare per-jurisdiction volumes to nexus/distance-sales thresholds; flag any crossed or near-crossing (>80%).
2. Check IOSS/OSS need: imported goods ≤€150 to EU B2C → IOSS candidate; intra-EU distance sales >€10,000 → OSS candidate.
3. Backdated exposure: if current volumes are over threshold, estimate prior-year volumes; flag if likely crossed.
4. Restricted goods: flag categories needing import permits or excise.
5. Marketplace gaps: identify obligations NOT covered by facilitator collection.
6. Rank flags `High/Medium/Low` by penalty + likelihood.

## Outputs
Risk register: `flag | jurisdiction | severity | rationale`.

## Quality Gate
All jurisdictions screened against thresholds; each flag has a severity and rationale.
