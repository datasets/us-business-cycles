"""Build US business cycle peaks and troughs since 1854 from the NBER Business Cycle Dating Committee's chronology,
https://www.nber.org/sites/default/files/2023-03/BCDC_spreadsheet_for_website.xlsx (kept in archive/).
Writes data/business-cycles.csv (one row per cycle: peak, trough, durations in months). Needs openpyxl.
Run: python3 scripts/build.py
"""
import csv
import re
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
MONTHS = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August",
                                       "September", "October", "November", "December"], 1)}


def parse(cell):
    """'June 1857 (1857Q2)' -> ('1857-06', '1857-Q2')."""
    if cell is None or not str(cell).strip():
        return "", ""
    m = re.fullmatch(r"([A-Z][a-z]+)\s+(\d{4})\s*\((\d{4})Q([1-4])\)", " ".join(str(cell).replace("\xa0", " ").split()))
    assert m, cell
    return f"{m.group(2)}-{MONTHS[m.group(1)]:02d}", f"{m.group(3)}-Q{m.group(4)}"


def num(v):
    return "" if v in (None, "") else str(int(float(v)))


def main():
    ws = openpyxl.load_workbook(ROOT / "archive" / "BCDC_spreadsheet_for_website.xlsx", data_only=True).active
    rows = [r for r in ws.iter_rows(values_only=True) if any(c is not None for c in r)]
    assert str(rows[0][2]).startswith("Peak month") and str(rows[1][6]).startswith("Duration, peak to trough"), rows[:2]
    out = []
    for r in rows[2:]:
        if not (r[3] and re.search(r"\(\d{4}Q[1-4]\)", str(r[3]))):
            continue  # summary and note rows
        pm, pq = parse(r[2])
        tm, tq = parse(r[3])
        out.append([pm, pq, tm, tq, num(r[6]), num(r[7]), num(r[8]), num(r[9])])
    assert out[0][2] == "1854-12" and out[0][0] == "" and len(out) >= 35, out[:1]
    with open(ROOT / "data" / "business-cycles.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["peak_month", "peak_quarter", "trough_month", "trough_quarter", "contraction_months",
                    "expansion_months", "cycle_trough_to_trough_months", "cycle_peak_to_peak_months"])
        w.writerows(out)
    print(f"{len(out)} rows: {len(out) - 1} recessions, {out[1][0]} to {out[-1][2]}")


if __name__ == "__main__":
    main()
