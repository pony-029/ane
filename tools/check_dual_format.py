#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ANE G8 gate: clause-level MD/HTML consistency check (zero dependency).

The two formats are hand-maintained in the DEBUG tracks, so the same clause can
drift (this actually happened in v0.8.0: HTML said "three sentences" while MD
said "three-sentence rule"). This gate extracts every normative clause from both
formats, normalizes markup away, and compares clause-by-clause with fuzzy
matching. Any missing or materially divergent clause fails the gate.

It also compares FIELD-DEFINITION table rows by field name. Clause comparison
alone has a real blind spot: a protocol field row is not a clause, so a field
added to MD and forgotten in HTML passes silently — exactly what happened in
v0.13.0 with `candidate_hints` and `bundle_hint`. Field names must therefore
match across tracks, independently of clause matching.

A third dimension compares STRUCTURE: every `###` section heading in the
Markdown source must appear somewhere in the HTML body. Clause comparison
cannot see this either, because a section made only of prose and a diagram
carries no normative marker — §21.4 (熔断演练) was missing from all three HTML
tracks for exactly that reason. Comparing headings naively fails on a document
this size (the HTML uses identical wording for only part of its headings), so
the check is a ratchet: `schemas/structure-baseline.json` registers the gaps
that already exist, a NEW gap fails the gate, and a registered gap that has
been fixed must be removed from the register (a register that never shrinks is
not a register, it is a permission).

Usage:
  python tools/check_dual_format.py                 # check all configured pairs
  python tools/check_dual_format.py --verbose       # also print matched clauses
  python tools/check_dual_format.py --md A.md --html A.html
  python tools/check_dual_format.py --write-baseline  # regenerate the register

Exit code 0 = all clauses aligned, 1 = divergence found.
"""
import argparse
import difflib
import html
import json
import pathlib
import re
import sys

BASE = pathlib.Path(__file__).resolve().parent.parent
STRUCTURE_BASELINE = BASE / "schemas" / "structure-baseline.json"
PAIRS = [
    # DEBUG pair is gitignored: skipped locally-day-one but graceful in CI clone.
    ("ANE规范-AI原生软件生命体工程范式-DEBUG开发版.md",
     "ANE规范-AI原生软件生命体工程范式-DEBUG开发版.html"),
    # Chinese formal pair IS tracked — the meaningful CI gate.
    ("ANE规范-AI原生软件生命体工程范式.md",
     "ANE规范-AI原生软件生命体工程范式.html"),
    ("ANE-Specification-AI-Native-Engineering-Paradigm.md",
     "ANE-Specification-AI-Native-Engineering-Paradigm.html"),
]
LEVELS = r"【(?:必须|应当|可选|禁止|MUST|SHOULD|MAY)】|\b(?:MUST|SHOULD|MAY|MUST\s+NOT)\b"
MENTION_RE = re.compile(r"【(?:必须|应当|可选|禁止)】\s*[/*、,，]|\b(?:MUST|SHOULD|MAY)\s*/")
THRESHOLD = 0.72
# A heading counts as reworded, not missing, above this similarity to some <h3>.
REWORDED_THRESHOLD = 0.75

TAG_RE = re.compile(r"<[^>]+>")

# Field-definition rows: backticked identifier in column 1, JSON type in column 2.
_FIELD_TYPES = (r"object|string|integer|boolean|array|number|digest|enum"
                r"|对象|字符串|整数|布尔|数组|摘要|枚举|数字")
FIELD_ROW_MD_RE = re.compile(r"^\s*\|\s*`([^`]+)`\s*\|\s*(" + _FIELD_TYPES + r")\s*\|", re.M)
FIELD_ROW_HTML_RE = re.compile(
    r"<td>\s*<code>([^<]+)</code>\s*</td>\s*<td>\s*(" + _FIELD_TYPES + r")\s*</td>")


def extract_field_names(text, is_html):
    """Return the set of (field name, declared type) pairs in field tables."""
    rows = (FIELD_ROW_HTML_RE.findall(html.unescape(text)) if is_html
            else FIELD_ROW_MD_RE.findall(text))
    return {(name.strip(), typ.strip()) for name, typ in rows}
MD_MARK_RE = re.compile(r"[*_`>|#]+")
SPACE_RE = re.compile(r"\s+")
PUNCT_RE = re.compile(r"[：:，,；;。.、\"'“”‘’（）()]")


def normalize(raw):
    """Strip format markup and unify punctuation so wording can be compared."""
    s = html.unescape(raw)
    s = TAG_RE.sub(" ", s)
    s = MD_MARK_RE.sub(" ", s)
    s = PUNCT_RE.sub(" ", s)
    s = SPACE_RE.sub(" ", s).strip()
    return s


def atomize(norm):
    """Split one normalized block into one clause per normative marker.

    HTML callouts often bundle several MUSTs in one <div> while MD keeps them
    on separate lines; atomizing both sides makes the comparison like-for-like.
    """
    if MENTION_RE.search(norm):
        return []
    parts = re.split(r"(?=" + LEVELS + r")", norm)
    return [p.strip() for p in parts if re.search(LEVELS, p) and len(p.strip()) >= 4]


def body_only_md(text):
    """Keep normative body only; appendices are process/meta layers."""
    i = text.find("## 附录 A")
    return text if i < 0 else text[:i]


def body_only_html(text):
    i = text.find("APPENDIX A")
    if i < 0:
        return text
    j = text.rfind("<", 0, i)
    return text[:j] if j >= 0 else text[:i]


def extract_md(text):
    """One clause per line (MD normative statements are line-oriented)."""
    out = []
    for line in body_only_md(text).splitlines():
        if re.search(LEVELS, line):
            out.extend(atomize(normalize(line)))
    return out


def extract_html(text):
    """One clause per HTML block element, then normalize and atomize."""
    chunks = re.split(r"</(?:tr|div|p|li|h[1-6]|pre)>|<br\s*/?>", body_only_html(text))
    out = []
    for chunk in chunks:
        if re.search(LEVELS, chunk):
            out.extend(atomize(normalize(chunk)))
    return out


def compare(md_items, html_items):
    """Return (matched pairs, md-only, html-only) using greedy best match."""
    pool = list(html_items)
    pairs, md_only = [], []
    for item in md_items:
        if not pool:
            md_only.append(item)
            continue
        scores = [difflib.SequenceMatcher(None, item, c, autojunk=False).ratio() for c in pool]
        idx = max(range(len(pool)), key=lambda i: scores[i])
        if scores[idx] >= THRESHOLD:
            pairs.append((item, pool.pop(idx), scores[idx]))
        else:
            md_only.append(item)
    return pairs, md_only, pool


# Key for structural comparison: markup, numbering, punctuation and case all go.
# Chinese keeps its characters, so "9.2b 分级授权" -> "分级授权".
STRUCT_KEEP_RE = re.compile(r"[^0-9a-z\u4e00-\u9fff]+")
SECTION_NUM_RE = re.compile(r"^\d+(?:\.\d+)?[a-z]?[\s.．、]+")


def structure_key(raw):
    """Normalise a heading or a body into a comparison key."""
    s = html.unescape(raw)
    s = TAG_RE.sub("", s)
    s = SECTION_NUM_RE.sub("", s.strip())
    return STRUCT_KEEP_RE.sub("", s.lower())


def md_section_titles(text):
    """Return the raw `###` headings of the Markdown body."""
    return [m.group(1).strip()
            for m in re.finditer(r"^### (.+)$", body_only_md(text), re.M)]


def missing_sections(md_text, html_text):
    """Sections whose heading text does not appear anywhere in the HTML body.

    Presence is checked over the whole body rather than over `<h3>` alone: the
    hand-designed HTML renders several sections as `<h4>` or converts them into
    diagrams, and a criterion that demanded an `<h3>` would report formatting as
    a missing section. A heading that was reworded rather than dropped is
    accepted when it stays close to some `<h3>` title, so the register records
    absent sections instead of translation drift. What it does catch is a
    section that never made it across in any form.
    """
    html_body = body_only_html(html_text)
    body_key = structure_key(html_body)
    h3_keys = [structure_key(m.group(1))
               for m in re.finditer(r"<h3[^>]*>(.*?)</h3>", html_body, re.S)]
    out = []
    for title in md_section_titles(md_text):
        key = structure_key(title)
        if len(key) < 3 or key in body_key:
            continue
        best = max((difflib.SequenceMatcher(None, key, h, autojunk=False).ratio()
                    for h in h3_keys), default=0.0)
        if best < REWORDED_THRESHOLD:
            out.append(title)
    return out


def load_structure_baseline():
    if not STRUCTURE_BASELINE.exists():
        return {"version": "1.0", "pairs": {}}
    return json.loads(STRUCTURE_BASELINE.read_text(encoding="utf-8"))


def _round_index(tag):
    """Map a round label like 'v0.17.0' to an integer index (17) for comparison.

    Returns None for an unparseable label so the caller can skip rather than
    invent a comparison. Only the minor number matters: the ledger is keyed by
    editorial rounds (v0.N.0), not patch releases.
    """
    m = re.fullmatch(r"v(\d+)\.(\d+)\.(\d+)", str(tag))
    if not m:
        return None
    return int(m.group(1)) * 10000 + int(m.group(2))


def check_clearing_discipline(registry):
    """Emit a NON-FAILING warning when the clearing ledger has gone idle.

    Suggestion ②(v0.17.0): the `cleared` ledger prevents an undocumented
    deletion, but nothing made a *stalled* practice observable. If no gap has
    been settled for `warn_after_idle_rounds` consecutive editorial rounds,
    print `[CLEARING-IDLE-WARN]` so a reviewer must explain the idleness — but
    do NOT increment failures: a warning that blocks CI would be switched off,
    and an idle ledger is a discipline question, not a correctness defect.
    Returns the number of warnings (always 0 failures).
    """
    policy = (registry or {}).get("policy", {}) or {}
    current = policy.get("current_round")
    threshold = policy.get("warn_after_idle_rounds")
    if not current or not isinstance(threshold, int):
        return 0
    cur_idx = _round_index(current)
    if cur_idx is None:
        return 0
    rounds = set()
    for entries in (registry or {}).get("cleared", {}).values():
        if not isinstance(entries, list):
            continue
        for e in entries:
            if isinstance(e, dict):
                idx = _round_index(e.get("round"))
                if idx is not None:
                    rounds.add(idx)
    if not rounds:
        # No settlement ever recorded — that is a real gap, warn once.
        print(f"\n[CLEARING-IDLE-WARN] no cleared entry recorded at any round; "
              f"current={current} (non-blocking warning)")
        return 1
    last = max(rounds)
    # Round distance: index = major*10000 + minor, so v0.16.0 -> v0.17.0 is 1.
    idle = cur_idx - last
    if idle >= threshold:
        print(f"\n[CLEARING-IDLE-WARN] ledger idle for {idle} round(s) "
              f"(last settlement behind current {current}); "
              f"review or record a reason (non-blocking warning)")
        return 1
    return 0


def write_structure_baseline(registry):
    registry["pairs"] = {k: sorted(v) for k, v in sorted(registry["pairs"].items())}
    STRUCTURE_BASELINE.write_text(
        json.dumps(registry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    total = sum(len(v) for v in registry["pairs"].values())
    print(f"\nstructure baseline written: {len(registry['pairs'])} pairs, {total} registered gaps")


def check_pair(md_path, html_path, verbose, registry=None):
    mdp, htmlp = pathlib.Path(md_path), pathlib.Path(html_path)
    if not mdp.exists() or not htmlp.exists():
        missing = mdp.name if not mdp.exists() else htmlp.name
        print(f"\n=== {pathlib.Path(md_path).name} ===\n  [SKIP] {missing} not present (untracked debug track)")
        return 0, 0
    md_text = mdp.read_text(encoding="utf-8")
    html_text = htmlp.read_text(encoding="utf-8")
    md_items = extract_md(md_text)
    html_items = extract_html(html_text)
    pairs, md_only, html_only = compare(md_items, html_items)
    md_fields = extract_field_names(md_text, False)
    html_fields = extract_field_names(html_text, True)
    f_md_only = sorted(md_fields - html_fields)
    f_html_only = sorted(html_fields - md_fields)
    name = pathlib.Path(md_path).name
    print(f"\n=== {name} ===")
    print(f"  MD clauses: {len(md_items)}  HTML clauses: {len(html_items)}  "
          f"aligned: {len(pairs)}  MD-only: {len(md_only)}  HTML-only: {len(html_only)}")
    print(f"  field rows: MD {len(md_fields)}  HTML {len(html_fields)}  "
          f"MD-only: {len(f_md_only)}  HTML-only: {len(f_html_only)}")
    if verbose:
        for a, b, score in pairs:
            print(f"  [OK {score:.2f}] {a[:90]}")
    for item in md_only:
        print(f"  [MD-ONLY] {item[:140]}")
    for item in html_only:
        print(f"  [HTML-ONLY] {item[:140]}")
    for field, typ in f_md_only:
        print(f"  [FIELD-MD-ONLY] {field} ({typ})")
    for field, typ in f_html_only:
        print(f"  [FIELD-HTML-ONLY] {field} ({typ})")

    # ---- markup leak ----
    # The section converter refuses to guess, but an unsupported Markdown
    # construct used to fall through as a paragraph and ship as literal "####".
    # That is invisible to clause comparison (no normative marker), so the raw
    # Markdown syntax is checked directly.
    leaks = [m.group(0).lstrip(">").strip()[:60]
             for m in re.finditer(r"(?m)(?:^|>)[ \t]*#{2,6}[ \t]", body_only_html(html_text))]
    for leak in leaks:
        print(f"  [MARKUP-LEAK] {leak}")

    # ---- structure ratchet ----
    # A gap is either still open (pairs), or deliberately settled with a recorded
    # reason (cleared). Settling must never be an unmarked deletion: `cleared`
    # entries carry method/restored|equivalent, a non-trivial reason and the round
    # that settled them, so a register cannot silently shrink to look clean.
    gaps = missing_sections(md_text, html_text)
    registered = list((registry or {}).get("pairs", {}).get(name, []))
    cleared_entries = list((registry or {}).get("cleared", {}).get(name, []))
    cleared_titles = {e.get("title") for e in cleared_entries if isinstance(e, dict)}
    new_gaps = [g for g in gaps if g not in registered and g not in cleared_titles]
    stale = [g for g in registered if g not in gaps]
    print(f"  sections: {len(md_section_titles(md_text))} in MD, "
          f"{len(gaps)} absent from HTML, {len(registered)} registered, "
          f"{len(cleared_entries)} settled")
    for title in new_gaps:
        print(f"  [SECTION-GAP] {title}")
    for title in stale:
        print(f"  [SECTION-STALE] {title} (present again — move it from pairs to cleared)")
    # Clearing ledger integrity: a gap may only leave `pairs` by entering
    # `cleared` with an auditable reason. Empty/undocumented settlement is a
    # false clean state and fails the same way as a fresh gap.
    invalid = []
    for e in cleared_entries:
        why = []
        if not isinstance(e, dict):
            why.append("not an object")
        else:
            if e.get("method") not in ("restored", "equivalent"):
                why.append("method")
            if not isinstance(e.get("reason"), str) or len(e["reason"].strip()) < 12:
                why.append("reason")
            if not e.get("round"):
                why.append("round")
        if why:
            invalid.append((e, why))
    for e, why in invalid:
        print(f"  [CLEARING-INVALID] {str(e)[:60]} -> missing {','.join(why)}")
    return (len(md_only) + len(html_only) + len(f_md_only) + len(f_html_only)
            + len(new_gaps) + len(stale) + len(leaks) + len(invalid)), len(new_gaps)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--md")
    ap.add_argument("--html")
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--write-baseline", action="store_true",
                    help="regenerate the structural-debt register from the current tree")
    args = ap.parse_args()
    if args.md or args.html:
        if not (args.md and args.html):
            ap.error("--md and --html must be given together")
        pairs = [(args.md, args.html)]
    else:
        pairs = [(str(BASE / m), str(BASE / h)) for m, h in PAIRS]

    registry = load_structure_baseline()

    if args.write_baseline:
        for m, h in pairs:
            mdp, htmlp = pathlib.Path(m), pathlib.Path(h)
            if not mdp.exists() or not htmlp.exists():
                continue
            registry["pairs"][mdp.name] = missing_sections(
                mdp.read_text(encoding="utf-8"), htmlp.read_text(encoding="utf-8"))
        write_structure_baseline(registry)
        return 0

    failures = 0
    gaps = 0
    for m, h in pairs:
        f, g = check_pair(m, h, args.verbose, registry)
        failures += f
        gaps += g
    # Discipline warning (non-blocking): an idle clearing ledger must be
    # explainable, but it never turns the gate red.
    check_clearing_discipline(registry)
    print(f"\nG8 gate: {failures} divergent clauses, {gaps} new structural gaps")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
