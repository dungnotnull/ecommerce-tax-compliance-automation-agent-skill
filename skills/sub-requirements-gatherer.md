---
name: sub-requirements-gatherer
description: Structured intake of a cross-border e-commerce seller's business model, jurisdictions, volumes, and product categories.
---

## Purpose
Build a complete, structured seller profile so tax computation and compliance checks operate on verified facts, not assumptions.

## Inputs
User-provided business description; optional transaction exports.

## Intake Schema
Capture the following fields. Ask the user for any missing **required** fields; mark optional fields as `unknown` rather than guessing.

| Field | Required | Description |
|-------|----------|-------------|
| `model` | Yes | direct-to-consumer storefront, marketplace (Amazon/Etsy/eBay), or hybrid; B2C vs. B2B mix |
| `ship_from` | Yes | country/countries where goods ship from; include FBA/warehouse locations |
| `ship_to` | Yes | list of destination countries/states (jurisdictions) |
| `annual_revenue` | Per jurisdiction | revenue per ship-to jurisdiction in local currency or USD |
| `annual_transactions` | Per jurisdiction | transaction count per ship-to jurisdiction |
| `product_categories` | Yes | categories, material, HS code if known, unit value |
| `incoterms` | Yes | default shipping terms (DDP, DAP, DDU, etc.) |
| `registrations` | No | existing VAT/GST/sales-tax registrations, OSS/IOSS/EORI |
| `marketplace` | Yes | platform(s) used; `none` for pure direct |
| `restricted_goods` | No | alcohol, cosmetics, electronics, medical devices, etc. |

## Validation Rules
1. If `ship_to` includes EU member states, ask whether sales are **intra-EU distance** or **import from outside EU**.
2. If `ship_to` includes US states, ask for **revenue and transaction count per state**.
3. If `marketplace` = Amazon/eBay/Etsy, ask whether seller uses fulfillment (FBA) because warehouse/fulfillment presence can create nexus.
4. If product unit value > €150 and destination EU, note **duty exposure** in addition to VAT.
5. If any required field is missing, output `unknowns[]` and ask targeted follow-up questions.

## Outputs
A structured profile object:
```json
{
  "model": "direct B2C",
  "ship_from": ["GB"],
  "ship_to": ["DE", "FR"],
  "annual_revenue": {"DE": 8000, "FR": 6000, "currency": "EUR"},
  "annual_transactions": {"DE": 120, "FR": 95},
  "product_categories": [
    {"name": "apparel", "material": "cotton", "unit_value": 45, "currency": "EUR"}
  ],
  "incoterms": "DDP",
  "registrations": [],
  "marketplace": "none",
  "restricted_goods": [],
  "unknowns": []
}
```

## Quality Gate
All ship-to jurisdictions and product categories captured; unknowns listed for downstream flagging.
