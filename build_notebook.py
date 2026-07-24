# Data Cleaning Report

**Project 1 | DecodeLabs Industrial Training Kit - Batch 2026**

Generated: 24 July 2026, 17:54

## Before and after

| Metric | Raw | Cleaned |
| --- | --- | --- |
| Rows | 1,240 | 1,200 |
| Duplicate rows | 40 | 0 |
| Missing cells | 529 | 0 |
| Date format | mixed (3 formats) | ISO 8601 |
| Product spellings | up to 5 per value | 1 per value |

The verification gate passes: zero duplicates, zero missing cells, one date format, one spelling per category.

## Change log

Every transformation, in the order it was applied.

| Change ID | Description | Impact | Status |
| --- | --- | --- | --- |
| CR001 | Removed exact duplicate order rows | Dropped 40 rows; 1,200 unique records remain | Resolved |
| CR002 | Trimmed whitespace and standardised text casing | Product & OrderStatus collapsed to one consistent spelling each | Resolved |
| CR003 | Converted mixed date formats to ISO 8601 (YYYY-MM-DD) | All dates now sortable; 0 unparseable values flagged as null | Resolved |
| CR004 | Restored numeric types on quantity and price columns | Enables arithmetic, aggregation and validation | Resolved |
| CR005-Quantity | Imputed 60 missing Quantity values with median (3.0) | Preserved 60 rows instead of deleting them | Resolved |
| CR005-UnitPrice | Imputed 60 missing UnitPrice values with median (362.3) | Preserved 60 rows instead of deleting them | Resolved |
| CR006 | Filled 48 missing shipping addresses with 'Unknown' | Row kept; gap made explicit rather than silently blank | Resolved |
| CR007 | Imputed 36 missing payment methods with mode ('Online') | Most-frequent category preserves the overall distribution | Resolved |
| CR008 | Labelled 309 blank coupon codes as 'NONE' | Missing coupon is meaningful (full-price order), not an error | Resolved |
| CR009 | Recomputed TotalPrice = Quantity x UnitPrice, rounded to 2dp | Removes floating noise and keeps the ledger internally consistent | Resolved |

## Method notes

- **Duplicates removed before imputation** so no effort is spent filling gaps in rows that are about to be deleted.
- **Median, not mean, for numeric gaps** - the brief warns that mean is dragged around by outliers; median is robust.
- **Mode for the categorical gap** (payment method) preserves the existing distribution.
- **Blank coupons became 'NONE', not an imputed value** - a missing coupon means the customer paid full price, which is real information, not an error to paper over.
- **TotalPrice was recomputed, not imputed** - it is a derived column (Quantity x UnitPrice), so the honest fix is to recalculate it.