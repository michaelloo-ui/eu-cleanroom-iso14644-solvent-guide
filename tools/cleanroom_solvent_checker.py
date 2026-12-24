#!/usr/bin/env python3
"""Industrial Cleanroom ISO Class & Process Solvent Compatibility Checker (MIT License)."""
import argparse
import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "cleanroom_matcher_matrix.json"


def check(iso_class: str, solvent: str) -> list:
    items = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    sol_map = {"ipa": "ipa", "acetone": "acetone_mek", "di": "di_water", "dry": "dry_esd"}
    sol_key = sol_map[solvent.lower()]
    out = []
    for it in items:
        isos = [x.upper() for x in it.get("iso_classes", [])]
        if iso_class.upper() != "ALL" and iso_class.upper() not in isos:
            continue
        rating = it.get("solvent_fit", {}).get(sol_key, "verify")
        out.append({"sku": it.get("sku"), "group": it.get("group"), "iso": ", ".join(isos), "status": rating, "note": it.get("note", "")})
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Filter industrial cleanroom consumables by ISO class and solvent.")
    p.add_argument("--iso", default="ALL", help="ISO 4, ISO 5, ISO 6, ISO 7, or ALL")
    p.add_argument("--solvent", default="ipa", choices=["ipa", "acetone", "di", "dry"])
    a = p.parse_args()
    for row in check(a.iso, a.solvent):
        print(f"[{row['status'].upper():7}] {row['sku']} ({row['iso']}) - {row['note'][:90]}")
