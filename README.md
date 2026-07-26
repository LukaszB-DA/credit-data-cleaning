# Credit Data Cleaning — Excel/Power Query + Python

🇬🇧 English · 🇵🇱 [Wersja polska](README.pl.md)

## Overview

An exercise cleaning the same deliberately "dirtied" bank dataset (based on
the real historical HMEQ credit dataset, ~900 records) using two independent
methods: Power Query and Python (pandas). This was my first real hands-on
work with Power Query at this scale — the queries aren't polished for
elegance, but the cleaning process itself is complete and correct.

The layer of errors (date formats, duplicates, inconsistent missing-value
representations, etc.) was deliberately added to the original data for this
exercise — it is not the natural state of the source dataset.

## Issues to detect and fix

- duplicate rows (exact and "near-duplicate" with minor differences)
- dates in five different formats within a single column
- inconsistent decimal separators and multiple missing-value representations
  (`NULL`, `-`, `brak danych`, `N/A`, `?`, empty)
- inconsistent casing and whitespace in categorical columns
- illogical outlier values (e.g. 99 years of job tenure, a 999% debt-to-
  income ratio, a negative count of credit lines)

## Files

| File | Description |
|---|---|
| `kredyty_dane_brudne.xlsx` | raw input file |
| `clean_credit_data_PQ.xlsx` | Power Query cleaning result |
| `clean_credit_data.py` | pandas cleaning script |
| `kredyty_dane_czyste_python.xlsx` | Python cleaning result |

## Result

Both independent pipelines (Power Query and pandas) converged on the exact
same outcome: **674 rows, 0 duplicates**, all columns in correct data types —
confirming the consistency of both approaches.

## Takeaways

The main value of this exercise wasn't the cleaning itself, but understanding
*why* some errors are more dangerous than others — e.g. a date like
`02/23/2025` in the wrong format can silently convert into the wrong date
instead of throwing a visible error. Python also allows a single cleaning
rule to be applied across many columns at once, whereas Power Query's
click-based workflow requires repeating it column by column.

---

*Author: [LukaszB-DA](https://github.com/LukaszB-DA) · Portfolio project — credit data cleaning (Excel/Power Query + Python).*
