"""Adds the universities in extra_offerings_proposal.json to the catalogue, in both
backend/programmes_catalog.py and the app's built-in copy
(flutter_app/lib/data/programme_repository.dart). Existing entries are never changed,
except one code fix: University of Eldoret's Forestry entry pointed at the official
Agroforestry row (1114175); it now uses the official Forestry row (1114330), which has
the same cutoffs.

Run from the project root:  python catalogue_verification/apply_extra_offerings.py
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
PY = os.path.join(ROOT, "backend", "programmes_catalog.py")
DART = os.path.join(ROOT, "flutter_app", "lib", "data", "programme_repository.dart")

# Universities that are new to the catalogue: display name, type, town.
NEW_UNIVERSITIES = {
    "AMREF INTERNATIONAL UNIVERSITY": ("Amref International University", "Private", "Nairobi"),
    "GARISSA UNIVERSITY": ("Garissa University", "Public", "Garissa"),
    "GRETSA UNIVERSITY": ("Gretsa University", "Private", "Thika"),
    "KARATINA UNIVERSITY": ("Karatina University", "Public", "Karatina"),
    "KENYA METHODIST UNIVERSITY": ("Kenya Methodist University", "Private", "Meru"),
    "KIRINYAGA UNIVERSITY": ("Kirinyaga University", "Public", "Kerugoya"),
    "LAIKIPIA UNIVERSITY": ("Laikipia University", "Public", "Nyahururu"),
    "MULTIMEDIA UNIVERSITY OF KENYA": ("Multimedia University of Kenya", "Public", "Nairobi"),
    "ST PAULS UNIVERSITY": ("St. Paul's University", "Private", "Limuru"),
    "UNIVERSITY OF EASTERN AFRICA, BARATON": ("University of Eastern Africa, Baraton", "Private", "Baraton"),
    "UNIVERSITY OF EMBU": ("University of Embu", "Public", "Embu"),
}

FORESTRY_FIX = ('"kuccpsCode": "1114175"', '"kuccpsCode": "1114330"')
FORESTRY_FIX_DART = ("kuccpsCode: '1114175'", "kuccpsCode: '1114330'")


def known_universities(py_text):
    known = {}
    for m in re.finditer(r'\{"universityName": "([^"]+)", "universityType": "([^"]+)", "location": "([^"]+)"', py_text):
        known[m.group(1)] = (m.group(1), m.group(2), m.group(3))
    return known


def offering(add, known):
    if add["knownUniversityName"]:
        name, utype, loc = known[add["knownUniversityName"]]
    else:
        name, utype, loc = NEW_UNIVERSITIES[add["officialInstitution"]]
    return {
        "universityName": name, "universityType": utype, "location": loc,
        "latestCutoff": add["latestCutoff"], "previousCutoff": add["previousCutoff"],
        "kuccpsCode": add["kuccpsCode"],
    }


def py_line(o):
    return "            " + json.dumps(o, ensure_ascii=False) + ","


def dart_block(o):
    esc = lambda s: s.replace("'", "\\'")  # noqa: E731
    return (
        "        UniversityOffering(\n"
        f"          universityName: '{esc(o['universityName'])}',\n"
        f"          universityType: '{o['universityType']}',\n"
        f"          location: '{esc(o['location'])}',\n"
        f"          latestCutoff: {o['latestCutoff']},\n"
        f"          previousCutoff: {o['previousCutoff']},\n"
        f"          kuccpsCode: '{o['kuccpsCode']}',\n"
        "        ),\n"
    )


def insert_py(text, prog_id, lines):
    start = text.index(f'"id": "{prog_id}"')
    list_start = text.index('"offeringUniversities": [', start)
    list_end = text.index("\n        ],", list_start)
    return text[:list_end] + "\n" + "\n".join(lines) + text[list_end:]


def insert_dart(text, prog_id, blocks):
    start = text.index(f"id: '{prog_id}'")
    list_start = text.index("offeringUniversities: [", start)
    list_end = text.index("      ],\n", list_start)
    return text[:list_end] + "".join(blocks) + text[list_end:]


def main():
    proposal = json.load(open(os.path.join(HERE, "extra_offerings_proposal.json"), encoding="utf-8"))
    py = open(PY, encoding="utf-8").read()
    dart = open(DART, encoding="utf-8").read()
    known = known_universities(py)

    assert py.count(FORESTRY_FIX[0]) == 1 and dart.count(FORESTRY_FIX_DART[0]) == 1
    py = py.replace(*FORESTRY_FIX)
    dart = dart.replace(*FORESTRY_FIX_DART)

    added = 0
    for prog_id, entry in proposal.items():
        if not entry["add"]:
            continue
        offers = [offering(a, known) for a in entry["add"]]
        py = insert_py(py, prog_id, [py_line(o) for o in offers])
        dart = insert_dart(dart, prog_id, [dart_block(o) for o in offers])
        added += len(offers)

    open(PY, "w", encoding="utf-8", newline="\r\n").write(py)
    open(DART, "w", encoding="utf-8", newline="\r\n").write(dart)
    print(f"added {added} university offerings to both files; Forestry code fixed")


if __name__ == "__main__":
    main()
