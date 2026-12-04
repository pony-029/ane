#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reproducible negative-test fixtures for the ANE gates.

Each fixture mutates ONLY a disposable sandbox copy of the repository. The
real working tree is never touched. A case declares both the expected exit
code and the exact evidence string that must appear in the gate output, so a
case cannot pass merely because an unrelated error made the gate fail.
"""
import hashlib
import json
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
from validate_ntp import canonicalize  # noqa: E402  (reuse the real ANS-1 implementation)

ZH_FORMAL_MD = "ANE规范-AI原生软件生命体工程范式.md"
ZH_DEBUG_MD = "ANE规范-AI原生软件生命体工程范式-DEBUG开发版.md"
ZH_DEBUG_HTML = "ANE规范-AI原生软件生命体工程范式-DEBUG开发版.html"
ZH_FORMAL_HTML = "ANE规范-AI原生软件生命体工程范式.html"

JSON_BLOCK = re.compile(r"```json\s*(\{.*?\})\s*```", re.S)


def _replace_conversion(sandbox, mutate, name=ZH_FORMAL_MD, conversion_id=None):
    """Locate a conversion ledger block in one track and apply a mutation."""
    path = sandbox / name
    text = path.read_text(encoding="utf-8")
    blocks = JSON_BLOCK.findall(text)
    if conversion_id:
        needle = f'"conversion_id": "{conversion_id}"'
    else:
        needle = '"conversion_version"'
    idx = next(i for i, b in enumerate(blocks) if needle in b)
    raw = blocks[idx]
    obj = json.loads(raw)
    mutate(obj)
    replacement = json.dumps(obj, ensure_ascii=False, indent=2)
    assert text.count(raw) == 1, "conversion block is not unique in sandbox"
    path.write_text(text.replace(raw, replacement, 1), encoding="utf-8")


def mutate_digest_tamper(sandbox):
    """Change a signed field but leave the ANS-1 digest untouched."""
    def change(obj):
        obj["completion"]["human_signoff"] = True
    _replace_conversion(sandbox, change)


def mutate_schema_violation(sandbox):
    """Introduce an out-of-enum tier, but RECOMPUTE the digest so the failure
    is attributable to the Schema rather than to a stale digest."""
    def change(obj):
        obj["fitness_tier"] = "T9"
        unsigned = {k: v for k, v in obj.items() if k != "conversion_digest"}
        obj["conversion_digest"] = "sha256:" + hashlib.sha256(
            canonicalize(unsigned).encode("utf-8")).hexdigest()
    _replace_conversion(sandbox, change)


def _resign(obj):
    """Recompute the ANS-1 digest so a test isolates SEMANTIC failure only."""
    unsigned = {k: v for k, v in obj.items() if k != "conversion_digest"}
    obj["conversion_digest"] = "sha256:" + hashlib.sha256(
        canonicalize(unsigned).encode("utf-8")).hexdigest()


def mutate_blocked_verified(sandbox):
    """A BLOCKED stage must never claim exit verification (re-signed)."""
    def change(obj):
        for stage in obj["stages"]:
            if stage["state"] == "BLOCKED":
                stage["exit_verified"] = True
                break
        _resign(obj)
    _replace_conversion(sandbox, change,
                        conversion_id="conv-legacy-core-blocked-01")


def mutate_closed_not_retired(sandbox):
    """All completion flags true but grey mode not RETIRED (re-signed)."""
    def change(obj):
        obj["gray_release"]["mode"] = "SHADOW"
        _resign(obj)
    _replace_conversion(sandbox, change,
                        conversion_id="conv-legacy-core-closed-01")


def mutate_undefined_token(sandbox):
    """Inject an undefined PascalCase identifier into a normative clause."""
    path = sandbox / ZH_FORMAL_MD
    text = path.read_text(encoding="utf-8")
    anchor = "**【必须】** 转换台账必须通过转换台账 Schema 校验"
    assert anchor in text, "normative anchor missing in sandbox"
    path.write_text(
        text.replace(anchor,
                     "**【必须】** QuantumFoobarService 必须经转换台账 Schema 校验", 1),
        encoding="utf-8")


def mutate_banned_term(sandbox):
    """Inject a known banned slogan into a delivery track."""
    with (sandbox / ZH_FORMAL_MD).open("a", encoding="utf-8") as fh:
        fh.write("\n三句话沟通是本规范的推荐做法。\n")


def mutate_source_tag_wordplay(sandbox):
    """An ordinary word '引用' must not exempt a clause from the term gate."""
    path = sandbox / ZH_FORMAL_MD
    text = path.read_text(encoding="utf-8")
    anchor = "**【必须】** 转换台账必须通过转换台账 Schema 校验"
    assert anchor in text, "normative anchor missing in sandbox"
    path.write_text(
        text.replace(anchor,
                     "**【必须】** PhantomToken2026 必须校验，详见引用章节", 1),
        encoding="utf-8")


def mutate_field_row_drift(sandbox):
    """Add a protocol field row on the Markdown side only.

    Clause comparison cannot see this: a field row is not a clause. The field
    check exists so that a field added to one track and forgotten in the other
    fails instead of shipping as an unimplementable contract.
    """
    path = sandbox / ZH_FORMAL_MD
    text = path.read_text(encoding="utf-8")
    anchor = "| `fitness_tier` | 枚举 |"
    assert anchor in text, "field-table anchor missing in sandbox"
    line = text.splitlines()
    idx = next(i for i, l in enumerate(line) if l.startswith(anchor))
    line.insert(idx + 1, "| `phantom_field_2026` | 对象 | 仅 MD 侧存在的字段 | 制造漂移 | 用例 |")
    path.write_text("\n".join(line) + "\n", encoding="utf-8")


def mutate_ghost_schema_path(sandbox):
    """A backticked path that does not exist must still be an undefined token.

    Guards the path exemption in check_term_whitelist: exempting real artefacts
    is convenience, exempting invented ones would be a hole.
    """
    path = sandbox / ZH_FORMAL_MD
    text = path.read_text(encoding="utf-8")
    anchor = "**【必须】** 转换台账必须通过转换台账 Schema 校验"
    assert anchor in text, "normative anchor missing in sandbox"
    path.write_text(
        text.replace(anchor,
                     "**【必须】** 契约见 `schemas/ghost-9.9.schema.json` 且必须校验", 1),
        encoding="utf-8")


def mutate_dualformat_drift(sandbox):
    """Add a clause on the Markdown side only; the HTML side is left intact."""
    path = sandbox / ZH_FORMAL_MD
    text = path.read_text(encoding="utf-8")
    marker = "## 附录 A"
    assert marker in text, "body/appendix boundary missing in sandbox"
    injected = "**【必须】** SelfTestDriftMarker2026 条款仅在 Markdown 侧存在。\n\n"
    path.write_text(text.replace(marker, injected + marker, 1), encoding="utf-8")


def mutate_missing_debug(sandbox):
    """Simulate a fresh CI clone: gitignored DEBUG tracks are absent."""
    for name in (ZH_DEBUG_MD, ZH_DEBUG_HTML):
        path = sandbox / name
        if path.exists():
            path.unlink()


def _replace_experience(sandbox, mutate, name=ZH_FORMAL_MD):
    """Locate the experience record block and apply a mutation to it."""
    path = sandbox / name
    text = path.read_text(encoding="utf-8")
    blocks = JSON_BLOCK.findall(text)
    raw = next(b for b in blocks if '"experience_version"' in b)
    obj = json.loads(raw)
    mutate(obj)
    replacement = json.dumps(obj, ensure_ascii=False, indent=2)
    assert text.count(raw) == 1, "experience block is not unique in sandbox"
    path.write_text(text.replace(raw, replacement, 1), encoding="utf-8")


def _resign_experience(obj):
    """Recompute the experience digest so a case isolates semantic failure only."""
    unsigned = {k: v for k, v in obj.items() if k != "experience_digest"}
    obj["experience_digest"] = "sha256:" + hashlib.sha256(
        canonicalize(unsigned).encode("utf-8")).hexdigest()


def mutate_level_skip(sandbox):
    """An L3 rule with no evidence from the level below: promotion skipped ranks."""
    def change(obj):
        obj.pop("previous_level_evidence", None)
        _resign_experience(obj)
    _replace_experience(sandbox, change)


def mutate_no_staleness_probe(sandbox):
    """A cerebellar rule whose failure cannot be observed."""
    def change(obj):
        obj["admissibility"]["staleness_probe"] = "none"
        _resign_experience(obj)
    _replace_experience(sandbox, change)


def mutate_negative_frozen(sandbox):
    """Negative knowledge frozen into a lookup table (L4)."""
    def change(obj):
        obj["process_kind"] = "negative"
        obj["distill_level"] = "L4"
        obj["failure_evidence"] = ["trace://build/0427/failed-path"]
        _resign_experience(obj)
    _replace_experience(sandbox, change)


def mutate_retired_still_cerebellar(sandbox):
    """A retired rule that still sits at a cerebellar level."""
    def change(obj):
        obj["review_state"] = "RETIRED"
        _resign_experience(obj)
    _replace_experience(sandbox, change)


def _replace_marked(sandbox, marker, mutate, name=None):
    """Locate the JSON block carrying `marker` and apply a mutation in place.

    PAW and promotion bundles appear in every track that carries the body text,
    so the search must not assume the DEBUG track exists: it is gitignored, and
    a CI clone contains only the formal tracks. Pinning these cases to the DEBUG
    file made the suite pass locally and fail in CI — the exact failure mode the
    self-test is supposed to prevent, so the lookup walks candidate tracks.
    """
    candidates = [name] if name else [ZH_DEBUG_MD, ZH_FORMAL_MD, ZH_DEBUG_HTML]
    for candidate in candidates:
        path = sandbox / candidate
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        hits = [b for b in JSON_BLOCK.findall(text) if marker in b]
        if not hits:
            continue
        raw = hits[0]
        obj = json.loads(raw)
        mutate(obj)
        replacement = json.dumps(obj, ensure_ascii=False, indent=2)
        assert text.count(raw) == 1, f"{marker} block is not unique in {candidate}"
        path.write_text(text.replace(raw, replacement, 1), encoding="utf-8")
        return candidate
    raise AssertionError(f"no track in the sandbox carries a {marker} block")


def mutate_paw_decision_layer(sandbox):
    """A weight bundle promoted from ranking to deciding: role inversion."""
    def change(obj):
        obj["layer"] = "DECISION"
    _replace_marked(sandbox, '"paw_version"', change)


def mutate_paw_hardware_native(sandbox):
    """Reduction order left to the FPU: identical inputs may differ across hosts."""
    def change(obj):
        obj["weights"]["reduction_order"] = "hardware_native"
    _replace_marked(sandbox, '"paw_version"', change)


def mutate_paw_collision_reuse(sandbox):
    """A tag collision reuses the cached verdict instead of degrading to a miss."""
    def change(obj):
        obj["tag_space"]["collision_policy"] = "REUSE_ON_COLLISION"
    _replace_marked(sandbox, '"paw_version"', change)


def mutate_paw_d0_reachable(sandbox):
    """D0 dropped from the forbidden scopes: probabilistic ranking touches the immovable layer."""
    def change(obj):
        obj["forbidden_scopes"] = ["D1"]
    _replace_marked(sandbox, '"paw_version"', change)


def mutate_promotion_delegated_d1(sandbox):
    """A delegated gate tries to close a promotion that may decide D1."""
    def change(obj):
        obj["target_scope"] = ["D1"]
        obj["human_endorsement"]["scope"] = ["D1"]
        obj["decided_by"] = "delegated_gate"
    _replace_marked(sandbox, '"promotion_version"', change)


def mutate_promotion_duplicate_trace(sandbox):
    """The same trace replayed N times masquerading as N independent reproductions."""
    def change(obj):
        first = obj["reproductions"][0]["trace_ref"]
        for rep in obj["reproductions"][1:]:
            rep["trace_ref"] = first
    _replace_marked(sandbox, '"promotion_version"', change)


def mutate_promotion_unquenched(sandbox):
    """Canary never passed, yet the experience claims promotion."""
    def change(obj):
        obj["quench"]["criteria_passed"] = False
    _replace_marked(sandbox, '"promotion_version"', change)


def mutate_ntp_cache_hit_no_age(sandbox):
    """A replayed proposal with no age: a stale answer wearing a fresh label."""
    def change(obj):
        obj["cache_hit"] = True
        obj["request_id"] = "req-00000000"
    _replace_marked(sandbox, '"direction": "downlink"', change)


def mutate_ntp_cache_hit_skips_verification(sandbox):
    """A cache hit claiming to be a verdict: replay must never waive VERIFYING."""
    def change(obj):
        obj["cache_hit"] = True
        obj["request_id"] = "req-00000000"
        obj["cache_age_ms"] = 1200
        obj["status"] = "APPLIED"
    _replace_marked(sandbox, '"direction": "downlink"', change)


def mutate_ntp_orphan_semantic_key(sandbox):
    """A semantic key with no request id cannot tell a retry from a new question."""
    def change(obj):
        obj["semantic_key"] = "sha256:" + "0" * 64
    _replace_marked(sandbox, '"direction": "uplink"', change)


def mutate_ntp_age_without_hit(sandbox):
    """cache_age_ms describing something that was never replayed."""
    def change(obj):
        obj["cache_age_ms"] = 900
    _replace_marked(sandbox, '"direction": "downlink"', change)


def mutate_promotion_ghost_adjudicated(sandbox):
    """An adjudicated ghost conflict: the substitute path used to cover a modelling defect."""
    def change(obj):
        obj["adjudication"]["conflict_type"] = "GHOST"
    _replace_marked(sandbox, '"evidence_path"', change)


def mutate_promotion_adjudication_regression(sandbox):
    """An adjudication that still regresses on its own conflict corpus has settled nothing."""
    def change(obj):
        obj["adjudication"]["regression_count"] = 2
    _replace_marked(sandbox, '"evidence_path"', change)


def mutate_promotion_adjudication_undeclared(sandbox):
    """Adjudication evidence attached to a REPRODUCTION bundle: the path decides the gate."""
    def change(obj):
        obj["adjudication"] = {
            "conflict_type": "COVERAGE",
            "conflict_corpus_ref": "corpus://conflict/undeclared",
            "corpus_size": 12,
            "regression_count": 0,
        }
    _replace_marked(sandbox, '"promotion_version"', change)


def mutate_baseline_no_receipt(sandbox):
    """A refusal surface with no receipt channel: refusal becomes silent data loss."""
    def change(obj):
        obj.pop("receipt_channel", None)
    _replace_marked(sandbox, '"baseline_version"', change)


def mutate_baseline_undrilled(sandbox):
    """A baseline that was never drilled with the other three layers removed."""
    def change(obj):
        obj["drill"].pop("passed_at", None)
    _replace_marked(sandbox, '"baseline_version"', change)


def mutate_baseline_digest_mismatch(sandbox):
    """A forged baseline_digest: cache would clear on the wrong signal (4.8)."""
    def change(obj):
        obj["baseline_digest"] = "sha256:" + "0" * 64
    _replace_marked(sandbox, '"baseline_version"', change)


def mutate_structure_gap(sandbox):
    """A section added to Markdown only; it carries no normative marker, so G8 cannot see it."""
    path = sandbox / ZH_FORMAL_MD
    text = path.read_text(encoding="utf-8")
    marker = "## 附录 A"
    assert marker in text, "body/appendix boundary missing in sandbox"
    section = ("### 99.9 SelfTestStructureGap2026 小节\n\n"
               "本小节只用于负向用例，不含规范性标记，条款比对看不见它。\n\n")
    path.write_text(text.replace(marker, section + marker, 1), encoding="utf-8")


def mutate_structure_stale(sandbox):
    """A registered absence that has been fixed: the register must shrink, not rot."""
    path = sandbox / ZH_FORMAL_HTML
    text = path.read_text(encoding="utf-8")
    marker = "APPENDIX A"
    assert marker in text, "appendix boundary missing in sandbox"
    registry = json.loads((sandbox / "schemas" / "structure-baseline.json")
                          .read_text(encoding="utf-8"))
    registered = registry["pairs"][ZH_FORMAL_MD]
    title = sorted(registered)[0]
    j = text.rfind("<", 0, text.find(marker))
    path.write_text(text[:j] + "<h3>" + title + "</h3>\n" + text[j:], encoding="utf-8")


def mutate_markup_leak(sandbox):
    """Raw Markdown syntax shipped into the HTML because a construct was unsupported."""
    path = sandbox / ZH_FORMAL_HTML
    text = path.read_text(encoding="utf-8")
    marker = '<h2 class="sec">'
    k = text.index(marker)
    path.write_text(text[:k] + "<p>#### 4.10.2 SelfTestMarkupLeak2026</p>\n" + text[k:],
                    encoding="utf-8")


def mutate_clearing_invalid(sandbox):
    """A gap leaves `pairs` for `cleared` with no reason: a false clean state."""
    path = sandbox / "schemas" / "structure-baseline.json"
    reg = json.loads(path.read_text(encoding="utf-8"))
    track = ZH_FORMAL_MD
    title = sorted(reg["pairs"][track])[0]
    reg["pairs"][track].remove(title)
    reg.setdefault("cleared", {}).setdefault(track, []).append(
        {"title": title, "method": "equivalent", "reason": "", "round": "v0.16.0"})
    path.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def mutate_concept_drift(sandbox):
    """A chapter narrows the cost denominator to Main-Brain calls only."""
    path = sandbox / ZH_FORMAL_MD
    text = path.read_text(encoding="utf-8")
    path.write_text(text + "\n注：每次大脑调用消耗 Token 约 800。\n", encoding="utf-8")


def mutate_concept_drift_expanded(sandbox):
    """An expanded-register concept (memory hit rate) gets its denominator swapped."""
    path = sandbox / ZH_FORMAL_MD
    text = path.read_text(encoding="utf-8")
    path.write_text(text + "\n注：记忆命中率的分母为全部决策总数。\n", encoding="utf-8")


def mutate_concept_undefined(sandbox):
    """The denominator clause is deleted from a glossary definition."""
    path = sandbox / ZH_FORMAL_MD
    text = path.read_text(encoding="utf-8")
    old = "分母为全部落地决策（含小脑本地裁决与缓存命中复用）"
    assert old in text, "canonical key not found"
    path.write_text(text.replace(old, "分母按需计", 1), encoding="utf-8")
    # Also remove the zh key from the other MD tracks so no track keeps it.
    for name in (ZH_DEBUG_MD, "ANE-Specification-AI-Native-Engineering-Paradigm.md"):
        p = sandbox / name
        if not p.exists():  # DEBUG track is gitignored in CI clones
            continue
        t = p.read_text(encoding="utf-8")
        t = t.replace(old, "分母按需计", 1).replace("all landed decisions", "per call", 1)
        p.write_text(t, encoding="utf-8")
    en = sandbox / "schemas" / "concept-consistency.json"
    reg = json.loads(en.read_text(encoding="utf-8"))
    reg["concepts"][0].pop("canonical_key_en", None)
    en.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def mutate_version_drift(sandbox):
    """One track's current-version marker drifts to a stale version -> must fail."""
    path = sandbox / ZH_FORMAL_MD
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("版本：**v0.17.0**", "版本：**v0.12.0**", 1),
                    encoding="utf-8")


def mutate_version_jump(sandbox):
    """Phase arrow skips minor versions -> must fail NO-JUMP."""
    path = sandbox / ZH_DEBUG_MD
    text = path.read_text(encoding="utf-8")
    path.write_text(text + "\n阶段：`v0.3.0 → v0.9.0` 越级递进。\n",
                    encoding="utf-8")


def mutate_version_narrative(sandbox):
    """A narrative version mention (few versions) is prose, not a declaration."""
    path = sandbox / "README.md"
    text = path.read_text(encoding="utf-8")
    path.write_text(text + "\n> **版本线说明**：仅归档里程碑 v0.5.0 与 v0.9.0。\n",
                    encoding="utf-8")


# id -> gate command (relative to sandbox/tools), expected rc, must-appear evidence
GATE_COMMANDS = {
    "payload": ["validate_ntp.py"],
    "terms": ["validate_ntp.py", "terms"],
    "dualformat": ["check_dual_format.py"],
    "whitelist": ["check_term_whitelist.py"],
    "concept": ["check_concept_consistency.py"],
    "version": ["check_version_consistency.py"],
    "evidence_flow": ["../tests/test_evidence_flow.py"],
}

CASES = [
    {
        "id": "digest_tamper",
        "description": "签名后改字段，ANS-1 摘要不可重算",
        "gate": "payload", "expect": 1,
        "evidence": "not reproducible via ANS-1",
        "mutate": mutate_digest_tamper,
    },
    {
        "id": "schema_enum_violation",
        "description": "摘要正确但适配分级越界，Schema 必须拒绝",
        "gate": "payload", "expect": 1,
        "evidence": "not in enum",
        "mutate": mutate_schema_violation,
    },
    {
        "id": "blocked_stage_verified",
        "description": "BLOCKED 阶段却标记退出验证通过，跨字段语义必须拒绝（摘要正确）",
        "gate": "payload", "expect": 1,
        "evidence": "BLOCKED stage must not have exit_verified=true",
        "mutate": mutate_blocked_verified,
    },
    {
        "id": "closed_without_retirement",
        "description": "完成判据全 true 但灰度未退役，跨字段语义必须拒绝（摘要正确）",
        "gate": "payload", "expect": 1,
        "evidence": "completed conversion requires RETIRED mode",
        "mutate": mutate_closed_not_retired,
    },
    {
        "id": "undefined_pascal_token",
        "description": "规范性条款引入未定义 PascalCase 标识",
        "gate": "whitelist", "expect": 1,
        "evidence": "undefined token 'QuantumFoobarService'",
        "mutate": mutate_undefined_token,
    },
    {
        "id": "banned_slogan",
        "description": "交付轨出现禁令清单中的口号化表述",
        "gate": "terms", "expect": 1,
        "evidence": "三句话",
        "mutate": mutate_banned_term,
    },
    {
        "id": "ghost_schema_path",
        "description": "伪造的契约路径不被路径豁免，仍须判为未定义术语",
        "gate": "whitelist", "expect": 1,
        "evidence": "undefined token 'schemas/ghost-9.9.schema.json'",
        "mutate": mutate_ghost_schema_path,
    },
    {
        "id": "field_row_drift",
        "description": "字段定义表仅 MD 侧新增一行，条款比对看不见，字段比对必须报漂移",
        "gate": "dualformat", "expect": 1,
        "evidence": "[FIELD-MD-ONLY] phantom_field_2026",
        "mutate": mutate_field_row_drift,
    },
    {
        "id": "source_tag_wordplay",
        "description": "句中出现普通词「引用」不得整条豁免术语门禁",
        "gate": "whitelist", "expect": 1,
        "evidence": "undefined token 'PhantomToken2026'",
        "mutate": mutate_source_tag_wordplay,
    },
    {
        "id": "dualformat_drift",
        "description": "MD 侧新增条款而 HTML 未同步",
        "gate": "dualformat", "expect": 1,
        "evidence": "[MD-ONLY]",
        "mutate": mutate_dualformat_drift,
    },
    {
        "id": "missing_debug_tracks",
        "description": "CI 克隆缺 DEBUG 轨，四类门禁应优雅跳过而非崩溃",
        "gate": ["payload", "dualformat", "whitelist"], "expect": 0,
        "evidence": "[SKIP]",
        "mutate": mutate_missing_debug,
    },
    {
        "id": "whitelist_evidence_flow",
        "description": "白名单发现→举证→入册：无举证被拒、举证后放行、孤立证据被拒",
        "gate": "evidence_flow", "expect": 0,
        "evidence": "Evidence loop: 7/7 checks passed",
        "mutate": lambda sandbox: None,  # the flow tool builds its own sandbox
    },
    {
        "id": "experience_level_skip",
        "description": "L3 规则缺失下一级证据，跨级升格必须被拒（摘要正确）",
        "gate": "payload", "expect": 1,
        "evidence": "level skipping is forbidden",
        "mutate": mutate_level_skip,
    },
    {
        "id": "experience_no_probe",
        "description": "小脑规则无失效探针，不可观测的规则必须被拒（摘要正确）",
        "gate": "payload", "expect": 1,
        "evidence": "require a staleness_probe",
        "mutate": mutate_no_staleness_probe,
    },
    {
        "id": "experience_negative_frozen",
        "description": "否决型经验被固化为常量表，必须被拒（摘要正确）",
        "gate": "payload", "expect": 1,
        "evidence": "negative knowledge must not be frozen",
        "mutate": mutate_negative_frozen,
    },
    {
        "id": "experience_retired_cerebellar",
        "description": "已退役规则仍停留在小脑级别，台账矛盾必须被拒（摘要正确）",
        "gate": "payload", "expect": 1,
        "evidence": "retired experience must fall back to L1",
        "mutate": mutate_retired_still_cerebellar,
    },
    {
        "id": "paw_decision_layer",
        "description": "微权重试图从排序层升为判决层，角色越界必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "weights may only rank candidates",
        "mutate": mutate_paw_decision_layer,
    },
    {
        "id": "paw_hardware_native",
        "description": "归约序交给硬件，跨机器不可位级复现，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "hardware_native lets the FPU pick",
        "mutate": mutate_paw_hardware_native,
    },
    {
        "id": "paw_collision_reuse",
        "description": "极标记碰撞后复用旧结论，静默误判必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "must degrade to a miss",
        "mutate": mutate_paw_collision_reuse,
    },
    {
        "id": "paw_d0_reachable",
        "description": "禁止域缺少 D0，概率排序可触达不可变层，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "D0 must be listed",
        "mutate": mutate_paw_d0_reachable,
    },
    {
        "id": "promotion_delegated_d1",
        "description": "授权门禁试图关闭可裁决 D1 的升格，人签不可代理必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "delegated_gate may never close",
        "mutate": mutate_promotion_delegated_d1,
    },
    {
        "id": "promotion_duplicate_trace",
        "description": "同一条轨迹重放三次冒充三次独立复现，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "must be independent traces",
        "mutate": mutate_promotion_duplicate_trace,
    },
    {
        "id": "promotion_unquenched",
        "description": "金丝雀未通过却声称淬火完成，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "an unquenched experience may not be promoted",
        "mutate": mutate_promotion_unquenched,
    },
    {
        "id": "ntp_cache_hit_no_age",
        "description": "缓存命中却不报年龄，等于把旧答案贴上新鲜标签，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "must state its age",
        "mutate": mutate_ntp_cache_hit_no_age,
    },
    {
        "id": "ntp_cache_hit_skips_verify",
        "description": "缓存命中直接标记为已落地，绕过免疫验证，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "a cache hit never waives verification",
        "mutate": mutate_ntp_cache_hit_skips_verification,
    },
    {
        "id": "ntp_orphan_semantic_key",
        "description": "上行只带语义键不带请求标识，无法区分重试与新问题，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "are a pair",
        "mutate": mutate_ntp_orphan_semantic_key,
    },
    {
        "id": "ntp_age_without_hit",
        "description": "未标记命中却报缓存年龄，描述了一个不存在的重放，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "describes nothing",
        "mutate": mutate_ntp_age_without_hit,
    },
    {
        "id": "promotion_ghost_adjudicated",
        "description": "幽灵冲突被送上裁决台，替代证据路径被用来覆盖建模缺陷，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "a ghost conflict may not be adjudicated",
        "mutate": mutate_promotion_ghost_adjudicated,
    },
    {
        "id": "promotion_adjudication_regression",
        "description": "裁决后在分歧语料上仍有回归，冲突只是被搬走而非被解决，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "has not settled the conflict",
        "mutate": mutate_promotion_adjudication_regression,
    },
    {
        "id": "promotion_adjudication_undeclared",
        "description": "复现路径的升格包附带裁决记录却未声明证据路径，路径决定适用哪道闸，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "without evidence_path",
        "mutate": mutate_promotion_adjudication_undeclared,
    },
    {
        "id": "baseline_no_receipt",
        "description": "声明了拒收面却没有回执通道，拒收退化为静默丢数据，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "no receipt channel is silent data loss",
        "mutate": mutate_baseline_no_receipt,
    },
    {
        "id": "baseline_undrilled",
        "description": "基线包从未演练，等同于没有基线包，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "an undrilled baseline is a hypothesis",
        "mutate": mutate_baseline_undrilled,
    },
    {
        "id": "baseline_digest_mismatch",
        "description": "baseline_digest 与 core_transactions 不符，缓存会在错误信号上失效，必须被拒",
        "gate": "payload", "expect": 1,
        "evidence": "must be the ANS-1 digest of core_transactions",
        "mutate": mutate_baseline_digest_mismatch,
    },
    {
        "id": "structure_stale",
        "description": "已登记的缺口被修好后未从台账移除，棘轮必须只许变短，不许腐烂",
        "gate": "dualformat", "expect": 1,
        "evidence": "[SECTION-STALE]",
        "mutate": mutate_structure_stale,
    },
    {
        "id": "markup_leak",
        "description": "转换器遇到未支持的 Markdown 构造时曾静默降级为段落，原始 #### 直接进 HTML",
        "gate": "dualformat", "expect": 1,
        "evidence": "[MARKUP-LEAK]",
        "mutate": mutate_markup_leak,
    },
    {
        "id": "structure_gap",
        "description": "MD 新增无规范性标记的小节而 HTML 未同步，条款比对看不见，结构棘轮必须报缺口",
        "gate": "dualformat", "expect": 1,
        "evidence": "[SECTION-GAP] 99.9 SelfTestStructureGap2026",
        "mutate": mutate_structure_gap,
    },
    {
        "id": "clearing_invalid",
        "description": "缺口离开 pairs 进入 cleared 却无理由，假清洁状态必须被拒",
        "gate": "dualformat", "expect": 1,
        "evidence": "[CLEARING-INVALID]",
        "mutate": mutate_clearing_invalid,
    },
    {
        "id": "concept_drift",
        "description": "某章把 Token/决策比的分母窄化为仅大脑调用，跨章口径漂移必须被概念门禁拦截",
        "gate": "concept", "expect": 1,
        "evidence": "[CONCEPT-DRIFT]",
        "mutate": mutate_concept_drift,
    },
    {
        "id": "concept_drift_expanded",
        "description": "扩容概念（记忆命中率）分母被偷换为全部决策，须被概念门禁拦截",
        "gate": "concept", "expect": 1,
        "evidence": "[CONCEPT-DRIFT]",
        "mutate": mutate_concept_drift_expanded,
    },
    {
        "id": "concept_undefined",
        "description": "术语表删除口径短语后定义失效，概念门禁必须报未定义而非静默通过",
        "gate": "concept", "expect": 1,
        "evidence": "[CONCEPT-UNDEFINED]",
        "mutate": mutate_concept_undefined,
    },
    {
        "id": "version_drift",
        "description": "单轨当前版本回退到旧版，锁步门禁必须报 VERSION-DRIFT",
        "gate": "version", "expect": 1,
        "evidence": "[VERSION-DRIFT]",
        "mutate": mutate_version_drift,
    },
    {
        "id": "version_jump",
        "description": "阶段箭头跨多级版本，门禁必须报 VERSION-JUMP",
        "gate": "version", "expect": 1,
        "evidence": "[VERSION-JUMP]",
        "mutate": mutate_version_jump,
    },
]


# ---------------------------------------------------------------------------
# Positive self-certification controls (meta-gate, v0.17.0).
#
# Negative fixtures prove a gate FAILS when a defect is injected. They cannot
# prove the inverse: that a gate does NOT fail on a LEGITIMATE state. A gate
# that false-reds on a legal state is more dangerous than one that misses a
# defect, because a false alarm trains people to disable the gate. Each case
# below puts a gate into a legitimate-but-suspicious state and asserts it stays
# GREEN (expect=0). `run_self_test.py` additionally asserts that every standing
# gate has at least one such control — that coverage assertion is the "meta"
# layer: no gate may be unguarded against its own misconfiguration.
# ---------------------------------------------------------------------------

def mutate_drop_debug_tracks(sandbox):
    """Legitimate CI state: DEBUG tracks are gitignored and absent in a clone."""
    for name in (ZH_DEBUG_MD, ZH_DEBUG_HTML):
        p = sandbox / name
        if p.exists():
            p.unlink()


def mutate_banned_substring(sandbox):
    """A banned ASCII token appearing only inside a larger word is legitimate."""
    with (sandbox / ZH_FORMAL_MD).open("a", encoding="utf-8") as fh:
        fh.write("\nAll REQUIRED fields must be present before升格。\n")


def mutate_source_annotated_token(sandbox):
    """An undefined-looking token carrying a provenance tag is admissible."""
    path = sandbox / ZH_FORMAL_MD
    lines = path.read_text(encoding="utf-8").split("\n")
    anchor = "**【必须】** 转换台账必须通过转换台账 Schema 校验"
    idx = next(i for i, ln in enumerate(lines) if anchor in ln)
    lines.insert(idx, "- **【必须】** 使用 `QuantumFoobarService` 组件【本文原创】。")
    path.write_text("\n".join(lines), encoding="utf-8")


def mutate_drop_concept_tracks(sandbox):
    """Only one glossary track present -> canonical check legitimately SKIPs."""
    for name in (ZH_DEBUG_MD, ZH_FORMAL_MD):
        p = sandbox / name
        if p.exists():
            p.unlink()


def mutate_benign_number_evolution(sandbox):
    """A prose number changing is not concept drift (only narrowings are)."""
    path = sandbox / ZH_FORMAL_MD
    text = path.read_text(encoding="utf-8")
    path.write_text(text + "\n本轮实测引用数为 113 处，随文档演进而变化。\n",
                    encoding="utf-8")


def mutate_clearing_idle(sandbox):
    """Push current_round far past the last settlement to trigger the warning."""
    path = sandbox / "schemas" / "structure-baseline.json"
    reg = json.loads(path.read_text(encoding="utf-8"))
    reg["policy"]["current_round"] = "v0.99.0"
    path.write_text(json.dumps(reg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


# expect=0 is the defining property of a self-cert control.
SELF_CERT_CASES = [
    {
        "id": "sc_payload_missing_debug",
        "description": "正当缺席：CI 克隆无 gitignored DEBUG 轨，载荷门禁不得误红",
        "gate": "payload", "expect": 0,
        "evidence": "payloads valid",
        "mutate": mutate_drop_debug_tracks,
    },
    {
        "id": "sc_terms_word_boundary",
        "description": "正当差异：禁词 UIR 仅作为 REQUIRED 的子串出现，不得误报",
        "gate": "terms", "expect": 0,
        "evidence": "0 violations",
        "mutate": mutate_banned_substring,
    },
    {
        "id": "sc_dualformat_missing_debug",
        "description": "正当缺席：DEBUG 轨缺失时 G8 必须 SKIP 而非报差异",
        "gate": "dualformat", "expect": 0,
        "evidence": "0 divergent clauses, 0 new structural gaps",
        "mutate": mutate_drop_debug_tracks,
    },
    {
        "id": "sc_whitelist_source_tag",
        "description": "正当差异：带【本文原创】来源标注的新标识应被豁免",
        "gate": "whitelist", "expect": 0,
        "evidence": "0 undefined",
        "mutate": mutate_source_annotated_token,
    },
    {
        "id": "sc_concept_missing_tracks",
        "description": "正当缺席：少于两条术语轨时概念门禁应 SKIP 不误红",
        "gate": "concept", "expect": 0,
        "evidence": "0 divergence(s)",
        "mutate": mutate_drop_concept_tracks,
    },
    {
        "id": "sc_concept_number_evolution",
        "description": "正当差异：数字随文档演进变化不是口径漂移，不得误报",
        "gate": "concept", "expect": 0,
        "evidence": "0 divergence(s)",
        "mutate": mutate_benign_number_evolution,
    },
    {
        "id": "sc_clearing_idle_warning",
        "description": "清偿纪律：台账空转多轮须可见 warning，但不得阻断门禁（warning 非 error）",
        "gate": "dualformat", "expect": 0,
        "evidence": "[CLEARING-IDLE-WARN]",
        "mutate": mutate_clearing_idle,
    },
    {
        "id": "sc_version_missing_debug",
        "description": "正当缺席：CI 克隆无 gitignored DEBUG 轨，版本门禁须 SKIP 而非误红",
        "gate": "version", "expect": 0,
        "evidence": "0 divergence(s)",
        "mutate": mutate_drop_debug_tracks,
    },
    {
        "id": "sc_version_narrative",
        "description": "正当差异：README 叙述性提及少量版本号非完整声明，不得误报序列不完整",
        "gate": "version", "expect": 0,
        "evidence": "0 divergence(s)",
        "mutate": mutate_version_narrative,
    },
]
