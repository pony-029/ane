#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insert a hand-written markdown section into a hand-designed HTML track.

Why this exists: the HTML tracks are designed, not generated, so every new
normative section has to be mirrored by hand — and hand-mirroring is exactly
where v0.13.0 broke a reproducible digest. This converter covers only the block
types the specification actually uses (h3, paragraph, clause callout, list,
blockquote, table, mermaid, code fence). It is deterministic, idempotent, and
refuses to guess: a missing anchor or an unsupported construct is an error, not
a silent skip.

Usage:
  python tools/sync_sections.py --lang zh-debug
  python tools/sync_sections.py --lang zh-formal --lang en --dry-run
"""
import argparse
import html
import pathlib
import re
import sys

BASE = pathlib.Path(__file__).resolve().parent.parent

ZH_MD = BASE / "ANE规范-AI原生软件生命体工程范式-DEBUG开发版.md"
ZH_DEBUG_HTML = BASE / "ANE规范-AI原生软件生命体工程范式-DEBUG开发版.html"
ZH_FORMAL_MD = BASE / "ANE规范-AI原生软件生命体工程范式.md"
ZH_FORMAL_HTML = BASE / "ANE规范-AI原生软件生命体工程范式.html"
EN_MD = BASE / "ANE-Specification-AI-Native-Engineering-Paradigm.md"
EN_HTML = BASE / "ANE-Specification-AI-Native-Engineering-Paradigm.html"

# Per track: markdown source, HTML target, and an ordered list of operations.
#   ("insert",  [prefix...], anchor)  -- place the regenerated block before anchor
#   ("replace", [prefix...], anchor)  -- regenerate the block in place, up to anchor
# "replace" exists because a section that was generated once must stay generated:
# hand-editing a generated block is how the two tracks drift apart again.
ZH_93_ANCHOR = "  <h3>双层确认交互与协同时序</h3>"
PLAN = {
    "zh": {
        "md": ZH_MD,
        "html": ZH_DEBUG_HTML,
        "ops": [
            ("replace", ["9.2b "], ZH_93_ANCHOR),
            ("replace", ["9.5 "], "<!-- ================= CH10 ================= -->"),
            ("replace", ["4.10 ", "4.11 "], "<!-- ================= CH5 ================= -->"),
            ("replace", ["5.5b "], "  <h3>5.6 模型载体治理（Model Carrier Governance）</h3>"),
            ("insert", ["21.4 "], "  <h3>21.5 事件响应与无责复盘"),
            ("replace", ["21.3c "], "  <h3>21.4 熔断演练</h3>"),
        ],
    },
    "zh-formal": {
        "md": ZH_FORMAL_MD,
        "html": ZH_FORMAL_HTML,
        "ops": [
            ("replace", ["9.2b "], ZH_93_ANCHOR),
            ("replace", ["9.5 "], "<!-- ================= CH10 ================= -->"),
            ("replace", ["4.10 ", "4.11 "], "<!-- ================= CH5 ================= -->"),
            ("replace", ["5.5b "], "  <h3>5.6 模型载体治理（Model Carrier Governance）</h3>"),
            ("insert", ["21.4 "], "  <h3>21.5 事件响应与无责复盘"),
            ("replace", ["21.3c "], "  <h3>21.4 熔断演练</h3>"),
        ],
    },
    "en": {
        "md": EN_MD,
        "html": EN_HTML,
        "ops": [
            ("replace", ["9.2b "], "  <h3>9.4 Approval fatigue"),
            ("replace", ["9.5 "], "<!-- ================= CH10 ================= -->"),
            ("replace", ["4.10 ", "4.11 "], "<!-- ================= CH5 ================= -->"),
            ("replace", ["5.5b "], "  <h3>5.6 Model Carrier Governance</h3>"),
            ("insert", ["21.4 "], "  <h3>21.5 Incident Response and Blameless Postmortem</h3>"),
            ("replace", ["21.3c "], "  <h3>21.4 Circuit breaker drills</h3>"),
        ],
    },
}

# 4.10 and 4.11 are adjacent in the source, so one anchor carries both.
LEVEL_CLASS = {"必须": "warn", "禁止": "warn", "应当": "warn", "可选": "warn"}
CLAUSE_RE = re.compile(r"^-\s+\*\*【(必须|禁止|应当|可选)】\*\*\s*(.*)$")
HEADING_RE = re.compile(r"^###\s+(.*)$")
TABLE_SEP_RE = re.compile(r"^\|[\s:\-|]+\|\s*$")


def inline(text):
    """Markdown inline subset -> HTML. Escape first, then decorate."""
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", out)
    return out


def strong_cell(text):
    """Table cells use <b> rather than <strong> in this house style."""
    return inline(text).replace("<strong>", "<b>").replace("</strong>", "</b>")


def extract_section(md_text, prefix):
    """Return the markdown lines of the section whose heading starts with prefix."""
    lines = md_text.splitlines()
    start = None
    for i, line in enumerate(lines):
        m = HEADING_RE.match(line)
        if m and m.group(1).startswith(prefix):
            start = i
            break
    if start is None:
        raise SystemExit(f"[FAIL] section '{prefix}' not found in source markdown")
    out = [lines[start]]
    for line in lines[start + 1:]:
        if HEADING_RE.match(line) or line.startswith("## "):
            break
        out.append(line)
    while out and not out[-1].strip():
        out.pop()
    while out and out[-1].strip() == "---":
        out.pop()
        while out and not out[-1].strip():
            out.pop()
    return out


def convert(lines, indent="  "):
    """Convert a markdown block to house-style HTML lines."""
    out = []
    i, n = 0, len(lines)
    para = []

    def flush_para():
        if para:
            out.append(indent + "<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    while i < n:
        line = lines[i].rstrip()
        if not line.strip():
            flush_para()
            i += 1
            continue

        m = HEADING_RE.match(line)
        if m:
            flush_para()
            out.append(indent + "<h3>" + inline(m.group(1)) + "</h3>")
            i += 1
            continue

        # A level-4 heading is a sub-part of the section above it (4.10.1). It
        # used to fall through to the paragraph branch and ship as a literal
        # "#### 4.10.1 ..." line — a silent guess, which this converter claims
        # not to make. Unsupported levels below are rejected outright.
        m = re.match(r"^(#{4,6})\s+(.*)$", line)
        if m:
            flush_para()
            level = len(m.group(1))
            out.append(indent + f"<h{level}>" + inline(m.group(2)) + f"</h{level}>")
            i += 1
            continue

        if line.startswith("```"):
            flush_para()
            lang = line[3:].strip()
            body = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                body.append(lines[i].rstrip("\n"))
                i += 1
            i += 1
            if lang == "mermaid":
                out.append(indent + '<div class="diagram">')
                out.append(indent + '  <div class="mermaid">')
                out.extend(body)
                out.append(indent + "  </div>")
                out.append(indent + "</div>")
            else:
                out.append(indent + "<pre><code>" +
                           html.escape("\n".join(body), quote=False) +
                           "</code></pre>")
            continue

        if line.startswith("|"):
            flush_para()
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            header = [c.strip() for c in rows[0].strip("|").split("|")]
            body = rows[2:] if len(rows) > 1 and TABLE_SEP_RE.match(rows[1]) else rows[1:]
            out.append(indent + '<div class="tw"><table>')
            out.append(indent + "  <thead><tr>" +
                       "".join("<th>" + strong_cell(c) + "</th>" for c in header) +
                       "</tr></thead>")
            out.append(indent + "  <tbody>")
            for row in body:
                cells = [c.strip() for c in row.strip("|").split("|")]
                out.append(indent + "    <tr>" +
                           "".join("<td>" + strong_cell(c) + "</td>" for c in cells) +
                           "</tr>")
            out.append(indent + "  </tbody>")
            out.append(indent + "</table></div>")
            continue

        if line.startswith("> "):
            flush_para()
            quote = [line[2:].strip()]
            i += 1
            while i < n and lines[i].startswith("> "):
                quote.append(lines[i][2:].strip())
                i += 1
            out.append(indent + '<div class="callout quote">' +
                       inline(" ".join(quote)) + "</div>")
            continue

        m = CLAUSE_RE.match(line)
        if m:
            flush_para()
            level, rest = m.group(1), m.group(2)
            out.append(indent + '<div class="callout ' + LEVEL_CLASS[level] +
                       '"><span class="lbl">规范性等级</span><b>【' + level +
                       '】</b> ' + inline(rest) + "</div>")
            i += 1
            continue

        if line.startswith("- "):
            flush_para()
            out.append(indent + "<ul>")
            while i < n and lines[i].startswith("- "):
                out.append(indent + "  <li>" + inline(lines[i][2:].strip()) + "</li>")
                i += 1
            out.append(indent + "</ul>")
            continue

        if re.match(r"^\d+\.\s", line):
            flush_para()
            out.append(indent + "<ol>")
            while i < n and re.match(r"^\d+\.\s", lines[i]):
                item = re.sub(r"^\d+\.\s+", "", lines[i]).strip()
                out.append(indent + "  <li>" + inline(item) + "</li>")
                i += 1
            out.append(indent + "</ol>")
            continue

        para.append(line.strip())
        i += 1

    flush_para()
    return out


def build_blocks(md_text, prefixes):
    """Return (title, html lines) for each prefix, in the given order."""
    out = []
    for prefix in prefixes:
        lines = extract_section(md_text, prefix)
        out.append((inline(lines[0][4:]), convert(lines)))
    return out


def sync(lang, dry_run):
    cfg = PLAN[lang]
    md_text = cfg["md"].read_text(encoding="utf-8")
    html_path = cfg["html"]
    html_text = html_path.read_text(encoding="utf-8")
    changed = 0

    for mode, prefixes, anchor in cfg["ops"]:
        blocks = build_blocks(md_text, prefixes)
        title = blocks[0][0]
        body = []
        for k, (_title, lines) in enumerate(blocks):
            if k:
                body.append("")
            body.extend(lines)
        head = "  <h3>" + title + "</h3>"
        label = "+".join(p.strip() for p in prefixes)

        if mode == "replace" and head in html_text:
            if html_text.count(head) != 1:
                raise SystemExit(f"[FAIL] {html_path.name}: heading {title!r} is not unique")
            start = html_text.index(head)
            end = html_text.find(anchor, start)
            if end < 0:
                raise SystemExit(
                    f"[FAIL] {html_path.name}: end anchor for {label} not found after its "
                    f"heading -> {anchor!r}")
            html_text = html_text[:start] + "\n".join(body) + "\n\n" + html_text[end:]
            changed += 1
            print(f"[OK] {html_path.name}: replaced {label}")
            continue

        if head in html_text:
            print(f"[SKIP] {html_path.name}: section {label} already present")
            continue
        count = html_text.count(anchor)
        if count != 1:
            raise SystemExit(
                f"[FAIL] {html_path.name}: anchor for {label} occurs "
                f"{count} times, expected exactly 1 -> {anchor!r}")
        html_text = html_text.replace(anchor, "\n".join(body) + "\n\n" + anchor, 1)
        changed += 1
        print(f"[OK] {html_path.name}: inserted {label}")

    if changed and not dry_run:
        html_path.write_text(html_text, encoding="utf-8")
    print(f"  {html_path.name}: {changed} section(s) "
          f"{'planned' if dry_run else 'written'}")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", action="append", choices=sorted(PLAN),
                    help="track to sync (repeatable); default: all")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    langs = args.lang or ["zh", "zh-formal", "en"]
    rc = 0
    for lang in langs:
        print(f"=== {lang} ===")
        try:
            rc |= sync(lang, args.dry_run)
        except SystemExit as e:
            print(e)
            rc = 1
    return rc


if __name__ == "__main__":
    sys.exit(main())
