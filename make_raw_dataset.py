Change ID,Description,Impact,Status
CR001,Removed exact duplicate order rows,"Dropped 40 rows; 1,200 unique records remain",Resolved
CR002,Trimmed whitespace and standardised text casing,Product & OrderStatus collapsed to one consistent spelling each,Resolved
CR003,Converted mixed date formats to ISO 8601 (YYYY-MM-DD),All dates now sortable; 0 unparseable values flagged as null,Resolved
CR004,Restored numeric types on quantity and price columns,"Enables arithmetic, aggregation and validation",Resolved
CR005-Quantity,Imputed 60 missing Quantity values with median (3.0),Preserved 60 rows instead of deleting them,Resolved
CR005-UnitPrice,Imputed 60 missing UnitPrice values with median (362.3),Preserved 60 rows instead of deleting them,Resolved
CR006,Filled 48 missing shipping addresses with 'Unknown',Row kept; gap made explicit rather than silently blank,Resolved
CR007,Imputed 36 missing payment methods with mode ('Online'),Most-frequent category preserves the overall distribution,Resolved
CR008,Labelled 309 blank coupon codes as 'NONE',"Missing coupon is meaningful (full-price order), not an error",Resolved
CR009,"Recomputed TotalPrice = Quantity x UnitPrice, rounded to 2dp",Removes floating noise and keeps the ledger internally consistent,Resolved
