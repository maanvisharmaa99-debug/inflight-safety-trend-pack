# Inflight Safety Trend Pack

A sample analysis of public NASA ASRS flight attendant reports (Jan 2019 to Aug 2026, 1,491 reports). It shows how cabin safety reports can become trends, crew newsletters, a risk tracker and a methods note.

Not airline data. Not company policy.

## What is inside
- `index.html`: interactive dashboard (filters by year, event group, phase, focus)
- `downloads/`: monthly safety newsletter, quarterly injury newsletter, SRA tracker with trend tables (Excel), methods note
- `analysis/`: Python code (`load.py`, `prep.py`, `analysis.py`, `docs.py`, `sra.py`) and charts

## Main finding
Door and slide reports rose from 14 in 2024 to 132 in 2025. 131 of 183 since 2019 happened while the aircraft was parked.

## Limits
ASRS reports are voluntary and unverified, so counts are reports, not events. There are no flight counts, so no rates. Themes come from keyword counts on the report text.

## Run it again
Export the same ASRS searches as CSV, set the file paths in `analysis/load.py`, then run `analysis.py`, `docs.py` and `sra.py` (Python 3, pandas, matplotlib, python-docx, openpyxl).

Source: NASA Aviation Safety Reporting System. Analysis by Manvi Sharma.
