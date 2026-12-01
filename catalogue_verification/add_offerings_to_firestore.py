"""Adds the new university offerings from backend/programmes_catalog.py to the live
Firestore `programmes` documents. Append-only: universities already in a live document
are left exactly as they are, so any cutoff an admin edited in the portal is kept.
Also moves University of Eldoret's Forestry entry from the Agroforestry code (1114175)
to the Forestry code (1114330); its cutoffs are untouched.

    python catalogue_verification/add_offerings_to_firestore.py          # dry run
    python catalogue_verification/add_offerings_to_firestore.py --apply  # write
"""
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BACKEND = os.path.join(ROOT, "backend")
sys.path.insert(0, BACKEND)
os.chdir(BACKEND)

from dotenv import load_dotenv  # noqa: E402

load_dotenv(os.path.join(BACKEND, ".env"))
from firebase_setup import get_db, init_firebase  # noqa: E402
from programmes_catalog import PROGRAMMES  # noqa: E402

OLD_FORESTRY, NEW_FORESTRY = "1114175", "1114330"


def main(apply: bool) -> None:
    init_firebase()
    db = get_db()
    docs_changed = entries_added = 0
    for p in PROGRAMMES:
        ref = db.collection("programmes").document(p["id"])
        snap = ref.get()
        if not snap.exists:
            print(f"skip (no Firestore doc; it is created from the file on next start): {p['id']}")
            continue
        live = [dict(u) for u in (snap.to_dict().get("offeringUniversities") or [])]
        fixed = False
        for u in live:
            if str(u.get("kuccpsCode")) == OLD_FORESTRY:
                u["kuccpsCode"] = NEW_FORESTRY
                fixed = True
        live_codes = {str(u.get("kuccpsCode")) for u in live}
        live_names = {u.get("universityName") for u in live}
        new = [u for u in p["offeringUniversities"]
               if str(u["kuccpsCode"]) not in live_codes and u["universityName"] not in live_names]
        if not new and not fixed:
            continue
        docs_changed += 1
        entries_added += len(new)
        print(f"{'UPDATING' if apply else 'would update'}: {p['title']}  ({len(live)} -> {len(live) + len(new)})")
        if fixed:
            print(f"    Forestry code {OLD_FORESTRY} -> {NEW_FORESTRY}")
        for u in new:
            print(f"    + {u['universityName']}  {u['latestCutoff']}/{u['previousCutoff']}  code {u['kuccpsCode']}")
        if apply:
            ref.update({"offeringUniversities": live + new})
    print(f"\n{docs_changed} document(s), {entries_added} new offering(s) {'written' if apply else 'to add'}.")
    if not apply and docs_changed:
        print("Dry run only - re-run with --apply to write.")


if __name__ == "__main__":
    main("--apply" in sys.argv)
