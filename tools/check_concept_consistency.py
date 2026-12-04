#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cross-chapter concept consistency gate.

G8 (check_dual_format.py) guarantees that a clause written in Markdown also
exists in the HTML of the SAME track. It cannot see a different problem: the
same quantified concept acquiring two meanings in two chapters or languages.
The classic case is the cost per decision — if one chapter counts all landed
decisions (including cache hits and locally decided ones) while another counts
only Main-Brain calls, both numbers are internally consistent and jointly
meaningless.

This gate reads `schemas/concept-consistency.json`. Each concept carries one
canonical definition and a list of forbidden narrowings. The gate:

  1. scans every available track (DEBUG MD/HTML, formal MD/HTML, EN MD/HTML,
     plus both READMEs) for each forbidden pattern; a hit fails the gate;
  2. requires the canonical definition to be present on the tracks where the
     concept's glossary row lives, so a deleted definition cannot make the
     gate vacuously green.

A missing DEBUG track is a normal state in a CI clone (it is gitignored) and is
skipped, exactly as in the other gates.

Usage:
  python tools/check_concept_consistency.py
  python tools/check_concept_consistency.py --verbose

Exit code 0 = no forbidden variant and every canonical definition present.
Exit code 1 = a concept drifted or lost its definition.
"""
import argparse
import json
import pathlib
import re
import sys

BASE = pathlib.Path(__file__).resolve().parent.parent
REGISTER = BASE / "schemas" / "concept-consistency.json"

TRACKS = [
    "ANE规范-AI原生软件生命体工程范式-DEBUG开发版.md",
    "ANE规范-AI原生软件生命体工程范式-DEBUG开发版.html",
    "ANE规范-AI原生软件生命体工程范式.md",
    "ANE规范-AI原生软件生命体工程范式.html",
    "ANE-Specification-AI-Native-Engineering-Paradigm.md",
    "ANE-Specification-AI-Native-Engineering-Paradigm.html",
    "README.md",
    "README_EN.md",
]

# Canonical definitions live in the Markdown glossary, not in the hand-designed
# HTML (which has no glossary section) or the READMEs. So the "definition must
# survive" check is limited to the MD tracks that carry the glossary. Forbidden
# variants, by contrast, are scanned across ALL tracks. Requiring a canonical
# string in the HTML would be a false requirement the tree can never satisfy.
CANONICAL_REQUIRED_TRACKS = [
    "ANE规范-AI原生软件生命体工程范式-DEBUG开发版.md",
    "ANE规范-AI原生软件生命体工程范式.md",
    "ANE-Specification-AI-Native-Engineering-Paradigm.md",
]


def load_register():
    if not REGISTER.exists():
        raise SystemExit(f"[FAIL] register missing: {REGISTER}")
    return json.loads(REGISTER.read_text(encoding="utf-8"))


def scan(text, patterns):
    """Return [(line_no, matched_text, reason)] for forbidden patterns."""
    hits = []
    for spec in patterns:
        pattern = spec["pattern"]
        reason = spec.get("reason", "")
        rx = re.compile(pattern, re.I)
        for m in rx.finditer(text):
            line_no = text.count("\n", 0, m.start()) + 1
            hits.append((line_no, m.group(0)[:70], reason))
    return hits


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args(argv if argv is not None else sys.argv[1:])

    reg = load_register()
    texts = {}
    for name in TRACKS:
        p = BASE / name
        if p.exists():
            texts[name] = p.read_text(encoding="utf-8")

    failures = 0
    print(f"concept register: version {reg.get('version')}, {len(reg['concepts'])} concepts")
    for concept in reg["concepts"]:
        cid = concept["id"]
        print(f"\n=== {cid} ({concept['term']} / {concept['term_en']}) ===")
        # 1) forbidden variants across all tracks
        hits = []
        for name, text in texts.items():
            for line_no, matched, reason in scan(text, concept.get("forbidden", [])):
                hits.append((name, line_no, matched, reason))
        if hits:
            for name, line_no, matched, reason in hits:
                print(f"  [CONCEPT-DRIFT] {name}:{line_no} -> {matched!r}")
                print(f"      {reason}")
            failures += len(hits)
        else:
            print("  no forbidden variant found")
        # 2) the canonical scope marker must survive in the glossary track.
        # Matching the concept term alone would be too weak: the term can stay
        # while its denominator clause is deleted, which is exactly the drift
        # this gate exists to prevent. Each concept declares a short canonical
        # key (the disambiguating phrase) in the register.
        keys = [concept.get("canonical_key", ""), concept.get("canonical_key_en", "")]
        keys = [k for k in keys if k and len(k) >= 5]
        if not keys:
            print("  [CONCEPT-NOKEY] register entry has no canonical_key")
            failures += 1
            continue
        # The DEBUG track is gitignored: a CI clone legitimately lacks it. A
        # missing track is SKIPPED (as in every other gate), not treated as a
        # deleted definition — otherwise CI would fail on the honest absence
        # of a file it was never given.
        present_tracks = [n for n in CANONICAL_REQUIRED_TRACKS if n in texts]
        if len(present_tracks) < 2:
            print("  [SKIP] fewer than two glossary tracks present; canonical check skipped")
            continue
        missing = [n for n in present_tracks
                   if not any(k in texts[n] for k in keys)]
        if missing:
            for name in missing:
                print(f"  [CONCEPT-UNDEFINED] {name}: canonical key "
                      f"({'/'.join(keys)}) not found")
            failures += len(missing)
        elif args.verbose:
            print("  canonical definition present on required tracks")

    print(f"\nconcept gate: {failures} divergence(s)")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
