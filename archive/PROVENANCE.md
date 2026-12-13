# Provenance

All files retrieved 13 December 2026 from the US Bureau of Labor Statistics. Checksums in `SHA256SUMS`.

- `rates-2006.xlsx` … `rates-2022.xlsx`: https://www.bls.gov/iif/fatal-injuries-tables/archive/fatal-occupational-injuries-hours-based-rates-<year>.xlsx
- `rates-2023.xlsx`, `rates-2024.xlsx`: https://www.bls.gov/iif/fatal-injuries-tables/fatal-occupational-injuries-hours-based-rates-<year>.xlsx

Each is BLS's table "Fatal occupational injuries, total hours worked, and rates of fatal occupational injuries by selected worker characteristics, occupations, and industries, civilian workers". Only the "Total" row and the occupation section are used. Column layouts differ by year (counts to 2018; codes from 2017; margins of error from 2016); `scripts/build.py` maps columns by header.

BLS blocks requests without a User-Agent that identifies the requester; the files were fetched with a descriptive User-Agent.

Build: `python3 scripts/build.py` (needs openpyxl).
