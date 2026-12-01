"""Build occupations_today.csv: one row per O*NET-SOC occupation with
documented, reproducible measures. Standard library only.

Inputs (download with fetch_sources.sh):
  raw/onet/db_29_1_text/         O*NET 29.1 database (CC BY 4.0)
  raw/eloundou/occ_level.csv     Eloundou, Manning, Mishkin & Rock (2024), Science

Measures:
  cognitive_demand  Mean O*NET "Importance" (1-5) across the 21 cognitive
                    abilities (element IDs 1.A.1.*).
  physical_demand   Mean O*NET "Importance" (1-5) across the 19 psychomotor
                    and physical abilities (1.A.2.*, 1.A.3.*).
  job_zone          O*NET Job Zone 1-5 (preparation needed).
  ai_exposure_beta  Eloundou et al. GPT-4 rating, beta = E1 + 0.5*E2: share of
                    an occupation's tasks where an LLM could cut time >=50%.
  ai_exposure_human Same measure from human annotators.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
ONET = HERE / "raw/onet/db_29_1_text"
ELOUNDOU = HERE / "raw/eloundou/occ_level.csv"
OUT = HERE / "output/occupations_today.csv"


def read_tsv(name):
    with open(ONET / name, newline="", encoding="utf-8") as f:
        yield from csv.DictReader(f, delimiter="\t")


def main():
    titles = {r["O*NET-SOC Code"]: r["Title"] for r in read_tsv("Occupation Data.txt")}

    cog, phys = defaultdict(list), defaultdict(list)
    for r in read_tsv("Abilities.txt"):
        if r["Scale ID"] != "IM" or r["Recommend Suppress"] == "Y":
            continue
        eid, code, v = r["Element ID"], r["O*NET-SOC Code"], float(r["Data Value"])
        if eid.startswith("1.A.1."):
            cog[code].append(v)
        elif eid.startswith(("1.A.2.", "1.A.3.")):
            phys[code].append(v)

    zones = {r["O*NET-SOC Code"]: r["Job Zone"] for r in read_tsv("Job Zones.txt")}

    expo = {}
    with open(ELOUNDOU, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            expo[r["O*NET-SOC Code"]] = (float(r["dv_rating_beta"]), float(r["human_rating_beta"]))

    OUT.parent.mkdir(exist_ok=True)
    rows = 0
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["onet_soc", "soc_major", "title", "cognitive_demand", "physical_demand",
                    "job_zone", "ai_exposure_beta", "ai_exposure_human"])
        for code, title in sorted(titles.items()):
            if code not in cog or code not in phys:
                continue  # O*NET has no ability ratings for this occupation
            e = expo.get(code, (None, None))
            w.writerow([code, code[:2], title,
                        round(sum(cog[code]) / len(cog[code]), 3),
                        round(sum(phys[code]) / len(phys[code]), 3),
                        zones.get(code, ""),
                        "" if e[0] is None else round(e[0], 3),
                        "" if e[1] is None else round(e[1], 3)])
            rows += 1
    print(f"wrote {rows} occupations -> {OUT.relative_to(HERE)}", file=sys.stderr)


if __name__ == "__main__":
    main()
