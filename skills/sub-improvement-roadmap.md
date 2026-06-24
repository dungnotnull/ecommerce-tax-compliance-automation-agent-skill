---
name: sub-improvement-roadmap
description: Produces a prioritized registration and remediation roadmap for cross-border tax compliance, scored by effort, impact, and penalty exposure. Shared across legal-compliance cluster.
---

## Purpose
Convert findings into a sequenced, decision-ready action plan.

## Inputs
Risk register, tax computation, compliance obligations.

## Scoring
For each action, assign:
- **Effort**: S (days), M (weeks), L (months).
- **Impact**: High (removes a known liability), Medium (reduces exposure), Low (process improvement).
- **Penalty exposure**: estimate of potential uncollected tax + interest + penalties if not addressed.

Priority order:
1. High penalty exposure + Low effort (quick wins)
2. High penalty exposure + High effort (strategic must-do)
3. Medium penalty exposure + Low effort
4. Everything else

## Action Templates
| Action | Typical effort | Typical impact | Penalty exposure |
|--------|---------------|----------------|------------------|
| Register for EU OSS | M | High | EU-wide VAT penalties |
| Register for EU IOSS | M | High | Import VAT delays + customer churn |
| Register for US state sales tax | S–M | High | Unremitted sales tax + penalties |
| Appoint fiscal representative (EU/non-EU) | L | High | Inability to register in some member states |
| Reclassify HS code / confirm with broker | S | Medium | Incorrect duty assessment |
| Set up VAT/GST filing calendar | S | Medium | Late-filing penalties |
| Engage tax professional for UNVERIFIED obligations | S | High | Regulatory non-compliance |
| Implement tax-engine integration | L | High | Scaling without automation |

## Procedure
1. Convert each gap/obligation into a concrete action.
2. Score each: Effort (S/M/L), Impact, Penalty exposure.
3. Sequence per priority rules.
4. Add owner suggestion and rough timeline.
5. Note items requiring a professional (do not self-file complex backdated liabilities).

## Outputs
Roadmap table: `action | effort | impact | penalty exposure | priority | timeline`.

## Quality Gate
Every action carries effort, impact, and penalty-exposure; ordered by priority.
