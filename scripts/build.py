"""Build data/fatal-injury-rates-by-occupation.csv from the archived BLS CFOI hours-based rate tables."""
import csv, re, warnings
from pathlib import Path
import openpyxl

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parent.parent
FOOTNOTE = re.compile(r"(?<=[A-Za-z\)])\d+$")


def num(x):
    if x is None or (isinstance(x, str) and x.strip() in ("", "-", "--", "no data", "<50")):
        return None
    if isinstance(x, (int, float)):
        return x
    return float(x.replace(",", ""))


rows = []
for year in range(2006, 2025):
    ws = openpyxl.load_workbook(ROOT / f"archive/rates-{year}.xlsx").worksheets[0]
    header = [c.value for c in next(r for r in ws.iter_rows() if r[0].value == "Characteristic")]
    col = {}
    for i, h in enumerate(header):
        h = str(h or "").lower()
        for key, label in [("code", "code"), ("deaths", "fatal injuries"), ("hours", "hours"), ("rate", "injury rate"), ("moe", "margin of error")]:
            if label in h:
                col[key] = i
    assert {"hours", "rate"} <= col.keys(), (year, header)
    soc = None
    for r in ws.iter_rows():
        t = r[0].value
        if isinstance(t, str) and "Standard Occupational Classification" in t:
            soc = re.search(r"(\d{4})", t).group(1)
    assert soc, year
    in_occ = False
    for r in ws.iter_rows():
        name = r[0].value
        if not isinstance(name, str) or not name.strip():
            continue
        name = FOOTNOTE.sub("", name.strip())
        if name == "Occupation":
            in_occ = True
            continue
        if not in_occ and name != "Total":
            continue
        if name.startswith("Industry"):
            break
        v = [c.value for c in r]
        get = lambda k: v[col[k]] if k in col else None
        code = get("code")
        code = "" if code in (None, "no data") or not str(code).strip() or "no data" in str(code) else str(code).strip()
        deaths, hours, rate, moe = num(get("deaths")), num(get("hours")), num(get("rate")), num(get("moe"))
        # 2018's table stores unrounded values; round to the precision BLS displays
        hours = round(hours) if hours is not None and year == 2018 else hours
        rate = round(rate, 1) if rate is not None else None
        moe = (round(moe, 1) if year == 2018 else round(moe, 2)) if moe is not None else None
        if hours is None and rate is None and deaths is None:
            continue  # section label ("Civilian Occupations") or blank
        rows.append({
            "year": year,
            "occupation": "All workers" if name == "Total" else name,
            "soc_code": code,
            "soc_version": soc,
            "level": 0 if name == "Total" else 1 + int((r[0].alignment.indent or 0) // 2),
            "fatal_injuries": int(deaths) if deaths is not None else "",
            "hours_worked_millions": hours if hours is not None else "",
            "fatal_injury_rate": rate if rate is not None else "",
            "margin_of_error": moe if moe is not None else "",
        })

with open(ROOT / "data/fatal-injury-rates-by-occupation.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
print(len(rows), "rows")
