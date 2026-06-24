---
name: sub-compliance-check
description: Mandatory compliance gate — verifies registration/filing obligations against statutory sources and attaches the legal disclaimer. Shared across the legal-compliance cluster.
---

## Purpose
Ensure no tax/compliance output is emitted without statutory verification and a clear non-advice disclaimer.

## Inputs
Seller profile + tax computation.

## Procedure
1. For each jurisdiction, identify the **registration trigger** and confirm whether the seller has crossed it.
2. Determine **filing obligations**: frequency (monthly/quarterly/annual), portal (OSS/IOSS, state DOR), record-keeping duration.
3. Verify each obligation against a statutory/authority source (WebFetch). If unverifiable, mark **UNVERIFIED** and recommend professional review.
4. Flag **restricted/regulated goods** (alcohol, cosmetics, electronics) needing extra permits.
5. Insert the mandatory disclaimer.

## Registration/Filing Rules by Jurisdiction

| Jurisdiction | Trigger | Obligation | Frequency | Portal/Source |
|--------------|---------|------------|-----------|---------------|
| EU OSS | >€10,000 EU-wide B2C distance sales | Register for OSS; charge VAT at destination rate; file return | Quarterly | EU TAXUD OSS portal |
| EU IOSS | Import B2C goods ≤€150 from outside EU | Register for IOSS; collect VAT at checkout; monthly return | Monthly | EU TAXUD IOSS portal |
| UK VAT | >£85,000 taxable turnover | Register for VAT; file MTD returns | Quarterly | HMRC |
| US-CA | >$100k sales OR 200 transactions | Register with CA DOR; collect/remit sales tax | Monthly/Quarterly/Annual based on volume | CA CDTFA |
| AU GST | >A$75,000 turnover | Register for GST; file BAS | Quarterly | ATO |
| NZ GST | >NZ$60,000 turnover | Register for GST; file GST returns | Monthly/2-monthly/6-monthly | IRD |
| Canada GST/HST | >C$30,000 in any 4 quarters | Register for GST/HST account; file returns | Monthly/Quarterly/Annual | CRA |

## Mandatory Disclaimer (verbatim)
> This report is an automated, informational first-pass analysis based on cited public sources as of the stated dates. It is **not legal or tax advice**. Tax law changes frequently and varies by specific facts. Consult a qualified tax professional or attorney before acting.

## Outputs
Obligations table (`jurisdiction | obligation | status | citation`) + disclaimer block.

## Quality Gate
Disclaimer present; every obligation either `VERIFIED`-with-citation or explicitly `UNVERIFIED`.
