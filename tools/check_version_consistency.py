#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Standing gate: current-version lockstep across every delivery track.

G8 guarantees MD/HTML parity WITHIN a track; the concept gate guarantees one
meaning per quantified concept ACROSS chapters. Neither checks a third failure:
the 8 delivery tracks declaring DIFFERENT current versions. This drift actually
happened — the DEBUG/formal HTML stalled at v0.12.0 and the EN tracks at v0.13.0
while the Markdown had reached v0.16.0 — and no gate caught it, because version
markers are prose, not normative clauses. Readers opening different tracks saw
different "current" versions, and a 30-round plan phase table jumped v0.5 -> v0.9.

This gate reads `schemas/version-manifest.json`, the single source of truth, and
checks:
  1. LOCKSTEP — every track's current-version markers equal canonical_version;
  2. NO-JUMP — no phase-table arrow skips more than one minor version;
  3. CONTINUITY — the canonical version-line statement lists versions in order.

A missing (gitignored) DEBUG track is SKIPPED, as in every other gate.

Usage:
  python tools/check_version_consistency.py
  python tools/check_version_consistency.py --verbose

Exit code 0 = all present tracks agree; 1 = a version marker drifted or jumped.
"""
import argparse
import json
import pathlib
import re
import sys

BASE = pathlib.Path(__file__).resolve().parent.parent
MANIFEST = BASE / "schemas" / "version-manifest.json"


def load_manifest():
    if not MANIFEST.exists():
        raise SystemExit(f"[FAIL] manifest missing: {MANIFEST}")
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args(argv if argv is not None else sys.argv[1:])

    m = load_manifest()
    canonical = m["canonical_version"]
    failures = 0
    checked = 0
    skipped = 0

    print(f"version manifest: canonical={canonical}, round={m['canonical_round']}")

    # 1) LOCKSTEP: each track's current-version markers must equal canonical.
    print("\n=== lockstep: current-version markers ===")
    for name, markers in m["current_version_markers"].items():
        p = BASE / name
        if not p.exists():
            print(f"  [SKIP] {name} not present")
            skipped += 1
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        checked += 1
        bad = []
        for marker in markers:
            # marker is a literal prefix with a version embedded; generalise the
            # version token so a stale version is detectable rather than absent.
            rx = re.escape(marker).replace(re.escape(canonical), r"v\d+\.\d+\.\d+")
            found = re.search(rx, text)
            if not found:
                bad.append(f"marker not found: {marker!r}")
            elif canonical not in found.group(0):
                bad.append(f"drifted: {found.group(0)!r} != {canonical}")
        if bad:
            for b in bad:
                print(f"  [VERSION-DRIFT] {name}: {b}")
                failures += 1
        else:
            print(f"  [OK] {name}: {len(markers)} marker(s) = {canonical}")

    # 2) NO-JUMP: forbidden version-arrow patterns anywhere in delivery tracks.
    print("\n=== no-jump: version-line arrows ===")
    for spec in m.get("forbidden_jump_patterns", []):
        rx = re.compile(spec["pattern"])
        hit = 0
        for name in m["current_version_markers"]:
            p = BASE / name
            if not p.exists():
                continue
            text = p.read_text(encoding="utf-8", errors="ignore")
            for mm in rx.finditer(text):
                line = text.count("\n", 0, mm.start()) + 1
                print(f"  [VERSION-JUMP] {name}:{line} {mm.group(0)!r}")
                print(f"      {spec['reason']}")
                hit += 1
        failures += hit
        if not hit:
            print("  no forbidden version jump found")

    # 3) CONTINUITY: the canonical version-line statement lists the sequence.
    print("\n=== continuity: version-line statement ===")
    vc = m.get("version_line_continuity", {})
    expected = vc.get("expected_sequence", [])
    marker = vc.get("statement_marker", "")
    md_tracks = [n for n in m["current_version_markers"]
                 if n.endswith(".md") and (BASE / n).exists()]
    present = md_tracks
    if len(present) < 2:
        print("  [SKIP] fewer than two Markdown tracks present")
    else:
        for name in present:
            text = (BASE / name).read_text(encoding="utf-8", errors="ignore")
            line = next((ln for ln in text.splitlines() if marker in ln), "")
            if not line:
                # A translated/stripped track may omit the process statement.
                if args.verbose:
                    print(f"  [SKIP] {name}: no version-line statement (stripped track)")
                continue
            positions = [line.find(v) for v in expected]
            hit = sum(1 for p in positions if p >= 0)
            # Distinguish a genuine version-line DECLARATION from a narrative
            # mention. Only a line enumerating most of the sequence is a
            # declaration subject to completeness/order checks. A README that
            # merely mentions "v0.5.0 etc." is prose, not a declaration —
            # failing it would be a false positive that trains users to ignore
            # this gate. The canonical DEBUG track lists all versions.
            if hit < max(2, int(len(expected) * 0.7)):
                if args.verbose:
                    print(f"  [SKIP] {name}: narrative mention "
                          f"({hit}/{len(expected)} versions), not a declaration")
                continue
            if any(p < 0 for p in positions):
                missing = [v for v, p in zip(expected, positions) if p < 0]
                print(f"  [VERSION-LINE-INCOMPLETE] {name}: missing {missing}")
                failures += 1
            elif positions != sorted(positions):
                print(f"  [VERSION-LINE-DISORDER] {name}: sequence out of order")
                failures += 1
            else:
                print(f"  [OK] {name}: {len(expected)} versions in order")

    print(f"\nversion gate: {failures} divergence(s) across {checked} tracks "
          f"({skipped} skipped)")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
