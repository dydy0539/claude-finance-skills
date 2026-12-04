# Dilution Register — stored dilution pace per company

Used by core **3c-2b (Burry's ROIC)**: OE = (net income + stock compensation ± company-specific items) ÷ (1 + dilution pace).

The pace is the company's general rate of dilution from equity compensation, in % per year. It is set from guidance and checked against two to three fiscal years of 10-K history. Shares are counted gross, before tax withholding. One-time issuance is excluded: acquisitions, partner warrant conversions, offerings, at-the-market sales and convertible conversions. It is stored here so it isn't recalculated each run, and reviewed once a year when the 10-K lands (`filing-check.md` F-7). The method is in SKILL.md 3c-2b.

**Maintenance.**
- A run that sets or revises a pace ends its report with a "Dilution register update" row. Yi installs it here.
- Keep one row per company and replace the row on revision. Note the prior pace in the Notes column.
- Rows are in ticker order.

| Ticker | Pace (%/yr) | Basis | History used (FY: %) | One-offs excluded | Source | Last reviewed | Notes |
|---|---|---|---|---|---|---|---|
