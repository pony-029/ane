#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Run ANE negative fixtures in disposable sandboxes.

The real working tree is never mutated: each case gets a fresh temporary copy
of the tracked documents, schemas and gate tools, and the gate subprocess
resolves its own BASE from that copy.

Usage:
  python tests/run_self_test.py
  python tests/run_self_test.py --only digest_tamper,undefined_pascal_token
  python tests/run_self_test.py --json
"""
import argparse
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
from fixtures import CASES, SELF_CERT_CASES, GATE_COMMANDS  # noqa: E402

COPY_SUFFIXES = {".md", ".html", ".json"}
COPY_DIRS = ("tools", "schemas", "tests")


def build_sandbox(sandbox):
    for directory in COPY_DIRS:
        shutil.copytree(REPO / directory, sandbox / directory)
    for item in REPO.iterdir():
        if item.is_file() and item.suffix in COPY_SUFFIXES:
            shutil.copy2(item, sandbox / item.name)


def run_gate_in_sandbox(sandbox, gate):
    parts = list(GATE_COMMANDS[gate])
    relative = parts.pop(0)
    # Gate tools live in tools/; composite flow tests live in tests/.
    script = (sandbox / relative[3:]) if relative.startswith("../") \
        else (sandbox / "tools" / relative)
    cmd = [sys.executable, str(script)] + parts
    proc = subprocess.run(cmd, cwd=sandbox, capture_output=True, text=True)
    return {"gate": gate, "rc": proc.returncode,
            "stdout": proc.stdout, "stderr": proc.stderr}


def run_case(case):
    sandbox = pathlib.Path(tempfile.mkdtemp(prefix="ane-selftest-"))
    try:
        build_sandbox(sandbox)
        case["mutate"](sandbox)
        gates = case["gate"] if isinstance(case["gate"], list) else [case["gate"]]
        results = []
        passed = True
        for gate in gates:
            res = run_gate_in_sandbox(sandbox, gate)
            evidence = case.get("evidence")
            if isinstance(evidence, dict):
                evidence = evidence.get(gate)
            evidence_ok = (evidence in res["stdout"]) if evidence else True
            rc_ok = res["rc"] == case["expect"]
            ok = rc_ok and evidence_ok
            passed = passed and ok
            results.append({
                "gate": gate, "rc": res["rc"], "expected_rc": case["expect"],
                "evidence": evidence, "evidence_found": evidence_ok, "ok": ok,
                "tail": "\n".join(res["stdout"].strip().splitlines()[-4:]),
                "stderr": res["stderr"][-300:],
            })
        return {"id": case["id"], "description": case["description"],
                "passed": passed, "results": results}
    except Exception as exc:
        return {"id": case["id"], "description": case["description"],
                "passed": False, "error": f"{type(exc).__name__}: {exc}",
                "results": []}
    finally:
        shutil.rmtree(sandbox, ignore_errors=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", action="store_true", help="emit JSON summary")
    ap.add_argument("--only", help="comma-separated case ids")
    ap.add_argument("--no-self-cert", action="store_true",
                    help="skip the positive self-certification controls")
    args = ap.parse_args(argv)

    all_cases = CASES + SELF_CERT_CASES
    if args.only:
        wanted = {x.strip() for x in args.only.split(",") if x.strip()}
        unknown = wanted - {c["id"] for c in all_cases}
        if unknown:
            ap.error("unknown case(s): " + ", ".join(sorted(unknown)))
        selected = [c for c in all_cases if c["id"] in wanted]
        selfcert = []
    else:
        selected = list(CASES)
        selfcert = [] if args.no_self_cert else list(SELF_CERT_CASES)

    neg_results = [run_case(c) for c in selected]
    cert_results = [run_case(c) for c in selfcert]
    results = neg_results + cert_results
    passed = sum(1 for r in results if r["passed"])

    # Meta-gate: every standing gate must have at least one positive control,
    # otherwise a gate could silently false-red and no test would notice.
    coverage = {}
    for c in SELF_CERT_CASES:
        for gate in (c["gate"] if isinstance(c["gate"], list) else [c["gate"]]):
            coverage.setdefault(gate, 0)
            coverage[gate] += 1
    standing = {g for g in GATE_COMMANDS if g != "evidence_flow"}
    uncovered = sorted(standing - set(coverage))
    coverage_ok = not uncovered

    if args.json:
        print(json.dumps({"passed": passed, "total": len(results),
                          "negative": sum(1 for r in neg_results if r["passed"]),
                          "negative_total": len(neg_results),
                          "self_cert": sum(1 for r in cert_results if r["passed"]),
                          "self_cert_total": len(cert_results),
                          "self_cert_coverage": coverage,
                          "uncovered_gates": uncovered,
                          "cases": results}, ensure_ascii=False, indent=2))
    else:
        for r in neg_results:
            status = "PASS" if r["passed"] else "FAIL"
            print(f"[{status}] {r['id']} — {r['description']}")
            if r.get("error"):
                print("   ERROR:", r["error"])
            for g in r["results"]:
                print(f"   {g['gate']}: rc={g['rc']} (expect {g['expected_rc']}), "
                      f"evidence={g['evidence']!r} found={g['evidence_found']}")
                if not g["ok"]:
                    print("   tail:", g["tail"].replace("\n", " | ")[:300])
        print(f"\nANE self-test: {sum(1 for r in neg_results if r['passed'])}/"
              f"{len(neg_results)} negative cases behaved as expected")
        if cert_results:
            print("\n-- positive self-certification controls (gate must stay GREEN) --")
            for r in cert_results:
                status = "PASS" if r["passed"] else "FAIL"
                print(f"[{status}] {r['id']} — {r['description']}")
                if r.get("error"):
                    print("   ERROR:", r["error"])
                for g in r["results"]:
                    print(f"   {g['gate']}: rc={g['rc']} (expect {g['expected_rc']}), "
                          f"evidence={g['evidence']!r} found={g['evidence_found']}")
                    if not g["ok"]:
                        print("   tail:", g["tail"].replace("\n", " | ")[:300])
            print(f"ANE self-cert: {sum(1 for r in cert_results if r['passed'])}/"
                  f"{len(cert_results)} gates stayed green on legitimate states")
            print("self-cert coverage: " + ", ".join(f"{k}={v}" for k, v in sorted(coverage.items())))
            if not coverage_ok:
                print("[SELF-CERT-COVERAGE] gates without a positive control: " +
                      ", ".join(uncovered))
    return 0 if passed == len(results) and coverage_ok else 1


if __name__ == "__main__":
    sys.exit(main())
