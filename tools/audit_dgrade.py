#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""D-grade reference audit (9.2b follow-up).

v0.15 added 9.2b, which assigns a D grade by three questions about the SHAPE OF
THE CONSEQUENCE (seconds-level rollback / bounded blast radius / no trust-boundary
crossing). Chapter 3, written seventeen rounds earlier, assigns a D grade by the
TYPE OF CONTENT (type system = D0, business code = D2, comments = D3). These are
two different axes. A naive "recompute all D references" would either rewrite
history or silently conflate the axes.

This tool does not edit anything. It classifies every D0-D3 mention in the DEBUG
Markdown into structural buckets and emits the small set of ACTIVE verdict lines
that a human should check against 9.2b. It also reports the axis split, so the
claim "the two definitions coexist" is measured rather than asserted.

Usage:
  python tools/audit_dgrade.py
  python tools/audit_dgrade.py --json
Exit code 0 always (this is an audit, not a gate); nonzero only on I/O error.
"""
import argparse
import collections
import json
import pathlib
import re
import sys

BASE = pathlib.Path(__file__).resolve().parent.parent
DOC = BASE / "ANE规范-AI原生软件生命体工程范式-DEBUG开发版.md"
D_RE = re.compile(r"\bD[0-3]\b")
# A line that actively assigns a grade to an operation/change carries a verdict
# verb. Structural mentions (headings, schema enum values, TOC, chapter labels)
# are deliberately excluded — they are references, not verdicts.
VERDICT_RE = re.compile(r"判为|定为|属于|视为|分级|越权|按.{0,4}级|级(别)?(处置|授权|审批)|按 D[0-3]|升级到|降级到")
EXCLUDE_RE = re.compile(
    r"^\s*\|"                       # table row (Chapter 3 taxonomy / primitive table)
    r"|^\s*#{1,3}\s"                # heading
    r"|^\s*-?\s*\["                 # TOC link
    r'|"D[0-3]"'                    # schema enum literal
    r"|forbidden_scopes|target_scope|scope\W|priority"
    r"|第.{1,3}轮审计|本轮|版本新增"
)


def classify(lines):
    buckets = collections.Counter()
    active = []
    for i, line in enumerate(lines, 1):
        if not D_RE.search(line):
            continue
        if EXCLUDE_RE.search(line):
            buckets["structural"] += 1
        elif VERDICT_RE.search(line):
            buckets["active_verdict"] += 1
            active.append({"line": i, "text": line.strip()[:160]})
        else:
            buckets["narrative"] += 1
    return buckets, active


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv if argv is not None else sys.argv[1:])

    if not DOC.exists():
        print("[SKIP] DEBUG track not present (CI clone)")
        return 0
    lines = DOC.read_text(encoding="utf-8").splitlines()
    buckets, active = classify(lines)

    if args.json:
        print(json.dumps({"buckets": dict(buckets), "active": active},
                         ensure_ascii=False, indent=2))
        return 0

    print(f"D-grade reference audit: {sum(buckets.values())} mentions")
    for k in ("structural", "narrative", "active_verdict"):
        print(f"  {k:16s} {buckets[k]}")
    print(f"\nactive verdict lines to check against 9.2b: {len(active)}")
    for item in active:
        print(f"  L{item['line']}: {item['text']}")
    print("\nNote: Chapter 3 grades by CONTENT TYPE; 9.2b grades by CONSEQUENCE SHAPE.")
    print("These are two axes; structural references are intentionally not recomputed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
