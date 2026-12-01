"""Read-only: proposes extra university offerings so each programme lists up to 5
universities, using only KUCCPS's official 2025/2026 degree programmes list
(DEGREE_PROGRAMMES_2025.pdf, which reports the 2023 and 2022 cutoffs).

Rules
- A row counts only if its official programme name is the same degree as ours:
  either a name already used by one of our verified entries for that programme,
  or a formatting variant listed in EXTRA_NAMES below.
- Both cutoff years must be published (rows showing "-" are skipped).
- One entry per university. Universities already in the catalogue come first,
  then larger universities (more programmes in the official list).
- Cutoffs are copied exactly: latestCutoff = 2023 column, previousCutoff = 2022.

Writes catalogue_verification/extra_offerings_proposal.json and prints a summary.
Run from the project root:  python catalogue_verification/propose_extra_offerings.py
"""
import json
import os
import re
import sys
from collections import Counter

import pdfplumber

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "backend"))
from programmes_catalog import PROGRAMMES  # noqa: E402

TARGET = 5

# Same degree, different spelling in the official list.
EXTRA_NAMES = {
    "Bachelor of Science in Electrical and Electronic Engineering": [
        "BACHELOR OF ENGINEERING (ELECTRICAL AND ELECTRONIC ENGINEERING)",
        "BACHELOR OF ENGINEERING (ELECTRICAL AND ELECTRONICS ENGINEERING)",
        "BACHELOR OF SCIENCE (ELECTRICAL & ELECTRONICS ENGINEERING)",
        "BACHELOR OF SCIENCE (ELECTRICAL AND ELECTRONICS ENGINEERING)",
        "BACHELOR OF SCIENCE IN ELECTRICAL & ELECTRONIC ENGINEERING",
        "BACHELOR OF SCIENCE IN ELECTRICAL AND ELECTRONICS ENGINEERING",
    ],
    "Bachelor of Science in Hospitality Management": [
        "BACHELOR OF SCIENCE IN HOSPITALITY MANAGEMENT",
    ],
    "Bachelor of Science in Real Estate Management": [
        "BACHELOR OF REAL ESTATE",
        "BACHELOR OF SCIENCE (REAL ESTATE)",
    ],
    "Bachelor of Science in Human Resource Management": [
        "BACHELOR OF HUMAN RESOURCE MANAGEMENT",
        "BACHELOR OF HUMAN RESOURCES MANAGEMENT",
        "BACHELOR OF SCIENCE (HUMAN RESOURCE MANAGEMENT)",
    ],
    "Bachelor of Urban and Regional Planning": [
        "BACHELOR OF THE BUILT ENVIRONMENT (URBAN AND REGIONAL PLANNING)",
    ],
    "Bachelor of Science in Data Science and Analytics": [
        "BACHELOR OF SCIENCE IN DATA SCIENCE AND ANALYTICS",
        "BACHELOR OF SCIENCE IN DATA SCIENCE",
        "BACHELOR OF SCIENCE DATA SCIENCE",
    ],
    "Bachelor of Science in Environmental Science": [
        "BACHELOR OF ENVIRONMENTAL SCIENCE",
        "BACHELOR OF SCIENCE (ENVIRONMENTAL SCIENCE)",
        "BACHELOR OF SCIENCE IN ENVIRONMENTAL SCIENCE",
    ],
    "Bachelor of Arts in Political Science and Public Administration": [
        "BACHELOR OF ARTS (POLITICAL SCIENCE & PUBLIC ADMINISTRATION)",
        "BACHELOR OF ARTS IN POLITICAL SCIENCE AND PUBLIC ADMINISTRATION",
    ],
    "Bachelor of Science in Forestry": [
        "BACHELOR OF SCIENCE (FORESTRY)",
        "BACHELOR OF SCIENCE IN FORESTRY",
    ],
}

# Names our current entries resolve to that are NOT the same degree, so they are
# never used to find more universities.
NOT_SAME_DEGREE = {"BACHELOR OF SCIENCE (AGROFORESTRY & RURAL DEVELOPMENT)"}

NUM = re.compile(r"\d{1,2}\.\d+")


def load_rows():
    rows = []
    with pdfplumber.open(os.path.join(HERE, "DEGREE_PROGRAMMES_2025.pdf")) as pdf:
        for page in pdf.pages:
            for table in page.extract_tables():
                for r in table:
                    if r and len(r) >= 6 and r[1] and r[2] and r[3] and r[1].strip().isdigit():
                        rows.append({
                            "code": r[1].strip(),
                            "inst": " ".join(r[2].split()),
                            "prog": " ".join(r[3].split()),
                            "c23": (r[4] or "").strip(),
                            "c22": (r[5] or "").strip(),
                        })
    return rows


def main():
    rows = load_rows()
    by_code = {r["code"]: r for r in rows}
    inst_size = Counter(r["inst"] for r in rows)
    known_insts = {}
    for p in PROGRAMMES:
        for u in p["offeringUniversities"]:
            r = by_code.get(str(u["kuccpsCode"]))
            if r:
                known_insts[r["inst"]] = u

    proposal, summary = {}, []
    for p in PROGRAMMES:
        have = p["offeringUniversities"]
        names = {by_code[str(u["kuccpsCode"])]["prog"] for u in have if str(u["kuccpsCode"]) in by_code}
        names = (names - NOT_SAME_DEGREE) | set(EXTRA_NAMES.get(p["title"], []))
        have_insts = {by_code[str(u["kuccpsCode"])]["inst"] for u in have if str(u["kuccpsCode"]) in by_code}
        have_names = {u["universityName"] for u in have}
        cands = [
            r for r in rows
            if r["prog"] in names and r["inst"] not in have_insts
            and NUM.fullmatch(r["c23"]) and NUM.fullmatch(r["c22"])
        ]
        cands.sort(key=lambda r: (r["inst"] not in known_insts, -inst_size[r["inst"]], r["code"]))
        picked, seen = [], set()
        for r in cands:
            if len(have) + len(picked) >= TARGET:
                break
            if r["inst"] in seen:
                continue
            known = known_insts.get(r["inst"])
            if known and known["universityName"] in have_names:
                continue
            seen.add(r["inst"])
            picked.append({
                "officialInstitution": r["inst"],
                "officialProgramme": r["prog"],
                "kuccpsCode": r["code"],
                "latestCutoff": float(r["c23"]),
                "previousCutoff": float(r["c22"]),
                "knownUniversityName": known["universityName"] if known else None,
            })
        proposal[p["id"]] = {"title": p["title"], "add": picked}
        summary.append((len(have), len(picked), p["title"]))

    out = os.path.join(HERE, "extra_offerings_proposal.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(proposal, f, indent=2)
    total_before = sum(a for a, _, _ in summary)
    total_added = sum(b for _, b, _ in summary)
    print(f"official rows: {len(rows)}")
    print(f"entries: {total_before} -> {total_before + total_added} (+{total_added})")
    print(Counter(a + b for a, b, _ in summary))
    for a, b, t in summary:
        if a + b < 4:
            print(f"  still under 4: {t} ({a + b})")
    new_insts = sorted({x["officialInstitution"] for v in proposal.values() for x in v["add"] if not x["knownUniversityName"]})
    print(f"universities not yet in the catalogue ({len(new_insts)}):")
    for i in new_insts:
        print("  ", i)


if __name__ == "__main__":
    main()
