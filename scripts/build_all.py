#!/usr/bin/env python3
"""
Deterministic one-command build & verification orchestrator for Decision Prism.

Usage:
  python3 scripts/build_all.py           # Offline deterministic rebuild + validate
  python3 scripts/build_all.py --fetch   # Refresh live upstream snapshots first, then rebuild + validate
"""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"


def run_step(label: str, script_name: str):
    print(f"\n=== {label} ({script_name}) ===")
    res = subprocess.run([sys.executable, str(SCRIPTS / script_name)], cwd=str(ROOT))
    if res.returncode != 0:
        sys.exit(res.returncode)


def main():
    parser = argparse.ArgumentParser(description="Rebuild and validate all Decision Prism artifacts.")
    parser.add_argument("--fetch", action="store_true", help="Fetch live upstream snapshots before rebuilding.")
    args = parser.parse_args()

    if args.fetch:
        run_step("1/5 Fetch live upstream snapshots", "fetch_upstream.py")
    run_step("Build canonical dataset (prism_data.json)", "build_data.py")
    run_step("Build bilingual Excel workbooks (EN & ZH)", "build_excel.py")
    run_step("Build standalone SVG visual plates", "build_svgs.py")
    run_step("Run full repository integrity validator", "validate.py")
    print("\nDecision Prism build & validation succeeded.")


if __name__ == "__main__":
    main()
