# "ANE Specification: AI-Native Engineering Paradigm for Living Software Systems" v0.17.0 · Formal Release

> **ANE Specification — AI-Native Engineering Paradigm for Living Software Systems**
>
> **A living-software paradigm for the age of AI agents · General-edition white paper**
>
> **Created by Feng Lei (冯磊)**　|　original paradigm proposer and chief architect
>
> ANE = **AI Native Engineering** · static-dynamic integration · dual-brain collaboration · Memory Moat · unified development and maintenance · governance and resilience · verifiable and adoptable
>
> Version: **v0.17.0**　|　Date: 2026-12-04　|　Form: Formal Release
>
> This specification is expressed in a **general paradigm language**, not bound to any specific product, framework, or engineering implementation, and applies to all teams building AI-native software systems.
>

---

## Table of Contents

- [Executive Summary (One-Page Overview)](#executive-summary-one-page-overview)
- [Preface: Software Is Life](#preface-software-is-life)
- [Chapter 0: Paradigm Positioning and Problem Statement](#chapter-0-paradigm-positioning-and-problem-statement)
- [Chapter 1: Core Axioms (Static-Dynamic Duality)](#chapter-1-core-axioms-static-dynamic-duality)
- [Chapter 2: Architecture Specification: The Seven-Organ Living-System Model](#chapter-2-architecture-specification-the-seven-organ-living-system-model)
- [Chapter 3: Determinacy Grading: The D0–D3 Authority Spectrum](#chapter-3-determinacy-grading-the-d0d3-authority-spectrum)
- [Chapter 4: Cerebellum Specification](#chapter-4-cerebellum-specification)
- [Chapter 5: Main Brain Specification and the Neurotransmitter Protocol NTP](#chapter-5-main-brain-specification-and-the-neurotransmitter-protocol-ntp)
- [Chapter 6: Memory Specification: Hippocampus and Experience Storage](#chapter-6-memory-specification-hippocampus-and-experience-storage)
- [Chapter 7: Immune Specification: Dual-Track Verification and Anti-Self-Deception](#chapter-7-immune-specification-dual-track-verification-and-anti-self-deception)
- [Chapter 8: Self-Repair Specification: The Instant Repair Law of the Semantic Layer](#chapter-8-self-repair-specification-the-instant-repair-law-of-the-semantic-layer)
- [Chapter 9: Human-Machine Collaboration: Human Sovereignty and Tiered Authorization](#chapter-9-human-machine-collaboration-human-sovereignty-and-tiered-authorization)
- [Chapter 10: Evolution Theory: The Unified Development-Maintenance Flywheel](#chapter-10-evolution-theory-the-unified-development-maintenance-flywheel)
- [Chapter 11: Adoption: The ANE Maturity Model L0–L5](#chapter-11-adoption-the-ane-maturity-model-l0l5)
- [Chapter 12: Metrics and Anti-Patterns](#chapter-12-metrics-and-anti-patterns)
- [Chapter 13: Interaction Modes: The Agent Interaction-Pattern Matrix](#chapter-13-interaction-modes-the-agent-interaction-pattern-matrix)
- [Chapter 14: Interaction Primitives: Composable Minimal Interaction Units](#chapter-14-interaction-primitives-composable-minimal-interaction-units)
- [Chapter 15: Tool Ecosystem: MCP and Capability Integration Specification](#chapter-15-tool-ecosystem-mcp-and-capability-integration-specification)
- [Chapter 16: Multi-Agent Collaboration Protocol](#chapter-16-multi-agent-collaboration-protocol)
- [Chapter 17: Security and Trust Boundaries: OWASP Alignment](#chapter-17-security-and-trust-boundaries-owasp-alignment)
- [Chapter 18: Cost Governance and Context Engineering](#chapter-18-cost-governance-and-context-engineering)
- [Chapter 19: Sublation of Traditional Software Engineering](#chapter-19-sublation-of-traditional-software-engineering)
- [Chapter 20: Organizational Governance and Compliance Alignment](#chapter-20-organizational-governance-and-compliance-alignment)
- [Chapter 21: Fail-Safe and Graceful Degradation](#chapter-21-fail-safe-and-graceful-degradation)
- [Chapter 22: Identity, Namespaces, and Traceability](#chapter-22-identity-namespaces-and-traceability)
- [Chapter 23: Human Factors and Cognitive Engineering](#chapter-23-human-factors-and-cognitive-engineering)
- [Chapter 24: Multi-Tenancy and Memory Boundaries](#chapter-24-multi-tenancy-and-memory-boundaries)
- [Chapter 25: Meta-Specification: Governance and Evolution of the Specification Itself](#chapter-25-meta-specification-governance-and-evolution-of-the-specification-itself)
- [Chapter 26: Conformance Assessment Framework (ANE-CONF)](#chapter-26-conformance-assessment-framework-ane-conf)
- [Chapter 27: Migration and Adoption Path](#chapter-27-migration-and-adoption-path)
- [Chapter 28: Observability System](#chapter-28-observability-system)
- [Chapter 29: Testing Evolving Systems](#chapter-29-testing-evolving-systems)
- [Chapter 30: Applicability Boundaries and Clarification of Common Misreadings](#chapter-30-applicability-boundaries-and-clarification-of-common-misreadings)
- [Chapter 31: Economics and Adoption Decisions](#chapter-31-economics-and-adoption-decisions)
- [Chapter 32: Release Forms and Audience Views](#chapter-32-release-forms-and-audience-views)
- [Chapter 33: Information Grading and Release Gates](#chapter-33-information-grading-and-release-gates)
- [Chapter 34: Specification as Artefact: Single Source of Truth and Deterministic Projection](#chapter-34-specification-as-artefact-single-source-of-truth-and-deterministic-projection)
- [Chapter 35: Multi-Language and Localization Governance](#chapter-35-multi-language-and-localization-governance)
- [Chapter 36: Artefact Naming and Identification Specification](#chapter-36-artefact-naming-and-identification-specification)
- [Chapter 37: Structural Integrity and Post-Projection Verification](#chapter-37-structural-integrity-and-post-projection-verification)
- [Chapter 38: Inter-Organism Protocol (IOP)](#chapter-38--inter-organism-protocol-iop)
- [Chapter 39: Living-System Suites and Composition](#chapter-39--living-system-suites-and-composition)
- [Chapter 40: Evolution Ladder toward AGI Living Systems](#chapter-40--evolution-ladder-toward-agi-living-systems)
- [Chapter 41: Communication Data, Storage and Connectivity](#chapter-41--communication-data-storage-and-connectivity)
- [Chapter 42: Normative Levels and Mandatory Checklist](#chapter-42-normative-levels-and-mandatory-checklist)
- [Chapter 43: Converting Legacy Software into a Living System](#chapter-43--converting-legacy-software-into-a-living-system)
- [Appendix A · Glossary](#appendix-a--glossary)

---

## Executive Summary (One-Page Overview)

> For decision-makers: if you read only one page, read this one.

| Dimension | One sentence |
|---|---|
| **What it is** | ANE is a software engineering paradigm for the age of AI agents, treating software as a "digital living organism" and constraining probabilistic intelligence with a deterministic skeleton. |
| **Core contradiction** | Traditional engineering only knows determinism; AI wrappers only know probability. ANE draws a clear responsibility boundary between them: what can be proven goes to the static layer, what can only be inferred goes to intelligence, with gates isolating the two and humans making the final ruling. |
| **Seven organs** | Skeleton (layered semantic layer) · Cerebellum (local adjudication) · Main Brain (LLM) · Hippocampus (experience memory) · Immune System (dual-track verification) · Self-Repair (minimal repair) · Sovereignty (human authorization). |
| **Three moats** | Cerebellum first (80% of decisions cost zero tokens) · memory promotion (a Main Brain insight becomes a Cerebellum instinct) · dual-track immunity (symbolic + statistical must both pass before release). |
| **Unified development and maintenance** | Running is sensing, sensing is maintenance, maintenance is development, development is evolution — going live is not the end, it is the beginning of life. |
| **Governance foundation** | Compliance alignment (NIST AI RMF / EU AI Act / ISO 42001) · fail-safe (circuit breaker + FMEA) · identity traceability (stable ID + AI-BOM) · human factors · memory boundaries · meta-governance. |
| **Release engineering** | Artefact-based release: the specification derives external views from a single source of truth, with zero process-layer residue; three-tier information grading (N normative / E evidentiary / P process) + release gates make the specification itself "white-box, traceable, and anti-self-deception" first. |
| **Internationalization and artefact governance** | Multi-language governance (source / authoritative translation / glossary / G7 translation fidelity) · artefact naming rules (formal without suffix / development with suffix / English edition) · structural integrity checks (G6: continuous numbering / appendix renumbering / valid anchors), fixing the broken appendix in the formal edition. |
| **Cold start and memory governance** | Seed rules + explore/exploit adaptive switching (6.4) · hardware-topology awareness and adaptive execution optimization (2.3 / 8.5) · domestic regulatory alignment (20.2) · Dual-Fold Collaboration pattern (13.4 / 14.3) · Promotion Audit against memory poisoning (24.3). |
| **Evolution speed and dual-brain collaboration** | Five-step algorithm: delete → simplify → optimize → accelerate → automate, order inviolable (10.4) · execution discipline: structured escalation / same-round failure reporting / high-cohesion fusion / 99% grey release (10.5) · three hard boundaries of the Cerebellum including no speculation (4.4) · hard boundary between the two brains and role-inversion guard (5.3) · NTP two-way channel with four iron laws (5.4) · communication state machine and channel arbitration (5.5) · two-brain extreme states (21.3b). |
| **Model carrier and engineering closure** | Model carrier governance: selection criteria / model card / upgrade-retirement / carrier replaceability (5.6) · prompt asset governance: template versioning + injection guard + frozen glossary interface (18.4) · incident response and blameless postmortem: linking "same-round failure reporting" to promotion (21.5) · substantive ISO 42001 alignment (20.2) · NTP timeout and deduplication parameters (5.5) · three channel-arbitration observability metrics (12.1). |
| **How to adopt** | Start with L2 Cerebellum + L3 memory (greatest benefit, lowest risk); add L4 self-repair only after immunity matures; L5 living systems are a long-term goal. |
| **Inviolable red lines** | Human sovereignty (Axiom 5) · anti-self-deception (silent failures = 0) · the global circuit breaker can stop everything at any time — no efficiency rationale may bypass these. |

**Three-step mantra**: what can be proven goes to the static layer · what is uncertain goes to intelligence · what crosses a red line goes to humans.

---

## Preface: Software Is Life

We discard the traditional notion that "software is a static tool." In the AI era, an excellent software system is a **digital organism with metabolism, immune self-repair, and continuous evolution**.

It is composed of seven organ types working in concert:

- **The Skeleton (layered semantic layer)** is the unshakeable law of physics, determining "what it is";
- **The Cerebellum (local deterministic scheduling layer)** provides high-frequency, zero-cost instinctive reflexes, determining "how it reacts quickly";
- **The Main Brain (LLM agent)** awakens only when facing the unknown and complexity, determining "how it handles problems it has never seen";
- **The Hippocampus (experience storage and retrieval augmentation)** makes every success and failure a permanent memory, determining "how it avoids repeating mistakes";
- **The Immune System (multi-layer quality gates)** treats unproven generation as contamination, determining "how it stays pure";
- **The self-repair engine (minimal semantic-layer repair)** repairs itself in place during operation, determining "how it survives and heals while wounded";
- **Human sovereignty (tiered authorization interaction)** is the higher will it must submit to, determining "whether it should be allowed to evolve".

In this organism, development and maintenance are no longer the two ends of a pipeline, but **the exhalation and inhalation of the same life process**: running is sensing, sensing is maintenance, maintenance is development, development is evolution.

> In one sentence: **the static is its unshakeable bone and blood; the dynamic is its ever-flowing nerves and thought; and memory and immunity make it "itself."**

---

## Chapter 0: Paradigm Positioning and Problem Statement

### 0.1 Three fractures in the industry status quo

| Fracture | Traditional practice | Consequence |
|---|---|---|
| **Determinacy fracture** | AI output goes directly into code or production without static constraints | Hallucination, instability, non-reproducibility |
| **Cost fracture** | Every decision asks the LLM (full-dependency patterns such as chaining and chain-of-thought prompting) | Token explosion, high latency, stalls and timeouts |
| **Lifecycle fracture** | Development–testing–deployment–maintenance is sliced into disconnected pipelines | Rot on arrival; maintenance becomes "debt repayment" |

### 0.2 ANE's position

ANE does not stand at either end of "traditional software engineering" or "AI-wrapper development." It **draws a clear responsibility boundary between the two**:

- whatever **can be proven deterministically** goes to the static skeleton and the Cerebellum — fast, cheap, reliable;
- whatever **can only be inferred probabilistically** goes to the Main Brain and memory — deep, accurate, learnable;
- between the two, **gates** provide immune isolation and **humans** make the final ruling.

### 0.3 Relationship to known concepts (avoid reinventing the wheel)

| Known concept | ANE's absorption and transcendence |
|---|---|
| Neurosymbolic AI | Inherits the "symbolic + neural" fusion idea; ANE further provides **engineered authority grading and a gate responsibility chain** |
| DevOps / DevSecOps / AIOps | ANE is their end-state: operational feedback directly drives development, and the loop is completed autonomously by the living system |
| Reinforcement learning / AutoML | ANE's "mutate–verify–consolidate" is its online version, but strongly constrained by the static skeleton and human sovereignty |
| Retrieval-augmented generation (RAG) | ANE elevates RAG from a "Q&A add-on" to a **memory organ of the living system**, a necessary capability for self-iteration |
| Human-in-the-loop | ANE refines this into **tiered authorization**, balancing safety and efficiency while preventing humans from becoming a throughput bottleneck |

### 0.4 Background, Reading Path, and the "Inspectability Contract"

> For first-time readers. After this section you should be able to answer three questions: why biological metaphors are used, where to start reading, and where to verify any claim.

**Why a "living system" and organs**: traditional software is treated as a machine — repair it after it breaks. AI-native systems behave more like living systems — sensing, adapting, and self-repairing while running. To make this complexity memorable, the specification uses seven organ names as **functional codenames**: Skeleton, Cerebellum, Main Brain, Hippocampus, Immune System, Self-Repair, and Human Sovereignty. They are **engineering roles, not biological assumptions**. Each has one unique responsibility, latency profile, and implementation anchor in Chapter 2, plus a plain-language entry with provenance in Appendix A.0. **No biological premise needs to be accepted** — treat the names as module labels.

**Three background lines**: ① software engineering supplies the static foundation (version control, testing, gates, traceability) — inherited, not rejected; ② AI Agents supply generalized reasoning and natural-language interaction — constrained, not deified; ③ edge and heterogeneous environments supply physical constraints (compute, memory, interconnect) — the skeleton must sense its environment rather than assume unlimited resources. A new paradigm is needed exactly at their intersection.

**Reading path for beginners (about ten minutes)**:

1. Executive summary (one-page overview) — what the whole paradigm says;
2. This section 0.4 + Appendix A.0 plain-language glossary — translate codenames into everyday words;
3. Chapter 1, seven axioms — which red lines cannot be crossed;
4. Chapter 2 organ table + Chapter 14 primitive table — what the system consists of and what actions it can take;
5. Chapter 13 interaction specification — how humans collaborate, trace, and see;
6. Only when implementing: Chapter 31 economics, Chapter 27 migration, Chapter 26 conformance.

**Inspectability contract (a constraint the specification imposes on itself)**:

| Reader's question | Where to look | Guarantee |
|---|---|---|
| "What does this term mean?" | Appendix A (plain explanation + first-appearance provenance + source type) | Exactly one authoritative definition per core term |
| "What does this action do?" | Chapter 14 primitive table (determinism tier + side-effect flag) | Every primitive has name, semantics, D-tier, authorization flag |
| "Can I see this step?" | 13.6 visualization stage list | Every key stage has content, audience, and provenance |
| "What happened afterwards?" | 13.5 interaction logs + Chapter 22 `trace-id` | One `trace-id` links the whole interaction |
| "What is this requirement based on?" | Clause IDs + Chapter 1 axioms + Appendix A.1 | Every normative requirement traces to an axiom or superior clause |

> **If a reader cannot understand something, that is a defect of the specification, not of the reader.** Submit such cases as issues and fix them through the meta-specification process in Chapter 25. All numbers (80%, N ≥ 3, 99%, 1–3 uplinks, D0–D3, L0–L5, G1–G7) are explained in Appendix A.1 with meaning, rationale, source, and adjustment rules. **A number without provenance may not enter a normative clause.**

### 0.5 First Principles: Where Every Design Comes From

> This specification does not accept "the industry does it this way" as a reason. Every axiom, mechanism, term, and number must trace back to one of the following irreducible first principles; anything that cannot must not enter normative clauses.

| ID | First principle | Disciplinary source | ANE designs derived from it |
|---|---|---|---|
| **P1** | What can be proven should be proven; only the unprovable is delegated to inference | Computing theory and formal methods (adopted) | Axioms 1–2, immutable skeleton, deterministic Cerebellum, no guessing at D0/D1, dual-track verification (4.4 / 7.x) |
| **P2** | Intelligence and compute are scarce and must be allocated by deterministic benefit | Resource allocation and economics (adopted) | Cerebellum-first, `budget_hint`, arbitration queueing, Explore→Exploit, rate limiting (3 / 5.5 / 6.4 / 18.1) |
| **P3** | Every decision affecting the future must leave verifiable traces | Auditing and information theory (adopted) | Axiom 6, `attest`, ledger, three log tiers, trace-id replay, no-provenance = contamination (10 / 13.5 / 22.1 / 28.x) |
| **P4** | Final responsibility stays with the actor able to bear consequences — it does not transfer as intelligence rises | Responsibility ethics and governance (adopted) | Axiom 5, tiered authorization, Dual-Fold, Main Brain never holds A, global circuit breaker, human endorsement (5 / 9 / 13.4 / 20.3 / 24.3) |
| **P5** | Without feedback there is no evolution; loop speed determines adaptability | Cybernetics and system dynamics (adopted) | Flywheel, experience promotion, five-step algorithm, same-round failure reporting, 99% grey release, postmortems (10 / 6.3 / 21.5) |
| **P6** | Under uncertainty, fall back to a known safe state; safety precedes efficiency | Safety engineering and defense in depth (adopted) | Stability first, `UnknownSignal`, degradation ladder, one-way tightening, sandbox isolation, circuit breaker (Axiom 7 / 4.4 / 5.4 / 21.x) |
| **P7** | Interfaces must be decoupled from current capability to accommodate stronger intelligence | Evolutionary architecture and open–closed principle (adopted) | Main Brain as capability interface rather than a model, stable roles with replaceable implementations, D-tier by risk not model capability (5.6 / 0.6) |

**Disciplines for using first principles**: ① **Traceability duty** — every new clause must record its P-number and derivation chain in the review record; unlabelled proposals may not enter the body. ② **Conflict arbitration** — P4 (responsibility) > P6 (safety) > P3 (traceability) > P1 (determinism); efficiency and cost may never override responsibility or safety. ③ **No invented principles** — P1–P7 combine established disciplinary foundations; ANE's originality lies in organizing them into executable engineering constraints. ④ **Relationship to appendices** — A.0 source types and A.1 numeric rationales both ultimately rest on these P-numbers. "Because the specification says so" is not a reason; "because P3 requires traceability" is.

### 0.6 Evolutionary Compatibility: Grounded Today, Ready for AGI and Recursive Self-Improvement

> A specification must solve today's problems without blocking tomorrow's paths. **ANE is not a usage manual for one generation of models; it defines the responsibility and evidence boundary that remains valid no matter how intelligent the system becomes.**

| Layer | Current requirement | Compatibility with stronger general intelligence / recursive self-improvement | Provenance |
|---|---|---|---|
| **Interface** | The Main Brain connects through a uniform capability interface; clauses name no specific model | Carrier upgrades or replacements do not change N-layer clauses; stronger capability plugs in | 5.6 · P7 |
| **Authority** | Authorization by D0–D3 risk tier, not by "what the model can currently do" | Higher intelligence does not change permission boundaries; D0 remains untouchable | Ch. 3 · P4 |
| **Improvement** | The flywheel permits promotion and self-repair, subject to immune verification, human signature, and ledger | Recursive self-improvement may recurse only inside gates; it may not modify gates, axioms, or the authorization chain | 24.3 · 25.5 · P4/P6 |

**Four forward-looking disciplines**: ① **Capability-independent** — roles, primitives, and permissions are defined by risk and responsibility, never by current model ceilings, so model upgrades do not rewrite the specification. ② **Conservative defaults** — defaults take the conservative end of ranges; relaxation requires explicit human authorization (the reverse of one-way tightening, see 21.3). ③ **Bounded recursion** — every self-improvement action must be replayable (P3), stay within D0 (P1/P6), leave gates and axioms untouched (P4), and have convergence criteria in resources and time (P2); otherwise it is an unauthorized mutation. ④ **Sovereignty does not decay** — as intelligence, autonomy, and self-improvement increase, human veto, global circuit breaking, and audit intensity increase **in step, never decrease**. Any proposal to "remove human review because the system is now reliable enough" violates P4 and is rejected outright.

> **In one sentence**: this specification is not "how to use today's model" but "the responsibility and evidence boundary that does not expire when the Main Brain is replaced or becomes far stronger." Present feasibility determines how to land it; forward compatibility determines that it is not overturned by the future.

---

## Chapter 1: Core Axioms (Static-Dynamic Duality)

> This chapter is the highest law of the paradigm. All subsequent clauses are expansions of the axioms and must not conflict with them.

### Axiom 1: The static is the foundation, the dynamic is the soul

The underlying logic of software must remain **absolutely static and deterministic** (strong typing, memory safety, state machines, formal provability). AI's generative capacity may act only on surface logic, intent parsing, and code suggestions, and **must never undermine the security of the static foundation**.

### Axiom 2: Stillness within motion, motion within stillness

- **Stillness within motion**: every dynamic generation, refactoring, or execution by AI must be constrained by static rules (gates, consistency checks, regression). Unverified AI output is treated as "contamination."
- **Motion within stillness**: the static foundation must possess adaptive self-repair. When the runtime environment changes, static code can drive AI to quickly find and online-load new optimization patches.

### Axiom 3: Cerebellum first, Main Brain scarce

High-frequency, routine decisions that can be adjudicated locally **must** be completed in the Cerebellum and must not consume the LLM. The Main Brain is a scarce strategic resource, awakened only when local rules and memory cannot resolve an issue, with context compressed to the bare minimum.

### Axiom 4: Memory is the moat

Every success, failure, and rollback must be structured and consolidated. The system achieves self-iteration through memory; AI without memory is merely a stateless repeater, incapable of evolving into a living system.

### Axiom 5: Humans possess inalienable sovereignty

Any evolution that touches the static foundation or the production environment must be explicitly authorized by humans. Human and machine are separated, with clear authority and responsibility. **This axiom cannot be bypassed for any efficiency rationale.**

### Axiom 6: Full-spectrum white box, no silence

What cannot be explained cannot be controlled. The system must provide a globally observable ledger. On encountering an unknown problem it must immediately raise an error, block, and record — never covering it up by altering tests or forging green checkmarks.

### Axiom 7: Stability first, mutation controlled

Evolution of the living system adopts a "mutate–verify–stabilize" dual-track system. Mutation is allowed but must pass immune filtering; failure triggers rollback. Stability always takes precedence over cleverness.

---

## Chapter 2: Architecture Specification: The Seven-Organ Living-System Model

### 2.1 Architecture overview

```mermaid
flowchart TB
    subgraph HUMAN["Human Sovereignty Layer"]
        HUM["Human engineer - veto / tiered authorization"]
    end
    subgraph DYNAMIC["Dynamic Intelligence Side"]
        BRAIN["Main Brain Cortex<br/>LLM agent - deliberation"]
        HIPO["Hippocampus<br/>experience storage - retrieval augmentation"]
    end
    subgraph STATIC["Static Deterministic Side"]
        CEREB["Cerebellum<br/>local rules / state machine / deterministic cost model"]
        IMMU["Immune System<br/>quality gates - dual-track verification"]
        BASE["Layered semantic layer Foundation<br/>static skeleton - self-repair carrier"]
    end
    HUM -->|authorize veto| BRAIN
    HUM -->|adjudicate| IMMU
    CEREB -->|NTP compressed context| BRAIN
    BRAIN -->|candidate proposal| IMMU
    HIPO <-->|retrieve write| BRAIN
    HIPO <-->|experience hit| CEREB
    IMMU -->|verification passed| BASE
    BASE -->|runtime exception report| CEREB
    BASE -->|minimal online repair| BASE
```

### 2.2 Organ responsibilities at a glance

| Organ | English | Core responsibility | Latency | Consumes tokens | Typical implementation |
|---|---|---|---|---|---|
| Skeleton | Skeleton | Deterministic foundation for types, memory, and semantic equivalence | Resident | No | Layered semantic foundation and implementation adaptation layer |
| Cerebellum | Cerebellum | High-frequency scheduling, execution-strategy optimization, local adjudication | Microseconds to milliseconds | No | Local rule base + state machine + deterministic cost model |
| Main Brain | Main Brain | Deep reasoning for unknown, complex problems | Seconds to minutes | Yes (controlled) | On-demand LLM agent |
| Hippocampus | Hippocampus | Experience consolidation and retrieval | Persistent | Small amount on retrieval | Experience vector store + retrieval augmentation |
| Immune | Immune System | Gates, consistency checks, regression, anti-self-deception | Build time / pre-merge | No | Multi-layer quality gates + full regression |
| Self-Repair | Self-Repair | Runtime online repairs and in-place optimization | Runtime | Case-dependent | semantic-layer minimal repair engine |
| Sovereignty | Human Sovereignty | Authorization, veto, goal setting | On demand | No | Tiered authorization interface |

### 2.3 Data and control dual flows

```mermaid
flowchart LR
    subgraph DF["Data Flow DFG"]
        A[Source code / AST] --> B[High-level representation] --> C[Unified semantic layer] --> D[Local scheduling optimization] --> E[Target instructions]
    end
    subgraph CF["Control Flow CFG"]
        F[Exception signal] --> G{Cerebellum solvable}
        G -->|yes| H[Local adjudication]
        G -->|no| I[Wake Main Brain]
        I --> J[Immune verification]
        J --> K{semantic layer hot-fixable}
        K -->|yes| L[Minimal patch]
        K -->|no| M[Escalate to human]
    end
    E -.runtime feedback.-> F
```

> **Target-environment awareness (cf. 8.5)**: The skeleton must be more than logically correct — it must sense its runtime carrier. When high-level representations are lowered to target executable code, and when runtime minimal patches are generated, adaptive prioritization must account for the physical characteristics of the environment (processor capability, accelerator scale, memory and storage characteristics, etc.). The same semantic layer should yield different optimal execution plans on different hardware. This is the architectural anchor for 8.5 "hardware-topology awareness".

---

## Chapter 3: Determinacy Grading: The D0–D3 Authority Spectrum

> This is a core mechanism introduced in v3.0 and retained in v3.1, used to land Axioms 1 and 2 into executable authority boundaries. Each level has a clear statement of "what AI may do."

| Level | Name | Content | AI authority | Change approval |
|---|---|---|---|---|
| **D0** | Physical-law layer | Type systems, memory models, concurrent state machines, cryptographic primitives | **Forbidden to touch**, read-only | Immutable (enforced at build time) |
| **D1** | Skeleton logic layer | Scheduling policies, semantic layer transformation rules, optimization processes | May propose, requires formal equivalence proof | Gate + human review |
| **D2** | Surface logic layer | Business code, glue code, configuration, interface adaptation | May generate, requires full regression pass | Automatic gate release + audit |
| **D3** | Intent and expression layer | Requirement parsing, comments, test case generation, documentation | AI-led, no side effects | Human may review, does not block operation |

**Rule**: AI output may only land at its level of origin or a lower-risk level. Any change jumping directly from D3 to D0/D1 must traverse the Immune System's complete verification chain.

---

## Chapter 4: Cerebellum Specification

> Corresponds to Axiom 3. The Cerebellum is the "muscle memory" of the living system; 80% of routine decisions should terminate here.

### 4.1 Mandatory clauses

- **Clause 4 (Cerebellum First)**: every core system must embed a local Cerebellum module responsible for high-frequency, fast, low-energy local scheduling and logic adjudication. Connecting all logic directly to the LLM is forbidden.
- The Cerebellum must still be able to complete routine D0/D1 adjudication without network access and without an LLM.
- Cerebellum decisions must be explainable, replayable, and auditable.

### 4.2 Cerebellum capability boundaries

| Must have | Strictly forbidden |
|---|---|
| Local rule base and priority matching | Generative free creation |
| State machines and deterministic transitions | Unverified dynamic code execution |
| Deterministic cost models (e.g., execution-strategy optimization) | Direct modification of the D0 foundation |
| Fast retrieval of experience vectors | Silently swallowing unhandleable exceptions (must escalate) |

### 4.3 Engineering anchors

Local execution scheduling and deterministic cost-model engines are a typical implementation of the Cerebellum: across multiple target architectures, adaptive optimization of hundreds or thousands of low-level operations is completed instantly by built-in deterministic cost models and state machines, consuming zero tokens and remaining precise and reproducible.

### 4.4 Absolute determinism of the Cerebellum: three hard boundaries

In engineering terms the Cerebellum must be defined as the **absolute defender of determinism**: it is "compressed historical experience" plus "deterministic cost models grounded in physical law". It recognizes only rules, state machines, and hardware profiles; it makes no value judgments and produces no form of creation.

| Hard boundary | Requirement | How it is judged |
|---|---|---|
| **Offline capability** | With the network cut and the Main Brain entirely unreachable, local rules plus promoted memory must still sustain no less than **80%** of routine transactions | Periodic "disconnection drills": block remote calls, run the full routine suite; the pass rate is the metric |
| **Growable** | Rules are not hard-coded constants; new "muscle memory" may only grow through the Hippocampus's **experience promotion**, and must pass the admissibility criteria (4.5) and climb the distillation ladder (4.6) level by level | Every rule must trace back to its experience source, distillation level, and promotion-audit record (24.3) |
| **No speculation** | When no local rule matches, the Cerebellum **must raise its hand immediately** and throw `UnknownSignal`; guessing, approximate substitution, or "let's just try it" is forbidden | The ledger may contain no record of "a judgment produced with no rule hit"; if one appears, it is contamination |

> **Role inversion guard**: the Cerebellum's ceiling is "deterministically handling the known", not "reasonably handling the unknown". Writing the Cerebellum as a "miniature LLM" consumes tokens and loses determinism at the same time — the most expensive form of regression there is.

### 4.5 Cerebellar experience admissibility

Section 6.3 states that frequently hit experience "may be consolidated into a rule", but never answers what qualifies. Without admissibility criteria, promotion degrades into copying what the Main Brain once said into an if-else branch: token cost looks lower, while a single coincidence is frozen into permanent misjudgment.

An experience may grow into a Cerebellum rule only if it passes all five dimensions at once.

- **【MUST】** Record a verdict for each dimension. If any dimension fails, the experience stays in the Hippocampus for retrieval augmentation — the only legitimate "not yet promoted", never a discard and never a bypass.

| Dimension | Criterion | Pass line | Consequence of failing |
|---|---|---|---|
| **Decidability** | Input features can be computed locally without ambiguity, and feature extraction itself does not call the Main Brain | `decidable` is true | Every hit still needs the brain; promotion buys nothing |
| **Stability** | Independent reproductions under the same signature agree on the conclusion | `stability_reps` ≥ 3 (adjudicated experience: 4.10.1) | An accident is taken for a law; the rule misjudges the moment it ships |
| **Boundary sharpness** | Labelled positive and negative cases exist, and a boundary expression can be written | `boundary_cases` positive ≥ 3, negative ≥ 2 | Near-miss situations cannot be separated; the rule degrades into approximate substitution |
| **Observability of staleness** | An automatically executable staleness probe must be designated | `staleness_probe` is not none | Rot goes unnoticed and the rule becomes a zombie instinct |
| **Net benefit** | Hit frequency × per-call brain cost ÷ rule maintenance cost | `net_benefit` ≥ 1 | The rule costs more than it saves |

> **Observability of staleness is the dimension most often skipped and the most lethal.** A rule whose failure cannot be observed is correct on the day it ships and may be wrong every day after, with nobody knowing. It is therefore written as a hard constraint rather than advice.

- **【MUST NOT】** Promote an experience into a Cerebellum rule when no staleness probe exists, even if hit rate and stability are both high.

Not every experience deserves the Cerebellum. The two lists below are the reference table for promotion review.

- **【MUST NOT】** Promote anything listed in the right-hand column below, regardless of hit rate. Matters that require value judgment are decided only by human sovereignty (Chapter 9).

| May grow into a Cerebellum rule | Must never grow into a Cerebellum rule |
|---|---|
| Parameterized thresholds (timeouts, batching, concurrency ceilings) | Trade-offs requiring value judgment (e.g. "which requirement matters more") |
| Routing criteria (dispatch by feature to a fixed branch) | Conclusions valid only in one context (special cases of a single incident) |
| Error code to disposition mapping | Judgments that depend on the current model's output style |
| Verified operation sequences (with preconditions and rollback points) | Rules whose failure cannot be observed |
| Discriminator boundaries (classification separable by positive and negative cases) | Experience with no positive or negative cases, only "probably" |
| Constant and lookup tables | Rules touching legal, ethical, or human-rights judgment |

### 4.6 The distillation ladder

Experience is not a binary choice between "in the brain" and "in the Cerebellum"; it is distilled level by level. Each step up raises determinism and narrows generality — a trade of generality for determinism, and the traded object must be priced explicitly.

| Level | Form | Executability | Evidence required to promote | Scope |
|---|---|---|---|---|
| **L0** | Free reasoning trace (verbatim) | No; reference for retrieval only | Original record plus lineage | Widest, least reliable |
| **L1** | Replayable trace (input snapshot, tool arguments, assertions) | Replayable, not independently decisive | One successful replay | Wide |
| **L2** | Discriminator (feature expression to branch) | Unit-testable | Positive and negative case sets all pass | Medium |
| **L3** | Operation sequence or state machine (preconditions, steps, postconditions, rollback point) | Executable and rollback-capable | ≥3 independent reproductions plus a passed rollback drill | Narrow |
| **L4** | Constant table (pure lookup, zero logic) | Executable, zero inference | One full cycle at L3 with no exceptional branch | Very narrow |
| **L5** | Compiled into the static baseline | Same status as code | Full L4 regression plus human signature | Narrowest |

```mermaid
flowchart LR
    L0["L0 free trace<br/>reference only"] -->|replay succeeds| L1["L1 replayable trace<br/>reproducible"]
    L1 -->|cases all pass| L2["L2 discriminator<br/>unit-testable"]
    L2 -->|repeats + rollback drill| L3["L3 operation sequence<br/>executable, rollbackable"]
    L3 -->|one clean cycle| L4["L4 constant table<br/>zero inference"]
    L4 -->|regression + human signoff| L5["L5 compiled<br/>static baseline"]
    L1 -.probe alarm.-> L1
    L2 -.probe alarm.-> L1
    L3 -.probe alarm.-> L1
    L4 -.probe alarm.-> L1
    L5 -.probe alarm.-> L1
```

Three iron rules constrain the ladder:

1. **【MUST NOT】Skip a level**: writing an L3 state machine straight from L0 freezes a coincidence into a procedure. Every promotion must carry the passing evidence of the level below (`previous_level_evidence`); when it is missing, the promotion is contamination.
2. **【MUST】Narrow the scope as the level rises**: L3 and above must declare `scope_of_validity`. Beyond that scope the rule is wrong by construction; the higher the level, the narrower the scope allowed.
3. **【MUST】Fall back to L1, not L0**: when a staleness probe fires, the fallback target is the replayable trace rather than the raw text — only replay can tell "the rule is wrong" from "the world changed". Returning to L0 abandons the ability to locate the cause.

### 4.7 Weighted Cerebellum: allowed to propose, forbidden to decide

> Corresponds to Axiom 3 and 4.4. A popular claim says: train the rule base offline into a few tens of megabytes of neural weights, replace the whole if-else tree with one forward pass, and get "milliseconds at zero tokens". The claim holds for **throughput** and fails for **determinism**. This section does not reject it; it cuts it to the only admissible size.

The conflict has to be stated first, because everything below rests on it:

- A forward pass yields a float. **It does not know when it is wrong.** A rule hit lets you ask which rule fired and why; a weight hit lets you ask only what the score was.
- Floating-point reduction order is not unique. The same weights over the same input produce different least-significant bits across SIMD widths or reduction trees, so the result is **not byte-reproducible across hosts**, and replay is a hard requirement.
- Worst of all, it violates no-speculation: a rule that does not exist yields a verdict that looks identical to a rule hit in the ledger. That is exactly the contamination 4.4 uses `UnknownSignal` to stop.

Hence one non-negotiable division of labour: **the weights shrink N candidates to k; the symbolic layer must decide among those k.** The industry calls this "neural propose, symbolic dispose"; in ANE it is the only admissible form.

| Hard boundary | Requirement | How it is judged |
|---|---|---|
| **【MUST NOT】Weight adjudication** | `layer` may only be `RANKING_ONLY`; a `DECISION` value is a role inversion regardless of accuracy | Manifest gate: any `layer` other than `RANKING_ONLY` is rejected (`schemas/paw-1.0.schema.json`) |
| **【MUST NOT】Touch the immovable grades** | `forbidden_scopes` must list both `D0` and `D1`; probabilistic ranking is never the adjudication entry for those grades | Manifest gate: missing either grade is rejected |
| **【MUST】Bit-exact reproducibility** | Quantise to `int8` / `int4` and fix the reduction order to `fixed_sequential` or `fixed_pairwise`; `hardware_native` is unreproducible by definition | Two-host comparison over identical input; the artefact digests must match (`weights.determinism_evidence`) |
| **【MUST】Zero missed candidates** | `false_negatives` must be 0 on the golden set and `recall` ≥ 0.999 | Shadow-equivalence test: the winning rule must appear inside `top_k` |
| **【MUST】A workable fallback** | `fallback` may not be `none`; when a bundle is unavailable, stale, or its tag misses, the implementation must fall back to a purely symbolic full scan | Bundle-outage drill: blocking the weights must not lower the pass rate of routine cases |

The third boundary deserves its own paragraph: **a rule dropped from top-k is a rule the symbolic layer will never know it dropped.** The ranking layer has no "I am unsure" output — it quietly returns k candidates. A missed candidate is therefore not slowness but a **silent wrong answer**, which is the same red line as 4.4.

> **【MUST】Exhaustive fallback switch**: when every candidate inside `top_k` fails symbolic evaluation, the implementation must fall back to a full rule-base scan rather than throwing `UnknownSignal` directly. Reason: a ranking miss and "there is genuinely no rule" are indistinguishable from the outside, and only a full scan separates them.

**PAW is not a new organ but a second form of L5.** The top of the ladder used to have one landing shape; it now forks:

| Form | Landing shape | Explainability | When to use |
|---|---|---|---|
| **L5a tabulation** | Compile-time constant table, perfect hash, decision table | Fully explainable, inspectable row by row | The default; if it fits in memory, choose it |
| **L5b weighting** | Offline-trained micro-weights used only for ranking | Opaque; only a score | Only when the L5a table is large enough to hurt load time or cache hit rate |

The order is **L5a first, L5b second**, not a tie. Weighting solves "the table is too big", not "the rules are too complex"; handing rule complexity to weights trades one opaque thing for another.

- **【MUST NOT】** raise `layer` from `RANKING_ONLY` to `DECISION` on the grounds of higher accuracy. Accuracy is not determinism: 99.9% accuracy means one input in a thousand is quietly judged wrong.
- **【MUST】** bind each bundle to a single `capability` and a single `extractor_id` version. With a multi-purpose bundle and a drifted extractor, the ranking result cannot be attributed.
- **【MUST】** keep a bundle's `review_after` no later than the earliest review date of its source experiences (6.6). Weights age faster than rules — they cannot even say why they are stale.

A conforming bundle manifest (governed by `schemas/paw-1.0.schema.json`, directly admissible to the gate):

```json
{
  "paw_version": "1.0",
  "bundle_id": "paw-semantic-routing-01",
  "capability": "route build-failure signals to candidate triage rules",
  "layer": "RANKING_ONLY",
  "tag_space": {
    "extractor_id": "tagx-buildsig-2.1",
    "tag_bits": 128,
    "collision_policy": "MISS_ON_COLLISION"
  },
  "weights": {
    "format": "int8",
    "size_kb": 3072,
    "reduction_order": "fixed_pairwise",
    "determinism_evidence": "sha256:38f07c18f0f5b5e9b728270c1498622ad5a44b7957846e123ba469f2b265f4e4"
  },
  "shadow_equivalence": {
    "golden_set_digest": "sha256:edcb5343efacefc4d4ca96863e2165449a0fb1b53fc678dea6360f77a3768b6e",
    "top_k": 16,
    "recall": 1.0,
    "false_negatives": 0
  },
  "forbidden_scopes": ["D0", "D1"],
  "fallback": "symbolic_only",
  "owner": "cerebellum-platform",
  "created_at": "2026-12-01",
  "review_after": "2027-06-01",
  "lineage": {
    "source_experiences": ["EXP-BUILD-0041", "EXP-BUILD-0042"],
    "training_ref": "train://paw/semantic-routing/2026-11"
  }
}
```

Note the manifest: `size_kb` is 3 MB and `top_k` is 16 — **that is the size a micro-weight bundle should have.** A proposal claiming that a few tens of megabytes can replace an entire decision tree is usually replacing a tree that should never have been written as a tree.

### 4.8 Semantic extreme tags and the two-stage cache: not recomputing an old problem

> Corresponds to 4.4 and 6.2. Under high concurrency the expensive part is not the verdict but **deciding whether this problem has been seen before**. This section splits that decision in two: a probabilistic stage that blocks the bulk of misses, and an exact stage that confirms equivalence.

A distinction that is routinely blurred: **a digest and a tag are not the same thing.** A digest detects tampering (flip one bit and everything changes); a tag decides equivalence (irrelevant differences must not change it). Using a digest as a cache key turns two semantically identical requests into two distinct ones and drives the hit rate to zero.

A conforming semantic extreme tag satisfies three properties at once:

1. **Determinism**: same input and same `extractor_id` version must yield the same tag. Extraction may not use randomness, timestamps, or iteration over an unordered hash set.
2. **Noise immunity**: differences irrelevant to the verdict — whitespace, comments, identifier renaming, equivalent associativity — must not change the tag. Weak noise immunity makes the cache useless.
3. **Detectable collision**: collisions are allowed but must surface at the exact stage. **"It looks similar, reuse it" is forbidden.**

The two stages:

```mermaid
flowchart LR
    A[New task] --> B["Stage 1: Bloom pre-filter<br/>O(1) existence test"]
    B -->|maybe present| C["Stage 2: exact tag comparison<br/>tag + extractor version + rule-base version"]
    B -->|definitely absent| D["Full First Fit / Best Fit search"]
    C -->|all three match| E["Hit: reuse the candidate set"]
    C -->|any mismatch (incl. collision)| D
    D --> F["Write to cache<br/>（with a version fingerprint）"]
```

**Why may a probabilistic structure be used here but not for adjudication in 4.7?** Because the error is one-sided. A Bloom filter has false positives and no false negatives: a false positive costs one extra exact comparison, and it can never declare a stored problem "never seen" and drop it. **A probabilistic structure that can only make you do extra work, never less work, is admissible inside a deterministic system.** Using one to hand out verdicts makes the error two-sided, which is what 4.7 forbids.

- **【MUST NOT】** reuse an existing verdict on a tag collision. `collision_policy` allows only `MISS_ON_COLLISION` — a collision counts as a miss and re-enters the full search.
- **【MUST】** include at least three elements in the cache key: the tag, the `extractor_id` version, and the rule-base version. A change in any of them invalidates the whole cache.
- **【MUST】** let a cache entry inherit the `review_after` of its source experience; when that experience retires, the derived entries must be cleared in cascade (aligned with the degradation linkage in 24.3 and the right to be forgotten in 24.4).
- **【MUST】** additionally include `baseline_digest` in the cache key — the canonical digest of the baseline bundle's `core_transactions` (see 21.3c). On a baseline rollover, **only a change in `baseline_digest` triggers cascade invalidation**; re-signing, changing the owner, or bumping `issued_at` without changing the core set is not an invalidation condition.

The reason matches the previous clause but is easier to miss: the baseline bundle of 21.3c is the offline subset of rules, and letting cache keep answers keyed on the old baseline means answering a new world with the old floor. A content digest, not `bundle_id` or a version number, is used because a rollover often only re-signs or re-dates the bundle — invalidating on the ID would turn every re-sign into a pointless full cache flush, while invalidating on content clears only when the set of core transactions genuinely changes. This is the same criterion as the previous clause applied to a second component: **cache follows semantics, not labels.**


The third rule is the real incident source: **a rule base updated while the cache stays warm answers the new world with the old rule's verdict.** Nothing errors, nothing alerts; "we changed the rule and it did not take effect" simply becomes an unsolved case.

> **First Fit and Best Fit, correctly related**: First Fit is the **fast filter** (stop at the first slot that satisfies the constraints, which covers the vast majority of routine cases); Best Fit is the **fine adjustment** (choose the cheapest candidate under the cost model, for ample budgets or obvious conflicts). Choosing between them is itself a D2/D3 decision — see 4.9 — but it chooses **how much budget to spend searching**, not **what the answer is**.

### 4.9 Load adaptation and verdict stability: only the budget may vary

> Corresponds to 4.4 and 12.x. A system should of course sense load. But when sensing load slides into swapping the decision logic, reproducibility is gone: the same input gets two answers, one in the morning and one at midnight, and nobody can reproduce either.

A common category error first: **FIFO is not an adjudication policy, it is a queueing policy.** What may adapt is the **budget** (candidate width k, search depth, shadow-comparison sampling rate, uplink wait); what may not adapt is the **decision function** (same input + same rule-base version + same determinism grade → same verdict).

Three non-negotiables:

| Non-negotiable | Meaning | Counter-example (a violation) |
|---|---|---|
| **【MUST NOT】Verdict varies with load** | Load may change how much budget is spent finding the answer, never what the answer is | Best Fit when idle, a looser criterion under load, so the same input flips |
| **【MUST NOT】D0/D1 participate in adaptation** | These grades have no "save some compute" option, only "follow the rule" or "raise a hand" | Degrading a D1 request to heuristic approval under load |
| **【MUST】Record every switch** | Each switch records the trigger metric, threshold, policy id before and after, and the timestamp; replay must be possible | One "system busy" log line that cannot reconstruct which budget was in force |

**Thresholds need hysteresis.** A single threshold makes the system oscillate around it: as soon as load crosses the line it turns conservative, as soon as it drops back it turns aggressive, and real throughput ends up below a fixed policy. The hysteresis band must exceed the jitter of one full request cycle — control-theory common sense that the "dynamic threshold" narrative routinely forgets.

- **【MUST】** export the adaptive state machine as a "policy trace" and archive it with the 4.1 replay. Adaptation without a trace is unauditable.
- **【MUST NOT】** introduce any randomisation under the name of adaptation (jittered backoff excepted, and it must be bounded). Randomisation permanently destroys "same input, same output".

**Quenching an experience: from one success to one hard rule.** The Main Brain solving an unknown problem is one observation; turning it into a Cerebellum rule needs an auditable pipeline, not the phrase "auto-package":

```mermaid
flowchart LR
    A["Main Brain proposes<br/>（uplink → downlink）"] --> B["Land an L0 trace<br/>replayable"]
    B --> C{"≥3 independent reproductions<br/>same verdict AND same reason"}
    C -->|no| H["Stay in the Hippocampus<br/>retrieval only"]
    C -->|yes| D{"Five-dimension admissibility<br/>（4.5）"}
    D -->|any fail| H
    D -->|all pass| E["Emit a promotion bundle"]
    E --> F{"Touches D0/D1?"}
    F -->|yes| G["Human endorsement<br/>scope must cover target_scope"]
    F -->|no| I["Delegated gate decides"]
    G --> J["Regression suite + canary window<br/>（quench）"]
    I --> J
    J --> K["Write into the Cerebellum<br/>with a rollback plan"]
    K --> L["Continuous shadow comparison<br/>（6.6）"]
```

Three steps in this pipeline **cannot be automated**, and the reason matters more than the rule:

1. **Reproductions must use different traces.** Replaying one trace three times is one observation viewed thrice. Each `trace_ref` in `reproductions` must therefore be distinct; the gate rejects duplicates.
2. **The reason must match.** Two reproductions that agree on the verdict but disagree on the reason are a coincidence, not a regularity. `outcome` is `MATCH` only when the same verdict follows from the same reason — the anti-self-deception stance of 7.2 applied to the Cerebellum.
3. **D0/D1 endorsement cannot be delegated.** When `decided_by` is `delegated_gate`, `target_scope` may not contain `D0`/`D1`. A machine may draft the bundle, run the regression and compute the net benefit; **it may not assume a human's responsibility for the immovable grades.**

- **【MUST】** a promotion bundle carries all five: ≥3 independent reproductions, the five-dimension admissibility result, `quench.criteria_passed` true, a regression-suite digest, and a rollback plan reference. Missing any one means unquenched.
- **【MUST NOT】** skip human endorsement under the name of "automatic promotion". A machine may propose; the signature must be human.

A conforming promotion bundle (governed by `schemas/promotion-1.0.schema.json`):

```json
{
  "promotion_version": "1.0",
  "promotion_id": "PRM-BUILD-0042",
  "experience_id": "EXP-BUILD-0042",
  "target_level": "L3",
  "target_scope": ["D2"],
  "reproductions": [
    {"trace_ref": "trace://build/0427/replay-1", "outcome": "MATCH", "observed_at": "2026-11-24"},
    {"trace_ref": "trace://build/0431/replay-2", "outcome": "MATCH", "observed_at": "2026-11-26"},
    {"trace_ref": "trace://build/0438/replay-3", "outcome": "MATCH", "observed_at": "2026-11-29"}
  ],
  "human_endorsement": {
    "endorser_id": "feng-lei",
    "role": "specification-owner",
    "signed_at": "2026-12-01",
    "signature_digest": "sha256:f046a5f5e46a3acbcf8d7605a36db8a5285bb8ce5291914fc02c4a3b78fc3e9d",
    "scope": ["D2"]
  },
  "quench": {
    "criteria_passed": true,
    "regression_digest": "sha256:41edc43088a9a5d5c4c8fe1e41ef9cd10b27c1b3c2b12193d870c3f29093ff0b",
    "canary_window_hours": 168,
    "shadow_compare_rate": 0.05
  },
  "rollback_plan_ref": "runbook://cerebellum/rollback/PRM-BUILD-0042",
  "created_at": "2026-12-01",
  "review_after": "2027-06-01",
  "decided_by": "human"
}
```

Three details each close a real hole: `target_scope` declares only `D2`, so this rule should **never** adjudicate D0/D1 and the gate reports a violation if it appears there; `human_endorsement.scope` must match `target_scope`, since signing for less than the rule decides is overreach; and `shadow_compare_rate` of 0.05 means 5% of live traffic stays cross-checked against the Main Brain — **promotion is not the finish line, it is where monitoring starts.**

---

### 4.10 Cerebellar rule conflict resolution: falsify first, narrow second, adjudicate last

> Relates to 4.5 and 4.6. The ladder says how a rule climbs up; it says nothing about two rules that both climbed and contradict each other. This is a normal stage in a maturing rule base, and it is where self-restraint most often collapses — the most common handling is "the newer one overwrites the older one", which is also the worst.

Conflicts fall into three kinds, because their correct handling differs completely:

| Kind | Symptom | Real cause | Correct handling |
|---|---|---|---|
| **Ghost conflict** | Two rules reach opposite conclusions but rarely hit the same real sample | Signature extraction is too weak; two different problems were collapsed into one | **Fix the signature**, not the rules |
| **Override conflict** | Same signature, same context, opposite conclusions | The rule base contradicts itself; one rule must be wrong | Narrow the scope of validity; adjudicate only if narrowing fails |
| **Domain overlap** | Both rules hit; `scope_of_validity` intersects but signatures differ | The declared scope is too broad | Narrow `scope_of_validity`; both rules can stay |

- **【MUST】** A registered conflict first goes through a ghost test: search real traffic and replay traces under the same signature, and when the intersection of the two sample sets is below the organization threshold, classify it as a ghost conflict and route it to signature repair.

This clause is the hinge of the section, because it explains why most "rules fighting" turns out not to be a problem with the rules: **if two rules share a signature yet describe different facts, what is wrong is not the rules but the feature extraction.** Running a win-loss adjudication on such a conflict uses the verdict to cover a modelling defect, and then freezes that defect into two mutually exclusive hard rules.

**Step two is narrowing, not comparing.**

- **【MUST】** Every override conflict and every domain-overlap conflict is narrowed first: shrink both `scope_of_validity` until they no longer intersect. When narrowing succeeds, both rules stay and the conflict is closed.
- **【MUST NOT】** Allocate scopes by "which rule fires more often". Hit frequency reflects traffic distribution, not correctness; splitting scopes by frequency lets the high-volume path eat the boundary cases.

Failing to narrow means the two rules genuinely cover the same region with opposite conclusions. That is a strong signal of **internal inconsistency in the rule base**, and the handling must be conservative:

```mermaid
flowchart TB
    A[A new experience contradicts an existing rule] --> B{Do same-signature samples intersect}
    B -->|below threshold| C[Ghost conflict: repair signature extraction]
    B -->|they do intersect| D{Can scope be narrowed to disjoint}
    D -->|yes| E[Keep both rules, close the conflict]
    D -->|no| F[Demote both to L1]
    F --> G[Shadow comparison over sandbox replay]
    G --> H{Is the win-rate gap significant}
    H -->|yes| I[Winner re-enters admission per 4.5]
    H -->|tie| J[Both demoted plus human adjudication; the verdict must re-enter admission]
```

- **【MUST NOT】** Run a conflict-adjudication controlled experiment on production traffic. Using real users as a test bed buys a "win rate" at the price of irreversible business loss; adjudication happens in sandbox replay or on offline samples only.
- **【MUST】** A sandbox comparison reports sample size and confidence interval; an insufficient sample is recorded as undetermined, never as a win.
- **【MUST】** On a tie, **both rules are demoted to L1** with a replayable trace kept, and a human adjudicates; the verdict must re-enter the five-dimension admission of 4.5 as a new experience and may not be written straight back to the Cerebellum.

The last clause is the one most often skipped: a tie means **the available evidence supports neither side**. Forcing a human to "pick one" then produces a preference, not a validated rule; writing it straight back bypasses 4.5 and installs a hard rule with zero evidence. Human adjudication supplies **direction**, not an exemption from inspection.

#### 4.10.1 Substitute evidence for adjudicated experience

> Corresponds to the stability dimension of 4.5. The previous paragraph requires the verdict to re-enter 4.5, and 4.5 requires `stability_reps` ≥ 3: an adjudication happens once and can never produce three independent reproductions. The two clauses cite each other and cannot both be satisfied — a real contradiction left open in v0.14.0. Without a substitute path, the previous paragraph is a sentence that cannot be obeyed.

- **【MUST】** Adjudicated experience may substitute `stability_reps` ≥ 3 with full coverage of the disputed corpus: over the `conflict_corpus` of that conflict (the union of both sides' `boundary_cases`), the adjudicated rule's regression count must be 0 and the adjudication trace must be replayable. No other substitution is admissible.

The two kinds of evidence do not prove the same thing, which is why the substitution holds: three reproductions show that an experience was observed repeatedly, while full corpus coverage shows that it does not err where it is supposed to apply. Adjudicated experience never grew out of repeated observation; it grew out of one explicit boundary decision, and demanding three more observations asks it to become a different kind of experience.

- **【MUST NOT】** Use the adjudication path to promote a ghost conflict. A ghost conflict is fixed by repairing the signature (see the opening of this section); sending it to adjudication uses a rule to cover a modelling defect.
- **【MUST】** A promotion bundle on the substitute path declares `evidence_path` = `ADJUDICATION_TRACE` and carries an `adjudication` object; without that declaration the bundle is treated as `REPRODUCTION` and still needs three independent reproductions.

#### 4.10.2 Meta-criteria for evidence paths: what each value proves

> `evidence_path` has two values today, and a third — `CORPUS_REPLAY` (batch replay) — will eventually appear; semantically it sits between reproduction and adjudication. If extension is done by merely "adding a value to the enum", the gate becomes decorative. The right move is to write the **meta-criterion each value must satisfy** first, so extension is constrained by criteria rather than by an enumeration table. This clause does not pre-add an unimplemented value — what is reserved is the rule, not an empty drawer.

- **【MUST】** every `evidence_path` value is registered in the enum of `schemas/promotion-1.0.schema.json` and declared in this specification with three things: ① what it proves (the question its evidence answers); ② which default criterion it relaxes; ③ its **irreplaceable evidence** (if that evidence fails, the path is unavailable). Missing any one is an undefined path and the gate rejects the bundle.

| Value | What it proves | Default criterion relaxed | Irreplaceable evidence |
|---|---|---|---|
| `REPRODUCTION` | observed independently several times under the same signature | none (default path; `stability_reps` ≥ 3 is not relaxed) | ≥3 independent reproductions with agreeing conclusions |
| `ADJUDICATION_TRACE` | it errs nowhere in the corpus it is meant to govern | reproduction count 3→1 (an adjudication happens once) | full `conflict_corpus` coverage + zero regressions + replayable trace |
| `CORPUS_REPLAY` (reserved, unimplemented) | a batch of historical traces yields unchanged verdicts under the rule | independence of reproductions (traces are historical) | corpus-size floor + replay-agreement threshold + version lock |

- **【MUST NOT】** pre-write `CORPUS_REPLAY` into the enum before its implementation in the name of "forward compatibility". A value that can be used but has no criterion is more dangerous than no such path at all — someone will use it.
- **【MUST】** a new value lands together with its semantic interceptor and negative fixture; an enum-only extension with no interceptor is rejected (aligned with the treatment of `DECISION` in 4.7).


A bundle on the substitute path — one reproduction, because the adjudication happened once:

```json
{
  "promotion_version": "1.0",
  "promotion_id": "PRM-BUILD-0051",
  "experience_id": "EXP-CONFLICT-0007",
  "target_level": "L3",
  "target_scope": ["D2"],
  "evidence_path": "ADJUDICATION_TRACE",
  "reproductions": [
    {"trace_ref": "trace://conflict/0417/adjudication-1", "outcome": "MATCH", "observed_at": "2026-11-30"}
  ],
  "adjudication": {
    "conflict_type": "COVERAGE",
    "conflict_corpus_ref": "corpus://conflict/timeout-vs-retry-0417",
    "corpus_size": 128,
    "regression_count": 0
  },
  "quench": {
    "criteria_passed": true,
    "regression_digest": "sha256:6b1f0ac3f5e2d9a7c4b8e1d0f3a6c9b2e5d8f1a4c7b0e3d6f9a2c5b8e1d4f7a0",
    "canary_window_hours": 72,
    "shadow_compare_rate": 0.2
  },
  "rollback_plan_ref": "runbook://cerebellum/rollback/PRM-BUILD-0051",
  "created_at": "2026-12-01",
  "review_after": "2027-06-01",
  "decided_by": "human"
}
```


### 4.11 Missed recall: repair the golden set, not the weights

> Relates to 4.7. "`false_negatives` must be 0" is a statement about the golden set; a real miss in production means **the golden set is incomplete**, not that "the weights need online learning".

The usual impulse is: catch a miss, drop it into the training set, fine-tune the weights in the background. That path has four concrete consequences:

1. **Bit-level reproducibility dies.** `weights.determinism_evidence` describes the weight artefact of one specific version. Move the weights and the evidence is void while new evidence does not yet exist.
2. **Catastrophic forgetting.** A single-example update pushes the decision boundary of neighbouring capabilities aside; older cases start failing and, because they never entered the golden set, nobody knows.
3. **Single-case overfitting.** One sample is not a regularity (the stability dimension of 4.5 requires at least 3 independent reproductions).
4. **Not auditable.** The bundle becomes a living thing that keeps changing; when something breaks, "which version was running" has no answer.

- **【MUST NOT】** Update micro-weight weights online. Any weight change happens at a **version boundary**, accompanied by fresh `weights.determinism_evidence` and a fresh shadow-equivalence verdict.

The correct flow treats a miss as a **golden-set expansion event**:

| Step | Action | Criterion |
|---|---|---|
| 1 Capture | Record input, `top_k`, symbolic-layer verdict, and the rule that was actually right | Produced by the exhaustive fallback switch (4.7), not by luck |
| 2 Attribute | Three-way classification: true miss / weak signature extraction / wrong rule | Only the first kind enters the training set |
| 3 Expand | Add the sample to the golden set with the correct rule and the reason | Golden-set changes carry a version and a digest |
| 4 Retrain | Periodic full retraining, not real time, producing a new bundle | Training set and hyperparameters must be reproducible |
| 5 Admit | The new bundle re-runs all five boundaries of 4.7 plus shadow equivalence | `false_negatives` must still be 0 |
| 6 Canary | Old and new bundles run in parallel with sampling per 6.6 | The old bundle stays rollback-ready |

- **【MUST】** The attribution result of step 2 is written to the ledger. Treating weak signature extraction as a true miss and retraining the weights feeds data to a feature-engineering problem — the weights learn more noise while the defect survives.
- **【MUST】** After the golden set is expanded, a new bundle may not be published while `false_negatives` is non-zero. There is no exception: a ranking layer that misses on known samples misses more in production.

> **Why not learn while running**: in a deterministic system, reproducibility rests on "the same input reaches the same component version". Online learning turns the component version into a function of time, so every investigation runs into "the weights were different then". This is not conservatism; it is the minimum condition for auditability.

## Chapter 5: Main Brain Specification and the Neurotransmitter Protocol NTP

> Corresponds to the latter half of Axiom 3. The Main Brain does one thing: solve unknown, complex problems that neither the Cerebellum nor memory can resolve.

### 5.1 Mandatory clauses

- **Clause 5 (Strategic Awakening)**: the LLM API may be awakened if and only if the Cerebellum encounters a difficulty that neither its local rule base nor its memory store can resolve. Context must be compressed to the bare minimum, transmitting only **feature vectors and error codes**, exchanging extremely low token consumption for advanced intelligence assistance.
- Main Brain output is a **proposal**, not a **command**. It may not bypass the Immune System to land directly.

### 5.2 Neurotransmitter Protocol NTP: base payload

Context transfer between the Cerebellum and the Main Brain must be structured; dumping the full code or logs into the LLM at once is forbidden.

```json
{
  "ntp_version": "1.1",
  "direction": "uplink",
  "signal_type": "UNKNOWN",
  "error_code": "E-CORE-0427",
  "feature_vector": [0.12, -0.88, 0.33, 0.57],
  "context_digest": "sha256:afcd135cddc2ffc17db5c430579ff01cf7d0b648d43685d7b38066c51d1870a3",
  "tried_rules": ["rule_114", "rule_208"],
  "memory_hits": [],
  "constraints": ["D0_IMMUTABLE", "TARGET_ENV_LIMITED"],
  "budget_hint": {
    "max_tokens": 1200,
    "max_latency_ms": 8000,
    "priority": "D1"
  }
}
```

The block above is **valid JSON**: values carry only real data — never enum catalogues, field descriptions, or Chinese/English glosses. All explanations live in the table below. The sample hashes were computed with SHA-256 from fixed sample strings and can be parsed directly.

**Field glossary (every value is traceable)**

| Field | Type | Plain-language meaning | Why it is mandatory | Values / source |
|---|---|---|---|---|
| `ntp_version` | string | Protocol version | Sender and receiver must agree on field semantics | `major.minor`, example `1.1`; defined in 5.2 |
| `direction` | enum | Which way the message travels | One bidirectional channel; the receiver dispatches accordingly | `uplink` / `downlink`; defined in 5.4 |
| `signal_type` | enum | What kind of problem occurred | Lets the Main Brain select the relevant knowledge | `UNKNOWN` / `DEADLOCK` / `PERF_REGRESSION` / `SEMANTIC_CONFLICT`; defined in 5.4 |
| `error_code` | string | The fault's identity number | Pinpoints the fault and enables retrieval of past experience | `E-<domain>-<4 digits>`, example `E-CORE-0427`; generated by the reporter |
| `feature_vector` | number[] | Compressed numeric features | Replaces full context with a few numbers, minimizing tokens | Each item normalized to `[-1, 1]`; dimensionality set by the protocol; produced by the `digest` primitive |
| `context_digest` | string | A fingerprint of the original context, not the original | Verifies consistency without leaking full text | `sha256:<64 hex digits>`; produced by `digest` |
| `tried_rules` | string[] | Local rules already attempted | Prevents the Main Brain from repeating failed paths | Rule IDs; empty means none tried yet |
| `memory_hits` | string[] | Experience records retrieved from memory | Tells the Main Brain which experience is already in play | Experience record IDs; empty means no hit |
| `constraints` | enum[] | Boundaries that cannot be crossed | Any proposal violating them is rejected outright | `D0_IMMUTABLE` (human sovereignty is non-delegable) / `TARGET_ENV_LIMITED`; Chapter 0, D0–D3 |
| `budget_hint.max_tokens` | integer | Maximum tokens allowed for this request | Prevents one request from draining global cost | Positive integer, example `1200`; 5.3 cost-sensitivity clause |
| `budget_hint.max_latency_ms` | integer | Maximum wait before returning | Prevents the request from stalling the main flow | Positive integer (ms), example `8000`; same |
| `budget_hint.priority` | enum | Determinacy class of this request | Determines queuing and preemption order | `D0`–`D3`, example `D1`; Chapter 0, D0–D3 |

**Design intent**: transmit only features, error codes, constraints, and budgets, minimizing token consumption — this is where "using subtraction to counter addition" lands.

### 5.3 Hard boundary between the two brains: neither may live the other's life

If the line between Cerebellum and Main Brain is not nailed down, the system inevitably falls into one of two abysses: **the Main Brain steals the Cerebellum's work** (high-frequency transactions escalated upward — token leakage, exploding latency), or **the Cerebellum forces itself to do the Main Brain's work** (inferring when rules are missing — hallucination straight into the trunk, concurrent deadlock).

| Dimension | Cerebellum | Main Brain |
|---|---|---|
| **Essence** | Compressed historical experience + physical deterministic cost model | Engine of generalized reasoning and pattern recombination: a connector across domains of knowledge |
| **Physical carrier** | Local / edge process | Remote inference service (an LLM is merely its carrier, not the thing itself) |
| **What it handles** | Known, high-frequency, decidable | Long tail, unseen combinations, semantic conflict |
| **Unit cost** | Near-zero tokens, microsecond scale | Expensive and scarce, second-scale latency |
| **Output form** | Deterministic judgment (may land directly) | Candidate proposal / pseudocode (may not land directly) |
| **Primitive authority** | May invoke deterministic primitives and a restricted `patch` (only after immunity) | **Forbidden** to touch side-effecting primitives such as `invoke` / `patch` |
| **Failure mode** | Throws `UnknownSignal` upward | Rejected, timed out, or judged unavailable |

**Three constraints on the Main Brain**:

1. **Never responsible for execution**: it may only produce candidate strategies, pseudocode, or unverified candidate patches. Any channel that "directly modifies production" must not exist (aligned with Axiom 5).
2. **Cost-sensitive**: every awakening must carry and obey `budget_hint` (token ceiling, latency ceiling, priority). Exceeding budget means abort plus a negative sample — not "let's try once more".
3. **Accepts rejection**: having its proposal vetoed by the Cerebellum or rejected by an immune gate is the norm, not an anomaly. Rejection rate is a quality metric, not a defect to be hidden.

> **Decision mantra**: if it can be decided, do not infer; if you must infer, you do not know; if you do not know, escalate — and non-escalation is contamination.

### 5.4 The NTP two-way channel: uplink distress and downlink proposal

What passes between the two brains is not "textual conversation" but **compressed features and hypotheses awaiting verification**. The channel must be bidirectional, asynchronous, and sandbox-protected.

**Uplink (Cerebellum → Main Brain): distress and compressed context**

Trigger conditions (any one of three): no local rule hit (`UnknownSignal`), three consecutive retry failures, or concurrent deadlock / execution-level collapse.

```json
{
  "ntp_version": "1.1",
  "direction": "uplink",
  "signal_type": "UNKNOWN",
  "error_code": "E-CORE-0427",
  "feature_vector": [0.12, -0.88, 0.33, 0.57],
  "context_digest": "sha256:afcd135cddc2ffc17db5c430579ff01cf7d0b648d43685d7b38066c51d1870a3",
  "tried_rules": ["rule_114", "rule_208"],
  "attempt_count": 3,
  "env_profile": {
    "processor_capability": "GENERIC_CPU_V3",
    "accelerator_count": 2,
    "memory_tier": "HBM_2TIER",
    "interconnect": "MESH_2D"
  },
  "budget_hint": {
    "max_tokens": 1200,
    "max_latency_ms": 8000,
    "priority": "D1"
  }
}
```

**Uplink-only field glossary** (shared fields carry the meanings given in 5.2)

| Field | Type | Plain-language meaning | Why it is mandatory | Values / source |
|---|---|---|---|---|
| `attempt_count` | integer | How many local retries have already failed | Escalation is allowed only after the threshold (default 3), preventing token burn on every small disturbance | Positive integer, example `3`; 5.4 trigger conditions |
| `env_profile.processor_capability` | enum | Target processor capability family | A proposal must fit the execution environment without binding to a specific product model | Abstract tier, example `GENERIC_CPU_V3`; Chapter 8, hardware awareness |
| `env_profile.accelerator_count` | integer | Number of available accelerator units | Determines whether parallel or specialized proposals are admissible | Non-negative integer, example `2`; Chapter 8 |
| `env_profile.memory_tier` | enum | Memory and storage tier | Determines whether a proposal's memory assumptions hold | Abstract tier, example `HBM_2TIER`; Chapter 8 |
| `env_profile.interconnect` | enum | Interconnect topology | Determines data-movement cost assumptions | Abstract tier, example `MESH_2D`; Chapter 8 |
| `candidate_hints` | object | Which rules the ranking layer already put first | Lets the Main Brain skip paths the Cerebellum has already ruled out | Optional; see 4.7 |
| `candidate_hints.rule_space_exhausted` | boolean | Whether the Cerebellum scanned the whole rule base or only the top-k | Same symptom, opposite meaning: genuine unknown versus a ranking miss | Decided by the exhaustive fallback switch in 4.7 |

> **`rule_space_exhausted` is the field implementers drop first and should keep last.** Without it the Main Brain cannot tell two situations apart when it receives "no local rule hit": the Cerebellum has never seen this class of problem, or its ranking layer failed to lift the right rule into the top-k. The first calls for an original answer from the Main Brain, the second for a ranking repair — opposite responses to a payload that carries only `UNKNOWN`.

**Downlink (Main Brain → Cerebellum): proposal and intent binding**

```json
{
  "ntp_version": "1.1",
  "direction": "downlink",
  "proposal_id": "p-7f3c",
  "candidate": {
    "format": "SEMANTIC_PATCH",
    "digest": "sha256:51ce14ac8674ef2c7c9a623d9f38160737652ff04fedba92d5fc9f991242676a"
  },
  "confidence": 0.62,
  "rationale_digest": "sha256:c3c4c8e4a969b52d457a33f82caf95781519c7433ad6be072d74a3c89d02cb0d",
  "assumptions": ["ENV_STABLE", "NO_CONCURRENT_WRITE"],
  "budget_spent": {
    "tokens": 980,
    "latency_ms": 5400
  },
  "status": "PENDING_VERIFICATION",
  "rationale_binding": {
    "algorithm": "ANS-1+SHA-256",
    "summary_ref": "sum-9a1e",
    "digest": "sha256:f535948ab4faff07fe8828a6dd2d99040fb0fdd55c06a9cfd7736448b0f38c76"
  }
}
```

**Downlink field glossary (every value is traceable)**

| Field | Type | Plain-language meaning | Why it is mandatory | Values / source |
|---|---|---|---|---|
| `proposal_id` | string | This proposal's identifier | Required for tracking, rejection, and citation | `p-<short hex>`, example `p-7f3c`; generated by the Main Brain |
| `candidate.format` | enum | The representation form of the candidate | Makes explicit that it is **not** an executable artefact | `SEMANTIC_PATCH` / `PSEUDOCODE`; 5.3 |
| `candidate.digest` | string | A fingerprint of the candidate, not its body | The Main Brain never inlines content; the receiver must fetch by digest from the sandbox and re-verify before use | `sha256:<64 hex digits>`; Chapter 8, sandbox build |
| `confidence` | number | The Main Brain's self-assessed confidence | Used for ranking and risk hints, **never for authorization** | Float in `[0, 1]`, example `0.62`; 5.3 |
| `rationale_digest` | string | A fingerprint of the reasoning summary | A human-readable summary may be attached to Fold 1; this field holds only a verifiable fingerprint | `sha256:<64 hex digits>`; Chapter 13, Fold 1 cognitive summary |
| `assumptions` | string[] | Unverified premises the proposal relies on | Lets a reviewer see the proposal's weak points at a glance | Assumption IDs, examples `ENV_STABLE` / `NO_CONCURRENT_WRITE` |
| `budget_spent.tokens` | integer | Tokens actually consumed by this request | Measures Main Brain cost for rate limiting | Non-negative integer, example `980`; 5.5 |
| `budget_spent.latency_ms` | integer | Actual time consumed by this request | Measures Main Brain latency for rate limiting | Non-negative integer (ms), example `5400`; 5.5 |
| `bundle_hint.recommended_form` | enum | The Main Brain's advice on tabulating versus weighting | A second opinion on the hardening form, never a promotion | `L5A_TABLE` / `L5B_WEIGHTS` / `NONE`; see 4.7 |
| `bundle_hint.rationale_digest` | digest | Digest of the reasoning behind that advice | Lets a later reviewer check why tabulation/weighting was suggested | `sha256:` digest produced via ANS-1 |
| `status` | enum | Always "pending verification" | Eliminates any state called "approved by the Main Brain" at the protocol layer | Fixed to `PENDING_VERIFICATION`; 5.4 |
| `rationale_binding` | object | Welding credential between the human-readable summary and this proposal | Prevents "approve A, show B" summary swap | See ANS-1 subsection below |

> **Why the candidate carries only a fingerprint**: if the Main Brain inlined the patch body into the message, a receiver could use it without verification, opening a door for "hallucination straight into the trunk". Transmitting only `candidate.digest` forces the receiver to fetch it from the sandbox and re-verify — this is Axiom 3 ("prove what can be proved") landing in the protocol.

**ANS-1 canonical serialization and digest binding (normative)**

The same object serializes to different bytes across languages (key order, whitespace, Unicode escaping, number format), producing different digests for the same data. Every `*_digest` and `rationale_binding` hash must therefore be computed after **ANS-1 (ANE Normalized Serialization v1)** canonicalization:

1. **Key order**: object members sorted ascending by UTF-16 code units (consistent with RFC 8785 JCS, **referenced**);
2. **No whitespace**: no spaces, indentation, or newlines;
3. **Strings**: only JSON control characters escaped; non-ASCII chars emitted as UTF-8, not `\uXXXX`;
4. **Numbers**: integers in decimal; fixed significant digits for floats, no scientific notation or trailing zeros; non-finite numbers forbidden;
5. **Arrays**: original order preserved, never sorted.

The binding digest input is fixed to five fields: `ANS-1({algorithm, proposal_id, rationale_digest, summary_ref, summary_text_canonical})`, written to `rationale_binding.digest`. **The authoritative text is the canonical English text**; translations must carry `translation_of: summary_ref` and are excluded from binding — otherwise translation drift yields multiple "valid" digests for one proposal.

> **【MUST】** All `sha256:` digests are generated through ANS-1; **【MUST】** the Fold 1 summary carries `summary_ref` and a recomputable binding digest; **【MAY】** translated summaries declare `translation_of`. Machine-readable contract: `schemas/ntp-1.1.schema.json`; runnable tool: `tools/validate_ntp.py` (`validate` for CI, `canonicalize` for ANS-1 output).

> Critical semantics: the downlink payload **is not a command but a hypothesis awaiting verification**. `status` is always `PENDING_VERIFICATION`; there is no such state as "approved by the Main Brain".

**The four iron laws of the channel**

| Iron law | Requirement | Consequence of violation |
|---|---|---|
| **No full context** | Never feed source code, logs, or raw sessions wholesale; they must be compressed by the `digest` primitive into feature vectors, AST summaries, or error-stack digests | Token explosion, uncontrollable latency, runaway cost |
| **Asynchronous, non-blocking** | After an uplink is sent the current task is suspended as `Pending` and the Cerebellum turns to other work; the Main Brain's callback wakes it as an interrupt | The system hangs, throughput collapses to zero |
| **Sandbox isolation** | Downlink artefacts may only be built and dual-track verified in a sandbox or isolated verification environment; never executed directly in production | Contamination enters the trunk, unrecoverable |
| **Mandatory trace** | Every uplink payload, every downlink reply, and whether it was adopted must be written in full to the ledger and memory store | No replay, no promotion, no retrospective |

### 5.5 Communication state machine, channel arbitration, and rate limiting

A controlled two-brain link must traverse the full state machine; no state may be skipped:

```mermaid
stateDiagram-v2
    [*] --> IDLE
    IDLE --> PENDING: uplink distress (suspend task)
    PENDING --> PROPOSAL: downlink proposal received
    PENDING --> UNAVAILABLE: timeout / unreachable
    PROPOSAL --> VERIFYING: sandbox dual-track verification
    VERIFYING --> APPLIED: verified + authorization chain complete
    VERIFYING --> ROLLBACK: verification failed
    APPLIED --> LEDGER: write to ledger and memory
    ROLLBACK --> LEDGER: record negative sample
    UNAVAILABLE --> DEGRADED: cut escalate, fall back to Cerebellum-only
    LEDGER --> IDLE
    DEGRADED --> IDLE
```

| State | Semantics | Forbidden |
|---|---|---|
| `PENDING` | Escalated, waiting; the task yields execution | Busy-waiting; duplicate uplinks for the same signal (must be deduplicated and merged) |
| `PROPOSAL` | Proposal received, not yet verified | Executing the candidate directly |
| `VERIFYING` | Building and dual-track verifying in the sandbox | Skipping regression and passing straight through |
| `APPLIED` | Verified and fully authorized | Writing without a credential |
| `ROLLBACK` | Verification failed; revert and record a negative sample | Silently discarding the failed sample |
| `DEGRADED` | Main Brain unavailable, Cerebellum-only mode | Accepting any mutation-class change during this period |

**Channel arbitration (multiple living systems competing for Main Brain quota)**

When several subsystems or agents raise uplink requests simultaneously, a unified scheduling unit must queue them; none may connect to the remote service on its own:

1. **Urgency first**: D0/D1 anomalies (damage to the skeleton or skeleton logic) outrank D2 business anomalies; D3 generation requests rank lowest.
2. **Budget first**: at equal urgency, order by remaining token quota and latency ceiling; as the quota nears exhaustion only D0/D1 are admitted.
3. **Overflow degrades**: when quota is exhausted, excess requests are forced back to the Cerebellum for conservative rule handling and recorded in the ledger (no queuing, no retry).

**Rate limiting (coupled with cold start in 6.4)**

| Phase | Uplink frequency policy | Purpose |
|---|---|---|
| Explore mode | High-frequency uplink permitted until sample coverage reaches the threshold | Collect long-tail samples quickly and avoid a rule base that idles for long |
| Exploit mode | Strict limiting: per-unit-time quota + cooling window + deduplication of same-source signals | Cut cost; prevent "high-frequency distress" from masking a missing rule base |

> Rate-limit parameters are D1-level configuration and must pass a gate to change; "temporarily relaxing the limit" may not be used as a way around the budget.

**Timeout and deduplication parameters (default ranges; implementations must choose within them and register the choice)**

| Parameter | Default range | Disposition |
|---|---|---|
| Uplink `PENDING` timeout | By D-tier: D0 seconds, D1 tens of seconds, D2 minutes, D3 no real-time wait | Timeout always routes to `DEGRADED` (21.3b); it must **not** be recorded as "Main Brain refused," nor silently retried |
| Same-source merge window | Default: signals sharing error code + environment profile + rule gap are merged | Merging compresses duplicate uplinks only, never discards differing samples; the first sample in the window must be recorded |
| Max uplinks per task | Explore mode relaxed within budget; Exploit mode defaults to 1–3 | Exceeding the cap forces the request back to conservative Cerebellum rules; classify as a "rule gap," not "Main Brain incapable," and count in the rejection rate (12.1) |
| Cooling window | A configurable window between two uplinks from the same source | Prevents high-frequency distress from masking a missing rule base (5.5 / 12.2) |

> Parameter values are E-layer evidence (observable, adjustable), not hard-coded N-layer clauses; but **a missing parameter may never justify skipping timeout disposition** — absent configuration, use the conservative end of the range.

### 5.5b Idempotency key: split brain is two answers, not one key

> Relates to 5.5 and 4.4. The same-source merge window of 5.5 solves **concurrent duplicate uplinks** — a traffic mechanism. This section solves **one event producing two effects** — a correctness mechanism. Treating the two as one thing is the most expensive misunderstanding on this link.

Split brain in this architecture is not "two brains each saying something different" — the Main Brain is an external service that never promised a single replica. The real shape is **one Cerebellum receiving two different proposals for the same problem, with both of them landing**. The defence point is therefore not "how many brains", but "on what basis the landing side considers two executions the same event".

One key cannot carry this, because two kinds of duplication coexist and require opposite handling:

| Duplication | Symptom | Identifier | Correct handling |
|---|---|---|---|
| **One request resent** | Timeout retry, resend after process restart, network jitter | `request_id`: stable, caller-generated, survives restart | Execute once |
| **Two independent requests asking one thing** | Two subsystems hit one defect at once; one task split across two workers | `semantic_key`: digest over the semantic content of the payload | Share the conclusion, but each still verifies |

- **【MUST】** An uplink payload carries both `request_id` and `semantic_key`; when either is missing, the receiver enables no idempotency and no conclusion sharing, treats the request as stateless, and records it in the ledger.

The composition of `semantic_key` is the hinge of the section, because it decides what counts as the same question. It covers every input that changes the answer:

- **【MUST】** `semantic_key` covers, under `sha256:`: `ntp_version`, `signal_type`, `error_code`, `context_digest`, `tried_rules` in sorted order, the rule-base version, the tag-space version, and `bundle_id` when present.
- **【MUST NOT】** Use the concatenation of `context_digest` and `error_code` as `semantic_key`. It drops two inputs that genuinely change the answer: `tried_rules`, since what has already been tried decides what the Main Brain will still suggest, and the rule-base version, since after an upgrade the same defect is a new question. The first causes cross-proposal contamination; the second returns stale answers after an upgrade.

**A cache hit does not mean the answer is still valid.**

- **【MUST】** A replayed proposal carries `cache_age_ms` and **still goes through immune verification** (`VERIFYING` in 5.5). The cache decides whether to ask again, not whether to verify again.
- **【MUST】** Cache validity is bounded by three conditions at once, and any one of them failing means a miss: `bundle_id` changed, `review_after` expired, rule-base version changed.
- **【MUST NOT】** Fill a timeout with a cached conclusion. A timeout is "unknown"; a cache is "once known". Putting the second into the first passes an old answer off as a new one — exactly the shape 4.4 forbids. A timeout always goes to `DEGRADED`.

**Idempotency on the landing side matters more than on the channel**: duplication on the channel wastes tokens at worst; duplication on the landing side changes production twice.

- **【MUST】** The execution side is idempotent on `proposal_id`, falling back to the combination of `semantic_key` and the verdict digest; a second landing request with the same identifier is rejected and recorded, never replayed.
- **【MUST】** At most one `PENDING` may exist per `semantic_key` at any moment; a second uplink attaches to the first and waits, and may not start a second inference. The merge window is best-effort; this clause is the hard guarantee.

**Detecting and handling split brain:**

- **【MUST】** When two different `proposal_id` values under one `semantic_key` have both reached `APPLIED`, the case is split brain: neither result may be used as a basis afterwards, the task returns to `DEGRADED`, and it goes to the human queue.
- **【MUST NOT】** Resolve split brain by letting the later arrival overwrite the earlier one. That is the "newer overwrites older" pattern 4.10 already forbids, reappearing at the channel layer, and it conveniently buries the only question worth investigating: why it was counted twice.

**A registry that does not survive a restart makes this section true only for processes that never crash.**

- **【MUST】** The `PENDING` registry is persisted, written in the same transaction and from the same source as the 5.5 ledger, and unfinished entries are restored by `semantic_key` after a restart. In-memory only is forbidden: it turns the first retry after a restart into a second inference, and every conclusion in this section rests on one question being inferred once.

| Field | Type | Direction | Purpose |
|---|---|---|---|
| `request_id` | string | uplink / downlink echo | Identifies one request, stable across restart, used for execution idempotency |
| `semantic_key` | digest | uplink | Identifies one semantic question, used for conclusion sharing and split-brain detection |
| `cache_hit` | boolean | downlink | Marks the proposal as a replay; a hit never relaxes verification |
| `cache_age_ms` | integer | downlink | Age of the replay; with the three validity conditions it decides usability |

> These four fields are optional in `schemas/ntp-1.1.schema.json` only to keep existing 1.1 payloads valid; **the normative requirement is not weakened** — the conditional hard rules are enforced by `tools/validate_ntp.py`, which rejects a cache hit without `cache_age_ms`, an expired replay, and any attempt to skip verification.

### 5.6 Model Carrier Governance

> The Main Brain is an "engine of generalized reasoning and pattern recombination"; **the specific model is only its physical carrier** (5.3). Since the carrier is replaceable, it must be governed like any dependency — otherwise "replaceable" is mere rhetoric.

- **The carrier may not become an architectural dependency**: no normative clause, primitive chain, or rule may name a specific model; the Main Brain connects through a uniform capability interface, and replacing the carrier may not change N-layer clauses.
- **Six selection criteria (each introduction or replacement must record all six)**: ① task capability coverage (long-tail and unseen combinations); ② latency and throughput (D-tier deadlines); ③ unit cost (within `budget_hint`); ④ reproducibility (deviation band for identical inputs and summaries); ⑤ security and data boundary (auditable output, no cross-tenant leakage); ⑥ exitability (an alternative carrier and a rollback path exist).
- **A model card is mandatory**: record carrier version, training/knowledge cutoff, known biases, supported and prohibited scenarios, evaluation results, and the accountable owner; the card enters version control with the AI-BOM (22.3), and its absence fails the onboarding gate.
- **Upgrades and retirements pass the same gate**: a new carrier must first pass evaluator discipline (29.3) and dual-track verification (Chapter 7), then replace via grey release; the old carrier remains rollback-ready for one cycle before retirement, with reasons and replacement relations recorded.
- **Carrier differences are observable**: record carrier identifier, version, and confidence for every call; when results across carriers disagree, enter the ledger and handle as a conflict (16.3) — never silently pick one.

> Carrier governance (who reasons) and prompt asset governance (how the question is asked, 18.4) are two sides of the same coin; together they determine the credibility and cost of Main Brain output.

---

## Chapter 6: Memory Specification: Hippocampus and Experience Storage

> Corresponds to Axiom 4. Memory is the moat and the source of the living system's "self."

### 6.1 Mandatory clauses

- **Clause 6 (Memory Is the Moat)**: all software must connect to a dedicated experience store. Every success, failure, and rollback must be structured; AI must read past experience through retrieval augmentation and never repeat mistakes.
- Experience unverified by the Immune System is **forbidden to be written** (preventing memory pollution).

### 6.2 Experience Record structure

| Field | Description |
|---|---|
| `signature` | Problem feature vector / error code |
| `context` | Minimal context digest at trigger time |
| `action` | Action taken (rule hit / AI proposal / rollback) |
| `verification` | Gate result, consistency check, regression conclusion |
| `outcome` | success / failure / rollback |
| `lineage` | Provenance chain: which system, which change, who authorized |

### 6.3 Memory lifecycle

```mermaid
stateDiagram-v2
    [*] --> Pending: Capture an event
    Pending --> Stored: Immune verification passed
    Pending --> Discarded: Verification failed anti-pollution
    Stored --> FrequentHit: Retrieved multiple times
    FrequentHit --> FixedRule: Consolidated into a Cerebellum local rule
    Stored --> Decay: Long time without hit or environment change
    Decay --> Reverified: Appears again
    Decay --> Archived: Confirmed invalid
```

> Key mechanism: **experience can be promoted to a Cerebellum rule** (turning a Main Brain insight into a Cerebellum instinct) — the fundamental reason the flywheel becomes ever more token-efficient. But promotion is not a single write: it passes the admissibility criteria (4.5), climbs the distillation ladder (4.6) level by level, and remains subject to review (6.6).

### 6.4 Cold Start and Knowledge Quenching

> Corresponds to Axioms 3 and 4. A living system is born with an empty memory — without initial experience, every problem is dumped onto the scarce and expensive Main Brain. This section specifies how a living system is "born with common sense."

- **Seed Rules**: while the system is at maturity L2/L3, human domain experts may inject a set of immune-verified **initial golden rules** as the Hippocampus's initial memory. Each seed rule must carry its source, applicable scope, verification evidence, and validity period in the ledger; **unverified rules are forbidden**.
- **Explore Mode (mandatory at cold start)**: early in the memory store's life the system is **forced** into Explore mode — proactively raising Main Brain invocation frequency to deliberately cover the unknown problem space and collect diverse samples. This high-frequency invocation is a necessary investment and remains subject to the budget gates of Chapter 18.
- **Exploit Mode**: once the experience store reaches an organization-defined **coverage threshold** (hit rate, sample diversity, rule coverage), the system automatically switches to Exploit mode, prioritizing local rules and sharply reducing Main Brain calls. Thresholds, switch criteria, and switch timestamps must be written to the ledger and be auditable.
- **Premature-convergence rollback**: after switching to Exploit mode, if the hit rate stays below the lower bound, the system must automatically fall back to Explore mode to collect more samples, preventing an "experience cocoon."

| Mode | Trigger | Main Brain invocation | Purpose | Exit condition |
|---|---|---|---|---|
| **Explore** (mandatory cold start) | Empty memory / below coverage threshold, or early L2/L3 | High (deliberate sampling) | Collect samples, discover rules | Coverage threshold reached |
| **Exploit** | Coverage threshold met, hit rate stable | Low (local priority) | Save cost, reduce latency | Hit rate falls below lower bound |

> **Knowledge quenching**: the process by which seed rules and Explore-phase samples are quenched into stable rules after immune verification. It complements natural promotion (6.3) — the former shortens cold start, the latter sustains long-term evolution. Both must pass the same immune verification; "going live quickly" is never grounds to bypass it.

### 6.5 Process memory: structuring what the Main Brain helped with

> Corresponds to Axioms 3 and 4. The record structure in 6.2 captures a *conclusion*; it cannot capture a *process*. The expensive part of the Main Brain is not the answer it gives but **how it ruled out wrong paths**. A memory store that keeps only conclusions throws away the most costly part and keeps the part that expires fastest.

**Conclusions expire; the discriminating power of process does not all expire.** A conclusion is bound to the model version and context of its day; a process is bound to the structure of the problem. After a model upgrade, "this timeout should be 800 ms" may fail, while "this class of problem is decomposed as collect, locate, verify" usually still holds.

One act of Main Brain assistance yields three reusable process assets:

| Asset | Content | Why it is valuable |
|---|---|---|
| **Decomposition skeleton** | The order in which the unknown was cut into known sub-problems | The next problem of the same class can reuse the cut instead of re-planning |
| **Retrieval path** | Which experience entries, evidence, and documents proved useful | The next retrieval can hit them early, shortening context construction |
| **Negative knowledge** | Which paths were tried and why they failed | Fail once, never retry — the cheapest experience per unit cost |

Process memory falls into six kinds, each with a different promotion destination. **Not every process experience can become a Cerebellum rule**:

| Kind | What it captures | Promotion destination | Mandatory extra field |
|---|---|---|---|
| conclusion | The answer the Main Brain gave | L2 / L4, after passing the five dimensions of 4.5 | `brain_meta` |
| procedure | Decomposition order, tool call sequence | L3 operation sequence | `replay_ref` |
| discriminator | What separates two similar situations | L2 discriminator | positive and negative case sets |
| negative | Paths tried and failed, with reasons | **Negative case set only; never a positive rule** | `failure_evidence` |
| elicitation | Which piece of context the Main Brain lacked | **Does not enter the Cerebellum**; improves the uplink payload of 5.4 | none |
| gate | The pattern of rejection the output triggered | L2 pre-check rule | rejection records |

Three disciplines nail the table down:

1. **【MUST NOT】Turn negative experience into a positive rule.** "This path fails" does not mean "another path must succeed". Writing it as a positive rule is textbook over-generalization; negative experience enters the negative case set and is used only for exclusion.
2. **【MUST NOT】Push elicitation experience into the Cerebellum.** It optimizes "asking precisely", not "judging quickly"; its destination is the design of the uplink payload and feature compression strategy (5.4). Forcing it into the rule base only makes the Cerebellum guess the Main Brain's preferences — a role inversion.
3. **【MUST】Land process experience at L1 before discussing promotion.** A "thought process" that cannot be replayed is a story, not experience.

Experience produced with Main Brain assistance must record the brain-side metadata (`brain_meta`): model identifier, prompt version, temperature, retrieval set, token cost, and rejection reason.

- **【MUST】** All six `brain_meta` fields must be present before promotion may be requested. They answer one question: **does this experience belong to the problem, or only to that model?** Without them, a model upgrade leaves the rule neither safe to use nor possible to retire, and the specification treats such experience as inadmissible.

### 6.6 Experience aging, review, and retirement

> Corresponds to Axioms 4 and 6. Promotion without a review horizon installs a set of judgments that never go offline by themselves. They were correct when written and keep judging by inertia afterwards — such rules are zombie instincts, more dangerous than no rule at all, because the error is silent.

- **【MUST】The review horizon is mandatory.** Every experience entering the Cerebellum must declare `review_after`, graded by domain:

| Domain | Default review horizon | Rationale |
|---|---|---|
| Static baseline (D0) related | 365 days | The baseline changes slowly, but a change affects everything |
| Ordinary business rules | 180 days | Business and traffic structure drift with the quarter |
| Fast-drifting domains (external APIs, models, prices, regulation) | 30 days | The external condition is itself a variable |

- **【MUST】Detect staleness actively, never wait for discovery.** Use shadow comparison (`shadow_compare`): at a sampling rate (1% by default, 5% in high-risk domains) send the same input to both the rule and the Main Brain and compare conclusions. Agreement below **95%** triggers review. Sampling rather than full coverage keeps detection cost far below the loss it prevents.
- **【MUST NOT】** Allow a rule past its review horizon, unreviewed, to keep deciding; once found, it is downgraded as an unverified rule.

Review has exactly three outcomes; there is no "let's watch it a while longer":

| Outcome | Meaning | Action |
|---|---|---|
| CONFIRMED | The criteria still hold | Extend to the next horizon |
| NARROWED | The conclusion holds locally, with a tighter boundary | Narrow `scope_of_validity`, downgrade to L2 if needed |
| RETIRED | The criteria have failed | Force back to L1 and remove from the execution path |

- **【MUST】Three failed reviews force retirement**: fall back to L1, keeping the replayable trace for postmortem; a rule with an empty `owner` is treated as pending retirement and may not stay effective merely because nobody manages it.

> This section corrects a common misstatement: promotion is **not** "leaving the Main Brain behind forever", but "leaving it until the next review". The permanent framing erodes the team's ability to doubt a rule, and that ability is the Cerebellum-side counterpart of the immune system.

A complete process-experience record follows. It is gated: the five dimensions, the ladder evidence, the review horizon, and the digest are all machine-checkable.

```json
{
  "experience_version": "1.0",
  "experience_id": "EXP-BUILD-0007",
  "process_kind": "procedure",
  "distill_level": "L3",
  "signature": {
    "feature_digest": "fd-9a1c4e77",
    "error_code": "E-BUILD-0427",
    "scenario": "dependency resolution fails in a clean environment but succeeds with a local cache"
  },
  "context_digest": "ctx-3f81b2",
  "brain_meta": {
    "model_id": "reasoner-large-2026-09",
    "prompt_version": "triage-v7",
    "temperature": 0.2,
    "retrieval_set": ["EXP-BUILD-0003", "EXP-BUILD-0005"],
    "token_cost": 1840
  },
  "admissibility": {
    "decidable": true,
    "stability_reps": 4,
    "boundary_cases": { "positive": 6, "negative": 3 },
    "staleness_probe": "shadow_compare",
    "net_benefit": 2.4
  },
  "scope_of_validity": "single-repository Node.js project whose lockfile was not hand-edited",
  "created_at": "2026-11-23",
  "review_after": "2027-05-22",
  "review_state": "CONFIRMED",
  "owner": "build-platform",
  "replay_ref": "trace://build/0427/replay-4",
  "previous_level_evidence": ["trace://build/0427/replay-1", "trace://build/0427/replay-2"],
  "evidence_refs": ["gate:regression-2026-11-21", "postmortem:INC-2211"],
  "lineage": {
    "system": "build-pipeline",
    "change_ref": "chg-2026-1104",
    "authorized_by": "platform-review-board"
  },
  "experience_digest": "sha256:5326aa0b586b39998ac5027d9c4038cf6cbbac067b7d60a8f2d97ae21bf27e2f"
}
```

The record shows a procedure experience that has passed every criterion: `previous_level_evidence` proves it climbed level by level (no skipping), `replay_ref` makes failure locatable by replay, `staleness_probe` designates the detection mechanism, and `review_after` pins the review horizon. **The purpose of a criterion is not to let experience pass more easily, but to make "whether it should pass" arguable and evidential.**

---

## Chapter 7: Immune Specification: Dual-Track Verification and Anti-Self-Deception

> Corresponds to Axioms 2, 6, and 7. The Immune System is the fundamental guarantee that the living system does not decay.

### 7.1 Mandatory clauses

- **Clause 7 (Absolute Defense / Anti-Self-Deception)**: eliminate all silent failures. On encountering an unknown problem, the system must immediately raise an error, block, and record — never covering it up by modifying test cases or forging green checkmarks. Errors are the nourishment of evolution; falsehoods are poison to software.
- Any code or patch dynamically generated by AI must undergo the harsh interrogation of static gates; only when verified equivalent and error-free may it be merged. **Unverified AI output is equivalent to a viral infection.**

### 7.2 Dual-track verification model

| Track | Verification means | Question answered | Failure consequence |
|---|---|---|---|
| **Symbolic track** | Formal equivalence proofs, multi-path consistency checks, type checking, state-machine reachability | "Is it mathematically/semantically correct?" | Immediate block |
| **Statistical track** | Full regression, fuzzing, shadow run | "Is it correct in actual behavior?" | Immediate block and rollback |

Both tracks **must pass simultaneously** (logical AND); any failure is judged contamination.

### 7.3 Gate responsibility chain

```
AI candidate proposal
   → symbolic track (equivalence / consistency check)
   → statistical track (regression / fuzz)
   → human authorization (if touching D0/D1 or production)
   → allow merge / hot load
   → full-process ledger trail (traceable, replayable)
```

---

## Chapter 8: Self-Repair Specification: The Instant Repair Law of the Semantic Layer

> Corresponds to the latter half of Axiom 2. This is the most distinctive capability of the "living software system."

### 8.1 Mandatory clauses

- **Clause 8 (Instant Repair Law)**: the foundation of the living software system must contain a unified semantic layer. When any runtime exception, performance bottleneck, or logic disorder occurs, the semantic layer must possess an "omniscient view" spanning high-level source and low-level operations, able to perform low-level execution-logic restructuring, hot-patch generation, or optimization directly at the lower level at any time, achieving self-repair with "no restart, no human intervention, and in-place repair at any time."

### 8.2 Why the semantic layer can "repair at any time"

Traditional software: error → crash → downtime → human digs through source → edit high-level language → rebuild → redeploy (extremely long cycle).

semantic-layer-driven: all high-level representations and machine-level executable code ultimately flow through the unified semantic layer, which has a "god's-eye view" and can perform "keyhole surgery" directly at the semantic layer — generating repair patches, adjusting execution paths, and online loading optimizations without touching chaotic source code.

### 8.3 Safety preconditions for self-repair (a direct response to a key risk)

> AI generation + runtime hot repair = superposition of two uncertainties; threefold insurance is required:

| Insurance | Mechanism |
|---|---|
| **Rollbackable** | Establish a checkpoint snapshot before a online repair; automatic rollback on failure |
| **Provable** | The patch must pass symbolic-track equivalence verification |
| **Auditable** | Every hot repair is written to the ledger and experience store for later human review |

### 8.4 Self-repair decision control flow

```mermaid
flowchart TD
    S[Runtime exception / performance bottleneck] --> C{Cerebellum experience hit}
    C -->|yes| R[Local rule repair]
    C -->|no| B[Main Brain generates candidate patch]
    R --> V[Dual-track verification]
    B --> V
    V -->|fail| RB[Rollback + record + escalate]
    V -->|pass| CP[Create checkpoint snapshot]
    CP --> HP[semantic-layer online repair + hot load]
    HP --> W[Write to experience store]
    W --> OK[Self-repair complete - system stronger]
```

### 8.5 Hardware-Topology-Aware Execution Optimization

> Corresponds to 2.3. The same semantic layer does not have the same "optimal" instruction sequence on different physical carriers — repairing without regard to hardware may fix the logic while crippling performance.

- **Mandatory requirement (hardware-topology awareness)**: when generating minimal online repairs or performing adaptive optimization, the semantic layer **must** make adaptive decisions based on the physical characteristics of the current runtime environment, including at minimum: processor capabilities, accelerator core count and type, memory hierarchy and bandwidth, and interconnect and data-access affinity. A "one-size-fits-all" patch sequence on any hardware is forbidden.
- **Profile acquisition**: hardware characteristics must be detected at startup and refreshed on change, and recorded in the observability ledger; when the profile is missing, degrade to a conservative baseline and raise an alert (see Chapter 21 graceful degradation) — never guess hardware capabilities.
- **Cost-model linkage**: the deterministic cost model used for optimization (see Chapter 4 Cerebellum) must take the hardware profile as input when choosing execution scheduling, operation merging, and parallelism strategies; the same patch may yield different variants under different profiles, and each variant must independently pass dual-track verification (Chapter 7).
- **Reproducibility**: each patch variant must record "profile fingerprint → selected prioritization strategy" so that a repair in the same environment can be reproduced and replayed.

| Physical characteristic | Prioritization impact | Degradation when profile missing |
|---|---|---|
| Processor capabilities | Execution-path selection, parallelization path | Conservative baseline capabilities |
| Accelerator core count / type | Parallelism, operator offload decision | Disable offload, host path |
| Memory hierarchy / bandwidth | Data layout, cache blocking | Default blocking parameters |
| Interconnect / memory affinity | Thread binding, data placement | Ignore affinity constraints |

> **Generality statement**: this clause specifies only the paradigm requirement to "sense and adapt to hardware physical characteristics"; it binds to no specific processor capabilities, accelerator architecture, or buildr implementation, and applies to heterogeneous environments from edge devices to data centers.

---

## Chapter 9: Human-Machine Collaboration: Human Sovereignty and Tiered Authorization

> Corresponds to Axiom 5. Humans are not removed, but elevated to the position of "legislator / adjudicator."

### 9.1 Mandatory clauses

- **Clause 9 (Veto Power)**: no AI agent may directly modify main-branch code or issue instructions to production without explicit human authorization. Human and machine are separated, with clear authority and responsibility.
- **Clause 10 (Full-Spectrum White Box)**: all low-level operation mappings, adaptive optimization, and graph reconstruction must provide a global "god's-eye view" ledger. No black box may exist in the living system.

> Note: clause numbering = seven axioms + ten normative clauses, continuous with no duplicates.

### 9.2 Tiered authorization model (breaking the "human bottleneck")

| Authorization level | Trigger condition | Human action |
|---|---|---|
| **L0 automatic** | D3 layer, no side effects (documentation / comments / test generation) | After-the-fact audit only |
| **L1 review** | D2 layer, all gates green, high-confidence experience hit | Batch confirmation / spot check |
| **L2 strong authorization** | Touching D0/D1, production environment, irreversible changes | Explicit double-confirmation approval |

### 9.2b Assigning the D grade: three questions, and any doubt moves it up

> Corresponds to 9.1, 9.2, and 9.4. The authorisation table of 9.2 acts on the D grade, yet the specification never defines what makes something D2. "Irreversible, wide impact, cross-system spillover" is a description, not a criterion; without a criterion, "the grade follows the shape of the consequence" falls back to judgement — precisely what 9.4 forbids.

Three questions, each answered with observable evidence:

| Question | Criterion (must be observable) | "Yes" means |
|---|---|---|
| **Can it be rolled back within seconds** | A one-touch rollback path exists and has been drilled; the median rollback time stays within the organisational threshold | reversible |
| **Can the blast radius be stated as a number** | An upper bound on affected entities (rows / accounts / requests), with its derivation | bounded |
| **Does it cross the trust boundary** | Every affected object sits inside owned accounts, owned clusters, owned data domains | not crossing |

The count of "no" answers sets the grade; **an unanswerable question counts as "no"**:

| "No" answers | Grade | Authorisation |
|---|---|---|
| 0 | D3 | L0 automatic plus after-the-fact audit |
| 1 | D2 | L1 review |
| 2 | D1 | L2 strong authorisation |
| 3 | D0 | L2 plus human sovereignty (9.3 dual confirmation) |

- **【MUST】** The grade records evidence per question with a reference; a "yes" with no evidence counts as "no".
- **【MUST NOT】** Use historical success rate, change frequency, or team seniority as inputs to the grade. They show that nothing went wrong before; they cannot change the shape of the consequence now. 9.4 already forbids them from moving the authorisation level; this clause forbids them from moving the grade.
- **【MUST】** "State it as a number" requires the bound and its derivation; an adjective such as "limited impact" counts as unbounded.

> **Why these three**: they are the three independent dimensions of a consequence — **reversibility** (can it be taken back), **boundedness** (if not, how much can it damage), and **boundary crossing** (is the damage to something you own). None implies another, so none can stand in for another; and precisely because they are independent, the count of "no" answers is a meaningful ordering.

#### 9.2c Two D-grade axes: content classification and consequence grading

> The book has 110 D-grade references (measured: `tools/audit_dgrade.py`, 84 structural / 18 narrative / 8 active verdicts). Chapter 3 grades by **content type** (type system = D0, business code = D2, comments = D3); 9.2b grades by **consequence shape**. These are two orthogonal axes, not two versions of one axis. Without clarification, the same thing gets different grades in two places and the reader concludes the specification contradicts itself.

| Axis | Criterion | When used | Stability |
|---|---|---|---|
| **Content axis** (Chapter 3) | the target is type system / skeleton logic / surface logic / intent expression | build-time default grading, primitive definition table | stable, fixed by object type |
| **Consequence axis** (9.2b three questions) | reversibility / boundedness / boundary crossing | run-time grading of a specific change | varies with concrete context |

- **【MUST】** the content axis gives a **default grade** and the consequence axis applies an **upward correction**: the final grade is the higher of the two. Disagreement between the axes is not an error but information — it says a superficially surface-level content is heavier in consequence on this particular system.
- **【MUST】** disagreement is recorded: content-axis grade, consequence-axis grade, the reason for taking the higher and the evidence reference. Silent upward correction is forbidden, since "take the higher" would decay into a lazy "always pick the strictest".
- **【MUST NOT】** apply 9.2's authorisation action straight from the content axis without passing the consequence axis; "configuration is D2, so L1 review" ignores that some configuration (rate-limit parameters) affects global availability and is hard to roll back within seconds, making its real consequence D1.
- **【MUST】** D-grade annotations in historical audit records, the table of contents and tables are **legacy content-axis references**: they are not recomputed under 9.2b and not retroactively edited — they are records of the wording at the time, and rewriting them corrupts the audit. Recomputation targets run-time verdicts on specific changes only.

> A real divergence: Chapter 5.5 records "rate-limit parameters" as D1 configuration. On the content axis configuration is D2 (surface logic); on the consequence axis rate limiting can affect global availability and is hard to roll back within seconds, so D1 holds. Taking D1 is correct here, but the reason must be written as "upward correction on the consequence axis", not "configuration is simply D1" — the latter would make readers think Chapter 3's taxonomy is wrong.

The recomputation list is produced by `tools/audit_dgrade.py`, which lists active verdict lines for human checking. It is an auditor, not a gate, because editing legacy content-axis annotations is itself forbidden by this clause — automating that would only manufacture damage.


### 9.3 Dual-layer confirmation interaction

- **Judgment layer**: presents the AI's intent, diff, rationale, and verification conclusion for human judgment.
- **Authorization layer**: only takes effect after explicit human approval. Judgment and authorization are separated to eliminate mis-touches.

```mermaid
sequenceDiagram
    participant Sys as Living system
    participant CB as Cerebellum
    participant AI as Main Brain
    participant IM as Immune System
    participant H as Human
    Sys->>CB: Exception signal
    CB->>CB: Attempt local adjudication
    alt Locally solvable
        CB->>Sys: Direct repair L0 audit
    else Unknown complex
        CB->>AI: NTP compressed context
        AI->>AI: Retrieve memory + reasoning
        AI->>IM: Submit candidate proposal
        IM->>IM: Dual-track verification
        IM->>H: Judgment layer diff rationale verification
        H->>H: Authorization layer confirmation
        H->>Sys: Approve deployment / veto rollback
    end
```

---

### 9.4 Approval fatigue: treat fatigue as a risk, not success as a licence

> Relates to axiom four, human sovereignty, and to 9.2. At high frequency a human clicking "approve" hundreds of times a day is normal; once it becomes mechanical clicking, the last line of defence against self-deception is gone in all but name. This section handles that real risk — and the handling is precisely **not** to automate the approval away.

Start by dismantling a popular but wrong inference: **"this D2 operation succeeded 100 times out of 100, so it can be temporarily downgraded to after-the-fact audit"**. That inference conflates two quantities:

- **D2 is defined by the shape of the consequence**: irreversible, wide blast radius, cross-system spillover. It does not come from a historical success rate.
- **A historical success rate only says nothing has gone wrong yet**, while approval exists for the one rare time. Failure number 101 is not lighter because the first 100 succeeded.

Trading consecutive successes for an authorization level is **treating authorization as a credit score**. A credit score necessarily fails in front of long-tail risk: failure is a sparse event, and the larger the sample the more it looks like "never failed".

- **【MUST NOT】** Lower the authorization level of D0/D1/D2 on the sole ground that N consecutive operations succeeded with no silent failure. The level is decided by consequence grading, not by success rate.
- **【MUST NOT】** Replace the explicit approval of any D2 with auto-approval plus a trace. A trace is after-the-fact proof, not prior permission; swapping the two cancels the whole table in 9.2.

What actually relieves fatigue is **lowering the cost of one confirmation**, not reducing the number of confirmations. Three usable levers:

| Lever | Practice | Boundary condition |
|---|---|---|
| **Batch approval** | One human review covers N changes with the same signature, the same parameter family, and the same rollback path | Signatures must be identical; never merge across signatures; one failure inside the batch freezes the whole batch |
| **Revocable window** | After approval, keep a T-minute one-click rollback window during which the decision is not final | Reversible changes only; irreversible changes may not open a window |
| **Sampling review** | After the fact, audit a proportion of already-executed low-risk changes | A floor on the sampling ratio; a suspicious sample triggers rollback and escalation to strong authorization |

All three share one property: **a human can still stop it**. Auto-approval removes exactly that.

**Fatigue itself must be measured, because it is the most dangerous state signal.**

- **【MUST】** The authorization path continuously records four metrics: decision time per approval, consecutive-consent rate, review rejection rate, and approvals per person per day.
- **【MUST】** When the consecutive-consent rate approaches 100% and the median decision time falls below the organization floor, the state is **mechanical clicking**; the system must actively insert friction — require one sentence of rationale, randomly route to a second reviewer, or enforce a cooldown — and **must not** raise the automation ratio in response.

These four are **inverse metrics**: for ordinary metrics higher is better, for these higher is more dangerous. Mixed into the ordinary KPI table of 12.1 they would be read backwards, so they are defined separately.

> **Why no exception for a dynamic trust threshold**: any mechanism that loosens authorization upon good behaviour reinforces itself under pressure. The team lowers the threshold to click less, a lower threshold passes more, and passing more proves the threshold is reasonable. That is a loop with no external brake. ANE welds the brake shut: **the authorization level follows consequence, and follows the human, never statistics.**

### 9.5 Reverse metrics: slow the system down, never score the people

> Corresponds to 9.4 and Chapter 24. 9.4 requires four reverse metrics to be recorded continuously. The moment they attach to a person, a mechanism built to protect people becomes a tool for appraising them — and the hardest kind to argue with, because every number in it is "objective".

- **【MUST】** The four metrics serve exactly two purposes: deciding that a mechanical-clicking state exists and triggering system deceleration (9.4), and evaluating the cost of the authorisation flow itself. They are **forbidden** in individual performance review, ranking, promotion, dismissal, or any personnel decision, and this must be stated in a document employees can read.
- **【MUST NOT】** Provide managers with an entry point that retrieves metrics per person. Metrics are emitted only in aggregate, with a minimum group size N (set by the organisation, never below 5): a group smaller than N emits no value at all, including any "close to the threshold" hint.
- **【MUST】** Retention has an upper bound, no longer than one review cycle, and data is deleted on expiry; in the long run only aggregates survive, plus one boolean — whether deceleration was triggered this cycle.
- **【MUST】** A person may inspect the raw records about themselves; that right may not be delegated to anyone else, and the act of inspection may not be flagged as anomalous or counted in any statistic.

**When the organisation is smaller than the aggregation floor**, the four metrics are not produced at all and only the boolean above remains. This is not a concession: an "aggregate" from which an individual can be reconstructed is more dangerous than no metric, because it wears the clothes of anonymity.

> **Why this has to be a prohibition rather than advice**: the four metrics exist to notice that a person has begun clicking mechanically, and the most natural use of them is to score who clicks fastest. The first protects; the second accelerates. Both use the same data; the only difference is who may read it and what they do with it.

## Chapter 10: Evolution Theory: The Unified Development-Maintenance Flywheel

> Corresponds to the core vision of "development and maintenance as one." Going live is not the end, but the beginning of life.

### 10.1 Six stages of the flywheel

```mermaid
flowchart TB
    A[1 Sense - Perceive<br/>collect runtime exceptions and performance data] --> B[2 Deliberate<br/>Cerebellum first intercepts 80%]
    B --> C[3 Collaborate<br/>NTP wakes Main Brain - human authorization]
    C --> D[4 Verify<br/>immune dual-track - anti-self-deception]
    D --> E[5 Consolidate<br/>write experience to memory store]
    E --> F[6 Repair<br/>semantic-layer online repair]
    F --> A
```

### 10.2 The threefold compounding of the flywheel

1. **Cost compounding**: the thicker the experience store and the more experience promoted to Cerebellum rules → fewer Main Brain awakenings → tokens and latency approach zero.
2. **Capability compounding**: each "mutate–verify–consolidate" exposes the system to more scenarios → faster response to the unknown.
3. **Safety compounding**: gates and experience reinforce each other → false positives decline, false negatives approach zero → the system becomes more trustworthy.

### 10.3 Development is maintenance, maintenance is development

- Traditional: build a building (development), repair it when broken (maintenance) — disconnected, decaying.
- ANE: like a tree, growing (development) while self-repairing (maintenance), in the same rhythm.
- **Running is sensing, sensing is maintenance, maintenance is development, development is evolution.**

### 10.4 Evolution speed: the five-step algorithm (order may not be inverted)

> **Law 1**: the rotational speed of the feedback loop decides the living system's right to survive. Speed is not an efficiency metric but the highest form of moat — for the same insight, whoever closes the loop of sensing → deliberation → verification → consolidation first gets the next round of samples.

When refactoring, optimizing, or generating any code block, a living system **must** follow this order. The order itself is part of the specification:

| Step | Action | What it does | Completion criterion (verifiable) |
|---|---|---|---|
| 1 | **Delete** | Remove pseudo-requirements, dead code, and over-abstraction reserved for an imagined future | Build and full regression green afterwards, with net code volume negative |
| 2 | **Simplify** | Reduce coupling, eliminate duplicate paths, narrow interfaces | Cyclomatic complexity and cross-module dependencies do not rise; interface parameters decrease |
| 3 | **Optimize** | On the simplified structure, prioritize low-level operations and tune the deterministic cost model | Metrics improve with correctness unchanged, and results are reproducible (8.5) |
| 4 | **Accelerate** | Raise concurrent throughput: batching, pipelining, caching, distribution by hardware topology | No new races or shared state; the stress curve is explainable |
| 5 | **Automate** | Only at the end, freeze pipelines, gates, and inspection | Human intervention points can be enumerated one by one |

**Why the order cannot be inverted**:

- **Automating before deleting** = pipelining a rubbish heap. The faster it produces, the thicker the technical debt — and the debt is masked by a "green pipeline".
- **Optimizing before simplifying** = fine-tuning the most complex structure. Optimization gains are eaten by complexity, and equivalence becomes hard to prove.
- **Automating before accelerating** = freezing a serial bottleneck into the pipeline; every later speed-up requires tearing the pipeline apart.

> Relation to the axioms: the five-step algorithm is Axiom 1 (static–dynamic duality) projected onto "evolution actions" — deleting and simplifying contract the static skeleton, optimizing and accelerating expand dynamic capability, and automation only freezes already-verified paths; **it produces no new correctness**.

### 10.5 Execution discipline: structured escalation, same-round reporting, grey release

**1. Structured escalation**

When escalating — to the Main Brain or to a human — the report carries exactly three items: **what the problem is · what has been tried · what is needed next**. Long preamble, emotional narrative, and irrelevant context are stripped. This is both the human-readable form of the NTP uplink (5.4) and the organizational governance of information entropy.

**2. Same-round reporting of failures**

False green ticks, silent failures, unauthorized mutations, and gate bypasses must be reported to the ledger **in the same round they occur**. A system that hides bad news should be judged **contaminated** by its own Immune System and degraded — because an unrecorded failure re-contaminates the memory store in the form of "experience".

**3. High-cohesion fusion**

A call chain that can be fused at the base layer into a high-cohesion module must not be split into a long cross-process microservice chain — every boundary crossing pays serialization, network, and observability overhead three times over. But fusion has hard limits: **D0 skeleton logic may not be smeared into business modules**, and replaceability may not be sacrificed merely to reduce calls.

**4. Automatic grey release**

When confidence reaches **99%**, enter grey release rather than waiting for 100%. Waiting for perfection is indistinguishable from shutting down the feedback loop. Grey release must simultaneously have: a rollback checkpoint, a monotonically tightening degradation path (21.3), and observable success criteria.

> Gates and grey release are not opposites: **the gate decides "may it ship"; grey release decides "how much, to whom"**. If the gate has not passed, grey release is meaningless.

---

## Chapter 11: Adoption: The ANE Maturity Model L0–L5

> Allows the paradigm to be adopted progressively from "vision" rather than all at once.

| Level | Name | Characteristics | Criterion |
|---|---|---|---|
| **L0** | Static workshop | Purely deterministic code, no AI involvement | No AI-generated code enters mainline |
| **L1** | Tool-assisted | AI completes/suggests, humans review everything | AI assistance but no automatic loop |
| **L2** | Cerebellum in place | Local rules intercept high-frequency decisions, zero tokens | Routine decisions bypass the LLM |
| **L3** | Memory loop | Experience store + retrieval augmentation effective | Same class of problem is not re-asked of the Main Brain |
| **L4** | Self-repair running | semantic-layer online repairs + flywheel turning | Runtime repair without restart |
| **L5** | Living system | Unified development-maintenance, controlled self-iteration | Mutate–verify–consolidate fully automated, humans only strategic authorization |

**Adoption path**: starting with L2 (Cerebellum) and L3 (memory) yields the greatest benefit at the lowest risk; L4 (self-repair) may be enabled only after L2/L3 and the immune system are mature.

---

## Chapter 12: Metrics and Anti-Patterns

### 12.1 Key metrics (KPI)

| Metric | Definition | Target direction |
|---|---|---|
| Cerebellum interception rate | locally adjudicated decisions / total decisions | ↑ (target ≥80%) |
| Token-per-decision ratio | average tokens consumed per decision | ↓ |
| Memory hit rate | retrieval-augmented experience hits / Main Brain awakenings | ↑ |
| Experience promotion rate | share of experience consolidated into Cerebellum rules | ↑ |
| First-pass gate rate | share of proposals passing dual-track on the first try | ↑ (reflects Main Brain quality) |
| Self-repair success rate | successful online repairs / attempted online repairs | ↑ |
| Rollback rate | failed rollbacks / total changes | ↓ |
| MTTR | mean time to repair | ↓ |
| Silent-failure count | number of exceptions swallowed without reporting | = 0 (red line) |
| Feedback-loop duration | time from signal generation to completed consolidation | ↓ (core metric of the speed law) |
| Net code-volume change | deleted minus added lines per evolution round | should be negative or near zero |
| Quota exhaustion rate | denied uplinks due to budget exhaustion / all uplink requests | observation item; a spike triggers a rate-limit review |
| Rejection rate | requests forced back to conservative Cerebellum rules / all uplink requests | ↓ a high value indicates a rule gap, not Main Brain incapacity |
| D0/D1 preemption rate | high-priority preemptions / total arbitrations | observation item; audits arbitration fairness (5.5) |
| Promotion quality rate | experiences entering the Cerebellum / all promotion requests | observation item; too low indicates an over-strict criterion or too few samples |
| Process-memory reuse rate | process experiences retrieved again / all process experiences | ↑ the true value measure of process memory |
| Negative-knowledge hit rate | repeated attempts blocked by excluded paths / all repeated attempts | ↑ directly reflects avoided token waste |
| Rule drift rate | rules whose shadow agreement falls below threshold / rules in service | ↓ |
| Zombie-rule share | rules past their review horizon or without an owner / rules in service | = 0 (red line) |
| Ranking miss count | golden-set cases whose winning rule fell outside `top_k` / all golden-set cases | = 0 (red line; a miss is a silent wrong answer, 4.7) |
| Collision-reuse count | verdicts reused across a tag collision / total hits | = 0 (red line; 4.8) |
| Verdict-drift events | same input receiving different verdicts under different load / total decisions | = 0 (red line; 4.9) |
| Policy-switch frequency | adaptive budget switches / unit time | observation item; a high value indicates missing hysteresis |
| Weight coverage | requests ranked by micro-weights / all Cerebellum requests | observation item; acceptable only while missed candidates stay at zero |

> **【MUST】 Boundary between this section's KPIs and the reverse metrics**: the four reverse metrics of 9.4 (authorisation decision latency / consecutive-approval rate / review-rejection rate / per-person daily count) are defined in 9.4 and their use is constrained in 9.5; they are **not part of this section's KPIs and must not be merged into this table**. The two kinds of number are opposite in nature: this table measures **system correctness** (red lines such as missed candidates and silent failures), while reverse metrics measure **whether the authorisation flow is turning a person into a mechanical clicker**. Placing them side by side invites the reader to apply the KPI intuition of "higher is better / lower is better" to reverse metrics — yet a high consecutive-approval rate is precisely a warning sign, not an optimisation target. No implementation may co-display the two on one dashboard, combine them into one score, or alarm them with a single threshold.

### 12.2 Anti-pattern list (explicit "don'ts")

| Anti-pattern | Harm | Correct practice |
|---|---|---|
| Dumping full context into the LLM | Token explosion, high latency | Use NTP to transmit features and digests |
| AI directly modifying main branch / production | Bypassing sovereignty and immunity | Tiered authorization |
| Silent failure / fake green checkmark | Hides problems, system decays | Immediate error, block, record |
| Unverified experience written to store | Memory pollution, negative flywheel | Write only after immune verification |
| Hot update without snapshot | Non-rollbackable, disaster risk | Checkpoint + automatic rollback |
| Omni-LLM (no Cerebellum) | Stalls, burns money, unreliable | Cerebellum first |
| Unexplainable black box | Uncontrollable, untrustworthy | Full-spectrum white-box ledger |
| Unlimited rule-base growth | Cerebellum degenerates into a new monolith | Experience promotion + decay archiving |
| Automating before simplifying | Pipelines technical debt; green ticks mask decay | Five-step algorithm order (10.4) |
| Masking a missing rule base with high-frequency distress | Hollow Cerebellum; cost rises linearly with traffic | Rate limiting + attributing misses to rule gaps (5.5) |
| Cerebellum forcing a guess (answering without a rule) | Hallucination into the trunk, unreplayable | Throw `UnknownSignal`; no approximate substitution (4.4) |
| Level skipping (writing an L0 trace directly as a state machine) | Freezes a coincidence into a permanent procedure, with no replay evidence to correct it | Climb the ladder level by level with evidence (4.6) |
| Recording conclusions without processes | After a model upgrade the experience is neither safe to use nor possible to retire | Record process memory and brain-side metadata (6.5) |
| Promoting once and forever | After drift the rule misjudges silently, worse than no rule | Review horizon + shadow comparison + three outcomes (6.6) |
| Turning negative experience into a positive rule | Over-generalization: "this path fails" misread as "another must succeed" | Negative experience enters the negative case set only (6.5) |
| Weights deciding directly (`layer` other than `RANKING_ONLY`) | Replaces decidable rules with floats; a wrong verdict is unexplainable and unreproducible across hosts | Weights rank, the symbolic layer decides (4.7) |
| Reusing a verdict after a tag collision | Answers B with A's answer — a silent misjudgement with no alert | A collision is a miss; re-enter the full search (4.8) |
| Swapping decision logic when load rises | Same input, different verdict; incidents become unreproducible | Adjust budget, never the decision; D0/D1 excluded (4.9) |
| Replaying one trace N times as N reproductions | One observation counted as N pieces of evidence | Reproductions must use distinct traces with matching reasons (4.9) |

---

## Chapter 13: Interaction Modes: The Agent Interaction-Pattern Matrix

### 13.1 Four dimensions of interaction

Any AI-native interaction can be classified along four axes:

| Dimension | Values | Description |
|---|---|---|
| **Tense** | synchronous / asynchronous / streaming | whether the request blocks and whether results return incrementally |
| **Direction** | human→machine / machine→human / machine→machine / machine→tool | relationship of interacting subjects |
| **Autonomy** | suggestion / semi-automatic / fully automatic (subject to authorization) | corresponds to tiered authorization L0–L2 in Chapter 9 |
| **Persistence** | stateless single-shot / stateful session / long-term memory | boundary across which state persists |

### 13.2 Ten standard interaction patterns (Interaction Patterns)

| Pattern | Core idea | Position in ANE | Risks and constraints |
|---|---|---|---|
| **Chain** | steps executed in sequence | Cerebellum deterministic pipeline | single-point failure must be rollbackable |
| **Routing** | dispatch by feature to different branches | Cerebellum routes by D0–D3 grading | routing criteria must be explainable |
| **Parallelization** | independent subtasks concurrently | Main Brain batch reasoning / multi-track verification | result aggregation must be deterministic |
| **Planning** | decompose a goal into a multi-step plan | Main Brain handles unknown complexity | plan must be shown in the judgment layer |
| **Reflection** | producer + reviewer dual agent | corresponds to the Immune System's "critic" | reviewer must not endorse itself |
| **Tool Use** | affect the external world via tools | see the MCP specification in Chapter 15 | least privilege + pre-call authorization |
| **Retrieval-Augmented Generation (RAG)** | retrieve first, then reason | Hippocampus experience reading | retrieval must carry access control |
| **Multi-Agent Collaboration** | role division, shared memory | see Chapter 16 | must be protocolized, no private chats |
| **Human-in-the-Loop (HITL)** | humans adjudicate key decisions | Human Sovereignty layer veto | avoid making humans a bottleneck |
| **Event-Driven Architecture (EDA)** | state change as event, subscribers respond | flywheel's sense–self-repair chain | events must be traceable and replayable |

### 13.3 Interaction pattern selection criteria

- **Use the Cerebellum when possible, not the Main Brain**: chain/routing first; planning/reflection only at D2/D3.
- **Synchronous when possible, not asynchronous**: async only for long tasks; but self-repair and production changes must go through an auditable async event chain.
- **Stream when possible**: human-facing output should stream first to reduce perceived latency, but streamed content is not considered a verified conclusion.
- **Any side effect must be explicit**: all tool calls and state writes must carry authorization credentials and provenance identifiers.

### 13.4 Dual-Fold Collaboration

> Corresponds to Axioms 5 and 6; it is the mandatory formalization of the "dual-layer confirmation interaction" of 9.3 at the human-machine interface. It defines the standard structure of "how the machine presents its judgment to the human, and how the human writes intent back to the machine."

The human-machine collaboration interface **must** present two semantically isolated "folds"; mixing cognition and authorization in a single layer is forbidden.

| Fold | Name | Direction | Core payload | Determinacy level |
|---|---|---|---|---|
| **Fold 1** | Judgment Fold | machine → human | **Cognitive Summary**: AI intent, candidate actions, diffs, evidence, verification conclusions, risk warnings | D1–D3 (not directly executable) |
| **Fold 2** | Authorization Fold | human → machine | **Intent Binding**: the human binds approval/denial to one specific candidate action as a credential | D0 (human-made, machine cannot sign on its behalf) |

**Mandatory pattern rules**:

- **Folds cannot be merged**: Fold 1 only presents and explains, and may not trigger side effects; Fold 2 only carries human deterministic intent and may not be auto-generated by AI. Any automatic landing that bypasses Fold 2 is a violation of Axiom 5.
- **Summary must carry evidence**: a cognitive summary must simultaneously give its evidence chain (retrieved experience, evidence, verification results), never a bare conclusion — "seeing the reasons" is the prerequisite for humans exercising sovereignty.
- **Binding must be precise**: an intent binding must point to one specific candidate action in Fold 1 (action ID + parameters + target environment), preventing "approve A, execute B."
- **Full traceability**: every unfold, summary, binding, and denial in the two folds is written to the ledger with an `attest` credential for replay audit.

**Machine-readable binding of the Cognitive Summary (linked to 5.4)**

A Fold 1 summary is not merely human prose; it is simultaneously a verifiable credential. Minimal structure:

```json
{
  "summary_ref": "sum-9a1e",
  "proposal_id": "p-7f3c",
  "rationale_digest": "sha256:c3c4c8e4a969b52d457a33f82caf95781519c7433ad6be072d74a3c89d02cb0d",
  "summary_text_canonical": "Local rules did not hit; apply the semantic-layer patch in the sandbox and decide after dual-track verification.",
  "evidence_refs": ["exp_077", "run_2048"],
  "risk_codes": ["D1_ENV_UNVERIFIED", "MEMORY_HIT_LOW"],
  "binding_digest": "sha256:f535948ab4faff07fe8828a6dd2d99040fb0fdd55c06a9cfd7736448b0f38c76",
  "translation_of": null
}
```

- **【MUST】** `binding_digest` is recomputed per 5.4 ANS-1 rules over `algorithm + proposal_id + rationale_digest + summary_ref + summary_text_canonical`; the verifier recomputes from the ledger payload and refuses to display a mismatch.
- **【MUST】** `proposal_id` and `rationale_digest` match the downlink payload verbatim; summary text may not be edited independently of its binding.
- **【MAY】** Non-English summaries declare `translation_of: "sum-9a1e"` and are excluded from binding.

Thus "understandable" and "not swapped" are guaranteed by one credential — the text a human reads is exactly the text the machine signed.

> This pattern is the confluence of "full-spectrum white box" (Axiom 6) and "human sovereignty" (Axiom 5) at the interaction layer: Fold 1 ensures humans **understand**, Fold 2 ensures humans **decide**.

### 13.5 Interaction Traceability: Log Form and Replay

> **Do we need logs? Yes — but not raw chat transcripts.** What interaction traceability needs is a **structured interaction event log**: the minimum facts sufficient to reconstruct responsibility and decisions — replayable without leaking privacy or token overhead.

**Three log tiers (distinct duties; never mixed)**

| Tier | Records | Retention | Audience |
|---|---|---|---|
| **L1 Audit log** | Who, when, on what evidence, which primitive was requested, who authorized, the outcome, and which clause was applied | Immutable, guaranteed delivery, long-term | Auditors, governance committee, regulators |
| **L2 Runtime log** | Latency, hit rate, tokens/cost, failures and retries, environment profile | Sampled, short-term | Developers, operations |
| **L3 Decision summary** | One human sentence: "what happened, why, who approved, how to undo" | Same lifecycle as L1 | Human operators, business stakeholders |

**Minimum L1 fields (one record per event)**

| Field | Plain meaning | Why mandatory |
|---|---|---|
| `trace-id` | Unique identifier of this interaction | Links scattered records into one complete story (22.1) |
| `seq`, `ts` | Position in the primitive chain; timestamp with timezone | Reconstructs order; aligns with incident timelines |
| `actor` | Initiator: human / organ / agent (stable ID) | Establishes accountability |
| `primitive` | Which interaction primitive was called (14.2) | Records the actual action |
| `payload_digest` | Digest/hash of the payload, never the raw text | Verifiable, private, compact |
| `evidence_ref` | Experience ID / rule ID / clause ID relied upon | **Answers "on what grounds"** — the core of traceability |
| `authorization` | Intent-binding credential from Fold 2 | Proves the side effect was explicitly approved |
| `result` | Success / failure / rollback / degradation + reason code | Bad news must be recorded (10.5) |
| `prev_hash` | Hash of the previous record | Chains records so tampering breaks the chain |

**Four traceability disciplines**: ① **No bulk capture** — raw conversations, source code, and full logs never enter L1; store digests and references (5.4 / 18.2). ② **Provenance required** — a record without `evidence_ref` is an "unfounded decision" and counts as contamination. ③ **One-click replay** — given a `trace-id`, reconstruct the full chain from `observe` to `attest` with input digests, evidence, and authorizations (28.1). ④ **Logs are not gates** — writing a log does not mean the action was correct; verification still belongs to the Immune System (Chapter 7). Treating "recorded" as "verified" is a classic false green tick.

> **Logs are evidence** (28.2): L1 directly supports compliance proof (20.2), incident postmortems (21.5), and promotion audits (24.3). **An interaction without logs has no evidence of ever having occurred.**

### 13.6 Visualization Stage List: What Must Be Visible

> Visualization is not decoration; it is the entry point for sovereignty. Rule: **every stage that affects "should a human approve this, and can we question it later" must be visualized; everything visualized must drill down to a `trace-id`.**

| Stage | Audience | What must be shown | Why | Provenance |
|---|---|---|---|---|
| ① Observe | Operations / developers | Current state digest, anomaly signals, impact scope | Early detection; no silent failures | 14.2 · 28.1 |
| ② Classify / Digest | Human operator | Cognitive Summary (Fold 1): intent, candidates, evidence, conclusions, risks | Understanding precedes approval | 13.4 · 5.4 |
| ③ Authorize | Human sovereignty | Intent Binding (Fold 2): action ID, parameters, target, impact, undo entry | Prevents "approve A, execute B" | 9.3 · 13.4 |
| ④ Uplink | Human / cost owner | Why escalation occurred, tried rules, budget, environment digest | Cost transparency; detects masking of rule gaps | 5.4 · 5.5 · 18.1 |
| ⑤ Verify | Developers / auditors | Dual-track results item by item, gate pass/fail reasons, evidence chain | Trust comes from evidence | Ch. 7 · 26.3 |
| ⑥ Apply / Rollback | Operations | Before/after diff, rollback point, active version | Every side effect is reversible | Ch. 8 · 21.1 |
| ⑦ Repair / Postmortem | All stakeholders | Event timeline, root cause, repair action, review date | Incidents become experience | 21.5 |
| ⑧ Promotion | Governance committee | Experience source, N independent reproductions, endorser signature, relevance check | Prevents poisoning and inbreeding | 24.3 |

**Three hard constraints on visualization**: conclusions and evidence on the same screen (otherwise Axiom 6 is violated); every item drills down to digests, evidence IDs, and `trace-id` (otherwise it is a promotional chart, not observable evidence); accessibility — no information conveyed by color or sound alone, with text alternatives and keyboard access (extending 23.2).

### 13.7 Interaction Friendliness Criteria

> Friendliness is not "pretty UI" but **the ability to use the system safely without guessing**. ANE turns friendliness into checkable clauses rather than aesthetic preferences.

| Criterion | Requirement | Checkable evidence |
|---|---|---|
| **Understandable** | Plain explanation on first use of a term; no bare internal codenames in UI; every term searchable in Appendix A | 100% glossary coverage (A.0) |
| **Predictable** | State what will happen, its scope, and whether authorization is needed before execution | Fold 1 cognitive summary (13.4) |
| **Reversible** | Every side effect has a rollback point and a human-triggered undo entry | Rollback-point field in L1 (13.5) |
| **Timely feedback** | Visible states: pending / verifying / applied / rolled back; timeouts reported, never silent | Communication state machine (5.5) |
| **Not overwhelming** | Show only 3–5 key items at a time; details on drill-down; tiered alerts | 23.2 alert governance |
| **Accessible** | No single-sensory dependency; text alternatives; keyboard access; zoomable | 13.6 visualization constraints |
| **Accurate wording** | No "AI has decided"; consistently "AI proposes, you approve/deny" | Axiom 5 human sovereignty |

> **Definition of beginner-usable**: an interface satisfying all seven criteria needs no extra training for safe operation.

---

## Chapter 14: Interaction Primitives: Composable Minimal Interaction Units

### 14.1 Primitive layering

```mermaid
flowchart TB
    subgraph P["ANE Interaction Primitives - 5 groups 14 primitives"]
        direction TB
        A["PERCEIVE group<br/>observe - retrieve - digest"]
        B["DELIBERATE group<br/>classify - decide - plan"]
        C["ACT group<br/>invoke - generate - patch"]
        D["VERIFY group<br/>prove - regress - attest"]
        E["CONSOLIDATE group<br/>write - promote - decay"]
    end
    A --> B --> C --> D --> E
    E -.experience feedback.-> A
```

### 14.2 Primitive definition table

| Group | Primitive | Semantics | Determinacy level | Composable |
|---|---|---|---|---|
| Perceive | `observe` | collect runtime signals and exceptions | D0 | Yes |
| Perceive | `retrieve` | retrieve relevant memories from the experience store | D1 | Yes |
| Perceive | `digest` | compress raw context into a feature digest | D1 | Yes |
| Deliberate | `classify` | grade the problem by D0–D3 | D0 | Yes |
| Deliberate | `decide` | Cerebellum local adjudication or escalation to Main Brain | D1 | Yes |
| Deliberate | `plan` | generate a multi-step action plan | D3 | Yes |
| Act | `invoke` | call an external tool (under MCP contract) | D2 | Yes |
| Act | `generate` | generate code/text/patch draft | D3 | Yes |
| Act | `patch` | land a minimal modification in the semantic layer | D1 | No (verification prerequisite) |
| Verify | `prove` | symbolic-track equivalence proof | D0 | Yes |
| Verify | `regress` | statistical-track regression verification | D0 | Yes |
| Verify | `attest` | generate an auditable credential and write to ledger | D0 | Yes |
| Consolidate | `write` | write an experience record (after verification) | D1 | Yes |
| Consolidate | `promote` | promote experience to a Cerebellum rule | D1 | No (requires high confidence) |
| Consolidate | `decay` | experience decay and archiving | D1 | Yes |

### 14.3 Primitive composition rules

1. **Type consistency**: primitive output types must match downstream input types (feature vectors, credentials, patches, judgments).
2. **Side-effect isolation**: `invoke`/`patch` are side-effect primitives and must carry an `attest` credential in pairs.
3. **Verification cannot be skipped**: before any `patch`, there must be passing records of `prove` and `regress`.
4. **Escalation is traceable**: the jump from `generate` (D3) to `patch` (D1) must leave a complete primitive chain for replay audit.

**Primitive encoding of Dual-Fold Collaboration (cf. 13.4)**: Fold 1's "cognitive summary" is produced by the `digest → retrieve → prove/regress` combination, stopping at `attest` (evidence credential) without landing; Fold 2's "intent binding" is a human-in-the-loop deterministic authorization write whose product is a credential bound to a specific action, after which `invoke`/`patch` is permitted. Thus a complete controlled chain is:

```
observe → digest → retrieve → decide(candidate) → prove+regress
        → attest(Fold 1 cognitive summary) → [human intent binding] → invoke/patch → attest(Fold 2 authorization) → write
```

> Key constraint: `attest` appears once in each fold with different semantics — the former is "machine self-attests evidence," the latter is "human grants authority"; the absence of either is a bypass of the dual-fold pattern.

> NTP (Neural Transmitter Protocol) is essentially the standardized payload format of the `digest → decide → plan` primitive group.

---

## Chapter 15: Tool Ecosystem: MCP and Capability Integration Specification

### 15.1 Why a standard protocol rather than private glue is mandatory

Private tool integration leads to semantic fragmentation, hidden risk surfaces, masked failures, and an inability to accumulate an ecosystem. ANE requires tool integration to go through a **contractual protocol layer**, unifying capability discovery, permission negotiation, and audit tracing.

### 15.2 Three-part architecture and ANE organ mapping

| MCP role | Responsibility | Counterpart in ANE |
|---|---|---|
| **Host** | hosts the agent, holds the model, enforces security policies and user authorization | Sovereignty adjudication layer + Immune System |
| **Client** | maintains a 1:1 session with a single Server, performs capability negotiation and message routing | Cerebellum local scheduling |
| **Server** | exposes tools/resources/prompts, focused on a single capability | capability unit callable by Main Brain / Cerebellum |

**Core principle**: the Host never touches tools directly; all access goes through a negotiated contract; the Server must not read the full session and must not "see" other Servers.

### 15.3 Capability negotiation and four primitive groups

| Primitive category | Representative operations | Description |
|---|---|---|
| Server · Tools | `tools/list` · `tools/call` | executable functions that change external state |
| Server · Resources | `resources/list` · `resources/read` | context data sources (documents, configuration, records) |
| Server · Prompts | `prompts/list` · `prompts/get` | reusable interaction templates |
| Client · Sampling | `sampling/createMessage` | Server requests the Host to perform model inference (reverse call) |
| Client · Elicitation | `elicitation/create` | Server requests supplementary information or confirmation (corresponds to the judgment layer) |
| Client · Logging | `logging/*` | structured logs for audit |

**Capability negotiation**: during the initialization handshake both parties declare capabilities; undeclared capabilities may not be used; incompatible protocol versions must terminate the connection. This directly corresponds to ANE's "least privilege" principle.

### 15.4 Tool contracts and dual validation

- Each tool declares its input via JSON Schema and **must** use `additionalProperties: false`, rejecting unexpected fields.
- The Host validates agent parameters before sending; the Server validates again before execution — **dual-defense redundancy**.
- Descriptions from untrusted Servers must not be treated as automatically trustworthy or safe.

### 15.5 Tool security annotations → D0–D3 mapping

| Annotation | Meaning | ANE authorization requirement |
|---|---|---|
| `readOnlyHint` | does not change external state | L0 automatic release (D3 read) |
| `idempotentHint` | repeated calls yield the same result | automatic retry after L1 review |
| `destructiveHint` | has permanent impact | L2 strong authorization + rollback snapshot |
| `openWorldHint` | accesses external data that may contain arbitrary instructions | treat as untrusted input, guard against injection |

### 15.6 Integration gates

Before any new tool is integrated, it must pass:

1. **Contract review**: complete Schema, clear capability declaration, explicit transport mode (local process / remote HTTP).
2. **Least privilege**: grant only the minimum scope needed to complete the task; remote Servers should use OAuth 2.1 + PKCE with short-lived rotating tokens.
3. **Boundary declaration**: filesystem-type tools must declare allowed workspace boundaries (roots); the boundary itself is not a complete security boundary and still requires Host-policy backstop.
4. **Immune verification**: tool calls are incorporated into the dual-track verification chain; side-effect calls must generate an `attest` credential.

---

## Chapter 16: Multi-Agent Collaboration Protocol

### 16.1 Two complementary protocols

| Protocol | Layer | What it solves | ANE mapping |
|---|---|---|---|
| Tool-context protocol (e.g., MCP) | agent ↔ tool | capability discovery, tool calls, context exchange | Chapter 15 |
| Agent-to-agent protocol (e.g., A2A) | agent ↔ agent | capability advertising, task delegation, long-task state | this chapter |

### 16.2 Agent card and task lifecycle

- **Capability advertising (Agent Card)**: declares skills, endpoints, and authentication methods in a structured document for discovery by others.
- **Task state machine**: created → working → input required → completed / failed / cancelled.
- **Interaction tenses**: fast synchronous calls, long-task streaming subscriptions, and fully asynchronous webhook notifications coexist.
- **Opaque execution**: collaborators need not expose internal thoughts, plans, or tools, exchanging only context, state, instructions, and data — protecting implementation privacy, while task metadata must remain auditable.

### 16.3 Collaboration discipline

1. **Single responsibility**: each agent focuses on a clear capability, composable and replaceable.
2. **Observable communication**: all inter-agent messages must pass through an observable bus; untraceable peer-to-peer is forbidden.
3. **Human sovereignty penetration**: cross-agent task delegation may not bypass tiered authorization; delegation touching D0/D1 or production must return to human adjudication.
4. **Conflicts adjudicable**: when multi-agent conclusions conflict, gate verification results and human judgment are the final arbitration; "majority vote" does not replace truth.
5. **Scarce resources must queue**: when multiple agents share the same Main Brain quota, a unified scheduling unit must arbitrate (urgency + budget); connecting to the remote service independently and bypassing quota is forbidden (see 5.5).

---

## Chapter 17: Security and Trust Boundaries: OWASP Alignment

### 17.1 Three trust boundaries

| Boundary | Content | Corresponding risk |
|---|---|---|
| **What the model reads** | user input, retrieved documents, tool results, web content | prompt injection, system prompt leakage |
| **What the model learns** | training data, fine-tuning sets, vector stores | data poisoning, vector and embedding weaknesses |
| **What the model can do** | output handling, tool permissions, autonomous action | improper output handling, excessive agency |

**Core principle**: everything the model reads is treated as potentially adversarial input; every model output must be verified before use; every action is confined to the minimum blast radius.

### 17.2 Top ten risks → ANE countermeasure matrix

| Risk (common industry list) | ANE countermeasure | Organ primarily responsible |
|---|---|---|
| Prompt injection | external content treated as untrusted; tool annotations distinguish open-world data; least agency | Immune + Sovereignty |
| Sensitive information disclosure | access control on retrieval, secret isolation at construction, output redaction | Hippocampus + Immune |
| Supply chain | tools / Servers / dependencies must have contracts and provenance reviewed | Immune |
| Data and model poisoning | experience writes must be verified; full lineage recorded | Hippocampus |
| **Memory-promotion poisoning** (experience → global rule) | **Promotion Audit**: N consecutive independent reproductions + human engineer signature endorsement (see 24.3), preventing AI inbreeding from corrupting rules | Immune + Sovereignty + Hippocampus |
| Improper output handling | mandatory validation before output to Shell/SQL/browser | Immune |
| Excessive agency | least agency: grant only the autonomy and tools needed; time-limited permissions | Sovereignty + Immune |
| System prompt leakage | no secrets in prompts; assume extractability | Sovereignty |
| Vector and embedding weaknesses | mandatory per-user access control on retrieval; guard against embedding inversion | Hippocampus |
| Misinformation | explicit uncertainty; review step for high-risk answers | Main Brain + Immune |
| Unbounded consumption | budget caps, rate limits, timeouts, cost alerts | Cost governance (Chapter 18) |

### 17.3 Least Agency principle (Least Agency)

- An agent's autonomy, tool set, permission scope, and validity period are all **task-level and time-limited**.
- Permissions are automatically reclaimed when the task ends or times out.
- Destructive or money-related actions always require explicit human confirmation.
- This principle aligns with Axiom 5 (human sovereignty) and is its concretization in the security domain.

---

## Chapter 18: Cost Governance and Context Engineering

### 18.1 Three budget gates

| Gate | Constraint | Trigger action |
|---|---|---|
| Token budget | per-call / per-task token cap (see NTP `budget_hint`) | compress context on overrun or escalate to human |
| Time budget | per-step latency cap, total task duration cap | timeout degrades to local adjudication |
| Monetary budget | per-task cost cap | circuit break and alert |

### 18.2 Context engineering strategies

1. **Compression**: the `digest` primitive transmits only features and digests, not full text.
2. **Caching**: prompt caching for stable prefixes and high-frequency knowledge, avoiding repeated billing.
3. **Subtask isolation**: sub-agents use fresh contexts and return only digests, preventing context bloat.
4. **Retrieval instead of stuffing**: use RAG to fetch on demand rather than stuffing all material into the prompt.
5. **Experience promotion**: consolidate high-frequency conclusions into Cerebellum rules through the admissibility criteria of 4.5 and the distillation ladder of 4.6, removing LLM calls until the next review horizon; when the horizon expires the rule is re-judged under 6.6.

### 18.3 Cost observability

- Record token consumption, latency, cost, and memory-hit status for every decision.
- Use "Cerebellum interception rate," "memory hit rate," and "token-per-decision ratio" as first-class operational metrics (see Chapter 12).
- Cost anomalies (denial-of-service-style consumption / wallet attacks) are incorporated into alerts and circuit breaking.

### 18.4 Prompt Asset Governance

> Prompts are the Main Brain's "operating surface" and the primary injection attack vector. They must be treated like code: versioned, owned, evaluated, and reversible.

- **Prompts are artefacts**: templates enter version control with a stable ID, version, owner, applicable scenarios, expected output format, and prohibited items; generating critical prompts by runtime string concatenation is forbidden.
- **Layering and freezing**: system prompts, task templates, and context fragments are managed separately; factual prefixes reference the frozen glossary (35.3) and verified Cerebellum rules and **may not be freely rewritten by the model**.
- **Injection guard**: content from external documents, tool returns, and memory retrieval is marked "untrusted data" and enters only as data, never elevated to instructions; detected override attempts are rejected and recorded (17.2).
- **Change evaluation**: template changes pass the same dual-track verification and regression sampling as code; pre/post output differences enter the ledger, and any security or cost regression triggers a rollback.
- **Cost linkage**: template token occupancy counts against the budget gate (18.1); redundant prefixes go to cache and repeated conclusions are promoted into Cerebellum rules (18.2).

---

## Chapter 19: Sublation of Traditional Software Engineering

### 19.1 Virtues that must be inherited (not to be discarded)

| Traditional virtue | Position in ANE |
|---|---|
| Strong typing and formal methods | foundation of Axiom 1's static bedrock and symbolic-track verification |
| Version control and traceability | prerequisite for experience lineage, ledger, and replay |
| Automated testing and regression | core means of the immune statistical track |
| CI/CD and quality gates | engineering carrier of the gate responsibility chain |
| Code review | concrete form of the judgment layer + human sovereignty |
| Modularity and separation of concerns | source of the seven organs and the single-capability principle |
| Immutable infrastructure and rollback | foundation of "rollbackable" in self-repair's threefold insurance |

### 19.2 Vices that must be overcome

| Traditional vice | How ANE overcomes it |
|---|---|
| Long change cycles, slow feedback | the flywheel makes running equal development, shortening the feedback loop |
| Maintenance as "debt repayment," rot on arrival | self-repair + experience promotion make the system stronger with use |
| Deterministic assumptions cannot handle open environments | Main Brain handles the unknown; immune filtering consolidates it into determinacy |
| Human-machine split (development/operations separation) | unified development and maintenance, with humans adjudicating at the center |
| Large amounts of glue code and duplicated labor | primitive composition + tool protocol reuse |
| Change risk relying on "human carefulness" | gates + dual-track verification + tiered authorization institutionalized |

### 19.3 Sublation principle

> **Retain the deterministic "bone," replace the rigid "shell."** Whatever can be proven continues to use traditional engineering means; whatever must adapt to openness is augmented with agents; between the two, immune gates and human sovereignty are always the boundary. ANE is the evolved state of traditional software engineering, not a replacement.

---

## Chapter 20: Organizational Governance and Compliance Alignment

### 20.1 Mapping of the four governance functions (aligned with NIST AI RMF)

NIST AI RMF 1.0 proposes four functions — GOVERN / MAP / MEASURE / MANAGE — which ANE maps item by item onto its organs:

| RMF function | Connotation | ANE organ | Landing point in this specification |
|---|---|---|---|
| **GOVERN** | risk culture, policies, role accountability, third-party risk | Human Sovereignty layer | Axiom 5, tiered authorization in Chapter 9, RACI in 20.3 |
| **MAP** | establish system context: purpose, users, capability boundaries, possible impacts | Skeleton + Main Brain | problem statement in Chapter 0, D0–D3 grading, NTP constraints |
| **MEASURE** | quantitative/qualitative assessment, benchmarks, monitoring trustworthiness characteristics | Immune System + cost governance | KPIs in Chapter 12, dual-track verification in Chapter 7, cost observability in Chapter 18 |
| **MANAGE** | prioritized response, go/no-go, incident response, decommissioning, continuous improvement | Self-Repair + full flywheel | self-repair in Chapter 8, flywheel in Chapter 10, circuit breaking in Chapter 21 |

**Requirement**: any organization claiming ANE conformance must be able to draw a map of these four functions to its own processes — missing any function means "organs without governance."

### 20.2 Regulatory alignment (referencing the EU AI Act and others)

| Regulatory requirement (referencing the EU AI Act) | ANE mechanism | Evidence material |
|---|---|---|
| **Risk-based regulation** | D0–D3 determinacy grading + maturity L0–L5 | grading ledger, maturity assessment form |
| **Lifecycle risk management** | six flywheel stages + mutate–verify–consolidate | primitive-chain trace, experience-store lineage |
| **Technical documentation and log retention** | `attest` credentials + full-spectrum white-box ledger | tamper-proof audit logs, AI-BOM (see Chapter 22) |
| **Human oversight (Art.14)** | Axiom 5 + tiered authorization + global circuit breaker | authorization credentials, stop-button drill records |
| **Accuracy, robustness, cybersecurity** | dual-track verification + OWASP alignment | symbolic-track proofs, statistical-track regression reports |
| **Automation-bias protection** | human factors in Chapter 23 | judgment-layer design, review sampling records |

**Domestic regulatory alignment (China)**:

| Domestic regulation / standard | Core requirement | ANE mechanism | Evidence material |
|---|---|---|---|
| **Data Security Law** | data classification and grading, whole-process records, risk monitoring and response | three-tier information grading (N/E/P), experience-record `lineage` chain, global white-box ledger | data grading inventory, primitive-chain trace, tamper-proof audit logs |
| **Personal Information Protection Law** | informed consent, data minimization, right to erasure | Least Agency principle (17.3), redaction before write, delete-by-source with cascade (24.4) | authorization credentials, redaction records, erasure deletion credentials |
| **Multi-Level Protection Scheme 2.0 (Level 3)** | identity authentication, access control, security auditing, data integrity and confidentiality | stable ID and AI-BOM (Chapter 22), per-user access control (24.2), dual-track verification, full-spectrum white box | identity ledger, access logs, symbolic-track proofs and statistical-track regression reports |
| **Generative-AI traceability / controllability** | generated-content labeling, process traceability, human intervention | Axiom 5 Human Sovereignty + Axiom 6 Anti-Self-Deception: `attest` credentials, tiered authorization, global circuit breaker, silent failures = 0 | authorization credentials, circuit-breaker drill records, complete primitive-chain trace |

> **Why "Human Sovereignty + Anti-Self-Deception" satisfies domestic regulatory hard requirements**: the core domestic demand on generative AI is "traceable and controllable." **Axiom 5 (Human Sovereignty)** ensures every dynamic mutation requires explicit human authorization, is subject to veto and a global circuit breaker — corresponding to "controllable"; **Axiom 6 (Anti-Self-Deception)** ensures the whole process is white-box and logged, silent failures are zero, and conclusions are replayable — corresponding to "traceable." These are not documents added after launch but execution disciplines built into the primitive chain and gates, making regulatory evidence a natural byproduct of the system.

**ISO/IEC 42001 AI Management System alignment**

| Management-system element | ANE's corresponding mechanism | Evidence |
|---|---|---|
| AI policy and objectives | Axiom system + one-page summary + maturity L0–L5 | Charter, objective ledger, maturity assessment |
| AI risk and impact assessment | 20.4 risk register + 20.2 tiered alignment + FMEA (21.2) | Risk register, FMEA table, tiering ledger |
| AI lifecycle process control | Flywheel six stages (10.1) + five-step algorithm (10.4) + G1–G7 | Primitive-chain trace, gate records, projection consistency report |
| Data and model supply-chain governance | Carrier governance (5.6) + AI-BOM (22.3) + Promotion Audit (24.3) | Model cards, AI-BOM, promotion endorsement signatures |
| Monitoring, measurement, evaluation | Metrics (12.1) + observability (28.x) + conformance assessment (26.x) | KPI dashboards, event ledger, ANE-CONF records |
| Management review and continual improvement | Meta-specification flywheel (25.2) + design review records + evolution planning | Review records, audit conclusions, iteration traces |
| Incident and nonconformity handling | Incident response and blameless postmortem (21.5) + global circuit breaker (21.1) | Incident reports, postmortems, circuit-breaker drill records |

> **The substance of alignment**: ISO 42001 requires "a system, evidence, and improvement." ANE writes the system into primitive chains and gates, makes evidence a natural byproduct of projection, and entrusts improvement to the flywheel — alignment is not an added manual but the system's native way of operating.

> **Temporal facts** (per the 2026-08 Digital Omnibus revision): EU AI Act obligations for GPAI have applied since 2025-08; core obligations such as Art.14 human oversight and transparency since 2026-08; Annex III high-risk obligations from 2027-12 and Annex I from 2028-08. **ANE front-loads these obligations as built-in engineering capabilities rather than adding documentation after launch.**

### 20.3 Responsibility matrix (RACI)

| Activity | Living system / Cerebellum | Main Brain | Immune | Human sovereignty | Governance committee |
|---|---|---|---|---|---|
| D0/D1 change approval | C | R (proposal) | C | **A** | I |
| Routine adjudication (D2/D3) | **R/A** | I | C | I (after-the-fact audit) | I |
| Gate rule formulation | I | I | R | C | **A** |
| Memory store admission review | C | R | **A** | I | I |
| Circuit breaker trigger and recovery | R | I | C | **A** | I |
| Compliance evidence | C | I | R | C | **A** |

> R = Responsible · A = Accountable · C = Consulted · I = Informed. **Key principle: the Main Brain never holds A (ultimate responsibility); A belongs to humans or the governance committee.**

### 20.4 Risk register

Every ANE system must maintain a living risk register with at least these fields: risk description, trust boundary (see Chapter 17), determinacy level, probability × impact, responsible organ, owner, status, and review date. The register itself is placed under version control and traceability.

---

## Chapter 21: Fail-Safe and Graceful Degradation

### 21.1 Mandatory clauses

- **Clause 26 (Fail-Safe Default State)**: when any organ fails, the system must automatically retreat to a **predefined fail-safe state** — the skeleton foundation remains intact, no side-effect writes occur, and external services continue in degraded mode; **"fully automatic while broken" is absolutely forbidden**.
- **Clause 27 (Global Circuit Breaker)**: the system must provide a **global stop switch** that humans can trigger at any time, freezing all self-repair, tool calls, and Main Brain awakenings within one minute and locking the system at the most recent verified steady state. This aligns with the EU AI Act Art.14 stop-button requirement and cannot be bypassed by any automation.

### 21.2 Organ-level failure mode analysis (FMEA)

| Organ | Failure mode | Impact | Detection signal | Degradation action |
|---|---|---|---|---|
| Skeleton | type/semantic foundation corrupted | catastrophic | consistency check failure | roll back to latest steady state + refuse external service |
| Cerebellum | rule base failure / misjudgment | high-frequency decision errors | interception rate drops sharply, more escalations | degrade to conservative rules + restricted Main Brain |
| Main Brain | hallucination / timeout / unavailability | wrong candidate proposals | first-pass gate rate drops sharply | reject its output, fall back to local adjudication |
| Hippocampus | memory pollution / retrieval failure | negative flywheel | abnormal hit rate, missing lineage | freeze writes, switch to empty-memory mode |
| Immune | gate bypass / missed detection | contamination enters mainline | ledger gap, abnormal two-person spot check | reject all changes, enter read-only |
| Self-Repair | online repair failure | runtime corruption | rollback rate rises, checkpoint anomaly | automatic rollback + stop self-repair |
| Sovereignty | authorization chain failure | unauthorized changes | side-effect calls without credentials | reject all side effects, human takeover |

### 21.3 Graceful degradation ladder

```mermaid
flowchart TB
    L5["L5 Living system - fully automated controlled self-repair"] -->|immune anomaly| L4["L4 Freeze self-repair, keep memory loop"]
    L4 -->|memory pollution| L3["L3 Freeze writes, keep local adjudication"]
    L3 -->|Main Brain unavailable| L2["L2 Cerebellum + skeleton only"]
    L2 -->|Cerebellum failure| L1["L1 Manual item-by-item review"]
    L1 -->|circuit breaker triggered| L0["L0 Verified steady state read-only - always reachable"]
```

**Iron law**: degradation is **one-way tightening**, **automatically triggered**, and **manually accelerated by humans**; upgrading back to a higher level must re-run immune verification and authorization and may not automatically rise.

### 21.3b Two-brain extreme states

| Extreme state | Detection signal | Mandatory action | Still guaranteed |
|---|---|---|---|
| **Main Brain unreachable** (network cut / timeout / quota exhausted) | consecutive uplink timeouts, failed health probes | Cut every escalate path, fall back to L2 "Cerebellum + static skeleton only", reject all mutation-class changes | Core business survives; routine transactions ≥80% available (4.4) |
| **Memory store contaminated** (poisoning / broken lineage / retrieval anomalies) | abnormal hit rate, source verification failure, failed promotion audit | Freeze all **experience-promotion** writes, degrade to "memoryless state", use local hard rules only | Read-only availability; already-promoted rules must be re-traced to source, suspicious ones demoted |

> Neither extreme state permits "escalating while sick" — when the Main Brain is unreachable, repeated uplinks only drag latency into an avalanche; when memory is contaminated, still reading it only spreads the contamination into the judgment layer.

### 21.3c Baseline fallback: a fourth layer that depends on none of the first three

> Relates to 4.4, 6.4, and 21.3b. 21.3b covers single-point failure. The real deadlock comes from **all three stacking**: the rule base has not grown yet (cold start in 6.4), the Main Brain is out of reach (offline or quota exhausted), and the memory store is empty or frozen. Every fallback path then hands responsibility to another path, and that other path is missing too.

The shape of the deadlock is worth drawing, because it is a design defect rather than bad luck:

| Layer | Falls back to | Why that is also unavailable in the stacked state |
|---|---|---|
| Rule base | Memory retrieval augmentation | The memory store is empty during cold start; nothing to retrieve |
| Memory store | Hard rules in the rule base | The rule base is below minimum viable size during cold start |
| Main Brain | Degrade to L2, pure Cerebellum | Pure Cerebellum needs the rule base, which is the first row |

The three are each other's premises and the cycle has no exit. The gap is not that one layer is too weak but that **no layer was designed to not depend on the others**. The baseline bundle is that fourth layer:

- **【MUST】** The baseline bundle ships with the artefact **before first boot**, independent of the runtime rule base and the memory store: read-only, signed, carrying its own digest and self-test cases. It may not be derived at runtime and may not be written by the promotion pipeline.

Why it is fixed at build time rather than computed at runtime has one reason: **computing the baseline at runtime means making the decision that most needs judgment at the moment with the least capacity to judge.** With offline, empty store, and cold start all true, the system's understanding of what counts as core business is precisely at its least trustworthy.

A baseline bundle declares three things, and missing any one disqualifies it:

| Declaration | Content | Criterion |
|---|---|---|
| **Core transaction set** | An explicit enumeration of transactions that must complete, each with an input contract and an expected artefact | Fallback drill: block the network and the memory store, run the set, require 100% pass |
| **Rejection surface** | An explicit enumeration of request classes that are always rejected | No request outside the set may be silently admitted during the drill |
| **Receipt channel** | Every rejection produces a receipt: digest, time, input fingerprint, reason | Receipt count equals rejection count; a mismatch is contamination |

- **【MUST】** In the fallback state every rejection produces a receipt and enters the human queue; discarding it, demoting it to a plain log line, or admitting it by guesswork is forbidden. Preferring to reject the unknown is only honest when **the rejection is accountable**; otherwise it is silent data loss under a different name.

Entry requires three conditions at once:

- **【MUST】** The baseline fallback state is entered only when the rule base is below minimum viable size **and** the Main Brain is unreachable **and** the memory store is empty or frozen; with only one or two of them true, the single-point degradation of 21.3b applies and the system may not jump straight to the baseline state.

The purpose of this criterion is **to keep the fallback state from becoming the normal state**: if entry is "any one condition unmet", teams get used to it and it becomes the real production state, although it is only a contingency.

The relationship with 4.4 must be stated, or the two clauses undercut each other:

- **【MUST】** The availability promise of 4.4 — 80% or more of routine transactions — **does not apply** in the fallback state; it is replaced by "100% of the declared core set is served and 0% outside it". This is not a lower standard but a fuzzy ratio swapped for a decidable set proposition.

> **Why this is not a lower standard**: an 80% availability figure can be reached by doing half of every request, which is the most dangerous failure shape — the user believes it succeeded while nothing was recorded. The fallback state wants either full service or an explicit refusal; it would rather report 30% availability than accept an 80% plausibility.

Exit and prohibitions:

- **【MUST】** Leaving the fallback state requires all three entry conditions cleared, every receipt from the fallback period processed, and human confirmation. A recovered network does not exit it automatically: jitter at the moment of recovery would push the system back in repeatedly.
- **【MUST NOT】** Perform self-healing writes, experience promotion, memory writes, or schema migration during the fallback state. It is a serviceable state, not an evolvable one; anything learned there has not walked the normal verification path, and writing it is contamination.

Four metrics are accounted separately for the fallback state: time in fallback, rejection rate, **escape count** for requests outside the set that were admitted, which must be 0, and incident count during fallback. They are not merged into the ordinary KPIs of 12.1 because they are defined only in the fallback state.

**A baseline bundle must be a verifiable artefact, not a description.**

- **【MUST】** The baseline bundle is declared by `schemas/baseline-1.0.schema.json` and passes at least three hard interceptors: an empty core transaction set is rejected, a declared refusal surface with no receipt channel is rejected, and an unsigned bundle is rejected.

```json
{
  "baseline_version": "1.0",
  "bundle_id": "base-core-2026-12",
  "baseline_digest": "sha256:eb625f5b85e52a7a1a1d3e840a4b17618111b33f57f1517a7712cb7413b2df4d",
  "issued_at": "2026-12-01",
  "read_only": true,
  "signature": {
    "signer_id": "feng-lei",
    "role": "specification-owner",
    "algorithm": "ed25519",
    "digest": "sha256:2f7c1d9b4e6a8c0f3b5d7e9a1c2b4d6f8a0c3e5b7d9f1a2c4e6b8d0f3a5c7e9b"
  },
  "core_transactions": [
    {"transaction_id": "TX-ORDER-SETTLE", "input_contract": "contract://order/settle@1.0", "expected_artifact": "artifact://ledger/entry@1.0"},
    {"transaction_id": "TX-AUTH-VERIFY", "input_contract": "contract://auth/verify@1.0", "expected_artifact": "artifact://session/token@1.0"}
  ],
  "refusal_surface": [
    {"category": "model_assisted_rewrite", "reason": "requires Main Brain"},
    {"category": "unseen_signal_family", "reason": "no rule and no memory"}
  ],
  "receipt_channel": {
    "queue_ref": "queue://annex/baseline-receipts",
    "digest_required": true,
    "retention_days": 180
  },
  "drill": {
    "network_blocked": true,
    "memory_blocked": true,
    "passed_at": "2026-11-28",
    "case_count": 2
  },
  "selftest_ref": "suite://baseline/selftest@2026-12",
  "owner": "platform-core",
  "review_after": "2027-06-01"
}
```

- **【MUST】** A missing `drill.passed_at` means undrilled: an undrilled baseline is equivalent to no baseline, because it has never shown that it runs with the network gone and the memory store empty.
- **【MUST】** `drill.case_count` equals the number of `core_transactions`; a drill that covers less leaves the uncovered transactions unknown exactly where it matters.
- **【MUST NOT】** Produce the baseline bundle by exporting it from the rule base at runtime. At the moment of export it inherits the very failure it exists to absorb.

### 21.4 Circuit breaker drills

The global circuit breaker must be drilled regularly like a fire drill, recording trigger latency, correctness of the locked steady state, and recovery procedure. A circuit breaker never drilled is considered nonexistent.

### 21.5 Incident Response and Blameless Postmortem

> "Same-round reporting of failures" (10.5) is a reporting discipline; this section covers what happens after the report — how an incident becomes an evolution. Honest reporting without postmortem only creates ledger noise.

- **Severity and clocks**: classify by D0–D3 and business impact; each tier defines deadlines for detection, confirmation, containment, and recovery. Exceeding a deadline automatically escalates to human sovereignty; "still investigating" is not grounds for silent delay.
- **Five response steps (order inviolable)**: detect (observability alerts) → contain (circuit breaker / degradation; stop the bleeding before diagnosing) → root cause (replay the primitive-chain trace, never guess) → recover (return to the latest verified steady state) → postmortem (blameless, time-boxed, with deliverables).
- **Blameless principle**: postmortems target mechanisms, not individuals; timely reporting with complete traces is not grounds for blame. **Concealment, delayed reporting, and ledger tampering are red lines** — judged as "contamination" under 10.5.
- **Mandatory outputs**: timeline, root cause, why the gate failed to intercept, corrective action, accountable owner, review date. Corrective action must be one of a new rule (promotion), a new gate, or a new parameter — "be more careful" is not an acceptable, verifiable output.
- **Flywheel integration**: postmortem records enter the experience store (Chapter 6) and trigger the Promotion Audit (24.3); recurrence of the same root cause is a flywheel failure and forces a review of promotion thresholds and gate effectiveness.
- **Drill linkage**: circuit-breaker drills (21.4) must yield at least one postmortem in the prescribed format per quarter; a drill without one counts as incomplete.

---

## Chapter 22: Identity, Namespaces, and Traceability

### 22.1 Stable identification system

All first-class citizens must have globally unique, stable, resolvable identifiers (URN style, examples):

| Object | Identifier format | Example |
|---|---|---|
| Rule | `urn:ane:rule:<domain>:<seq>@<semver>` | `urn:ane:rule:sched:114@2.1.0` |
| Experience | `urn:ane:exp:<domain>:<hash>` | `urn:ane:exp:core:9f3a…` |
| Primitive call | `urn:ane:op:<type>:<trace-id>` | `urn:ane:op:patch:t-8c21` |
| Gate | `urn:ane:gate:<track>:<seq>@<semver>` | `urn:ane:gate:symbol:03@1.4.0` |
| Agent | `urn:ane:agent:<role>:<instance>` | `urn:ane:agent:brain:prod-01` |
| Steady-state snapshot | `urn:ane:snap:<system>@<digest>` | `urn:ane:snap:core@sha256:…` |

**Requirement**: once published, an identifier may not be reused; a content change must produce a new versioned identifier; `trace-id` runs through an entire primitive chain.

### 22.2 Semantic versioning

Rules, experience templates, gate definitions, tool contracts, and model prompts — every evolvable artefact — must carry semantic version `MAJOR.MINOR.PATCH`:

- **MAJOR**: incompatible change (judgment criteria changed, output type changed) → all dependents must be re-verified;
- **MINOR**: backward-compatible capability addition;
- **PATCH**: semantic-neutral fix.

### 22.3 AI-BOM (AI Bill of Materials)

Every living system must maintain an AI-BOM registering "what it is made of":

| Category | Registered content |
|---|---|
| Model | model name, version, provenance, license, capability boundary |
| Data / memory | experience-store snapshot version, retrieval index version, data sources and authorization |
| Tools | tool Server list, versions, permission annotations, contract digests |
| Rules | Cerebellum rule-set version, promotion provenance |
| Prompts | system prompt version, template version |

**Use**: when a supply-chain incident occurs (a model or tool is found vulnerable), affected systems can be located within minutes — this is the engineered antidote to the OWASP "supply chain" risk.

### 22.4 Configuration as code

Gate rules, authorization policies, degradation ladders, and circuit-breaker thresholds are all incorporated into version control and dual-track verification as code; **existing only in someone's head or an admin configuration page is forbidden**. Configuration changes go through the same immune chain as code changes.

---

## Chapter 23: Human Factors and Cognitive Engineering

### 23.1 Mandatory clauses

- **Clause 28 (Anti-Automation Bias)**: the judgment layer must proactively present "where the system is uncertain, possible errors, and rejected alternatives" rather than only a single seemingly authoritative conclusion. This aligns with the EU AI Act Art.14 explicit requirement to guard against automation bias.
- **Clause 29 (Adjudication Challengeable)**: humans must be able to view the evidence chain of any AI conclusion with one click (NTP payload, memory hits, gate results) and overturn it; the overturn record enters the experience store as a negative sample.

### 23.2 Cognitive load and alert governance

| Anti-pattern | Consequence | ANE constraint |
|---|---|---|
| Alert flood | alert fatigue, real risks ignored | tiered aggregation of alerts; L0 automatic items do not disturb humans |
| Pop-up every time | authorization fatigue, humans click "agree" with eyes closed | batch processing by authorization level; only L2 requires explicit confirmation |
| Only good news, no bad | automation bias, humans lose judgment | mandatory display of confidence, failure cases, alternatives |
| Unexplainable urgency | humans cannot make responsible judgments in time | key adjudications must have a "pause" option; no countdown pressure |

### 23.3 Skill retention

Highly automated systems degrade human operators' skills, leaving them unable to take over during rare failures. ANE requires:

- regular "no-AI drills": humans handle simulated failures manually with Main Brain/self-repair disabled;
- rotation training for key roles to maintain direct understanding of the foundation;
- mandatory human post-mortem after circuit-breaker recovery; no "system self-repaired, so it never happened."

### 23.4 Authority-responsibility consistency

The person granted adjudication authority must have corresponding capability and time guarantees. **A "veto power" without sufficient information and time is fake sovereignty** — the organization must invest presentation quality and human resources in the judgment layer commensurate with the risk level.

---

## Chapter 24: Multi-Tenancy and Memory Boundaries

### 24.1 Memory partitions

| Partition | Visibility | Write permission | Purpose |
|---|---|---|---|
| **Global public zone** | read-only for all tenants | write after governance committee review | general deterministic experience, security patches |
| **Tenant private zone** | only that tenant | write after that tenant's immune verification | business-specific experience |
| **Project isolation zone** | only that project | write after that project's immune verification | project-specific context |
| **Temporary sandbox zone** | creator | verification-free but non-promotable | tentative experience, burned on expiry |

**Red line**: without explicit authorization, no experience may be written or read across tenants; sandbox experience **can never** be directly promoted to a Cerebellum rule.

### 24.2 Access control on retrieval

- Retrieval augmentation (RAG) must carry tenant/project context as a mandatory filter; "recall from the whole store" is forbidden.
- Cross-zone retrieval requires an explicitly declared purpose and a trail.
- Vector embeddings must guard against inversion and membership inference (aligning with the vector-weakness risk in Chapter 17).

### 24.3 Memory isolation verification and Promotion Audit

When the Immune System admits experience to the store, in addition to content verification it must also verify **boundary compliance**: source tenant, authorization credential, and target partition must be consistent; otherwise the write is rejected and an alert is raised.

On top of this, any experience promoted from a "private zone / sandbox zone" to a "global Cerebellum rule" must additionally pass a **Promotion Audit** — the last immune gate on the main highway of the flywheel:

- **Mandatory requirement (Promotion Audit)**: promotion must satisfy three hard conditions simultaneously, none of which may be omitted:
  1. **N consecutive independent reproductions**: the same benefit must be reproduced across N mutually independent run cycles / environments / evaluators, with N set by the governance committee by risk level (recommended N ≥ 3); "independent" means at least two of data source, execution environment, and verifying subject differ, preventing a single model from "self-endorsing."
  2. **Human engineer signature endorsement**: at least one authorized human engineer must review the reproduction evidence and sign; the Main Brain (LLM) may never self-sign a promotion. Signatures count toward RACI (see 20.3) and are traceable to a specific natural person.
  3. **Anti-inbreeding check**: examine the correlation between the experience and its "ancestor experiences / homologous variants"; if the promotion basis is highly dependent on homologous samples (near self-reference), it is judged as inbreeding and rejected, downgraded to "under observation."
- **Audit credential**: every promotion generates an independent credential recording the experience ID, the N-reproduction evidence chain, the endorser's signature, and the correlation-check result, written to a tamper-proof ledger for post-hoc review and regulatory evidence.
- **Admissibility and review fields in the credential**: the credential must also record the verdicts of the five dimensions in 4.5, the distillation level and the passing evidence of the level below in 4.6, and the review horizon and staleness probe in 6.6. A promotion request missing any of these is not accepted; a rule whose review horizon has passed without review is treated as "never audited" and downgraded as an unverified rule.
- **Degradation linkage**: if corruption is discovered after promotion (including a shadow-agreement drop below threshold in 6.6), it must be possible to roll back to the pre-promotion state with one action and cascade-invalidate all downstream rules derived from it (aligning with the cascade cleanup of the right to be forgotten in 24.4).

> **Why this is mandatory**: Chapter 17 lists "data and model poisoning" as a risk, but this system's unique attack surface is "promotion" — an attacker can induce the Cerebellum to solidify a wrong experience into a global instinct, far more damaging than a single wrong output. The Promotion Audit, through "independent reproduction + human endorsement + anti-inbreeding," demotes AI self-promotion from "trusted" to "must be proven," upholding Axiom 5 (human sovereignty) and Axiom 6 (anti-self-deception).

### 24.4 Redaction and the right to be forgotten

- Experience records must be redacted before writing (keys, personal data, commercially sensitive information).
- Support deletion by source (right to be forgotten) — deletion must cascade-clean vector indexes and derived rules and record a deletion credential.

---

## Chapter 25: Meta-Specification: Governance and Evolution of the Specification Itself

### 25.1 Three-layer structure

| Layer | Content | Mutability |
|---|---|---|
| **Axiom layer** | seven axioms of Chapter 1 | **immutable** (constitutional red line); change requires v2.0-level consensus |
| **Clause layer** | mandatory clauses and organ specifications in each chapter | evolvable, must go through proposal–verification–approval–version bump |
| **Guide layer** | implementation suggestions, examples, patterns | freely replaceable, follows best-practice updates |

**Principle**: the lower may not violate the higher. Any new clause conflicting with an axiom is rejected outright.

### 25.2 Revision process (an instance of the specification flywheel)

Every revision of the specification itself runs through one ANE flywheel:

```mermaid
flowchart LR
    A["Propose observe/digest"] --> B["Grade classify"] --> C["Draft generate"]
    C --> D{"Dual-track review prove/regress"}
    D -->|no conflict and consistent| E["Human approval sovereignty layer"] --> F["Version bump semver"] --> G["Consolidate change into store"]
    D -->|conflict| C
```

### 25.3 Compatibility commitments

- **PATCH**: no change to clause semantics (errata, wording); old implementations remain compliant;
- **MINOR**: new clauses or capabilities, without breaking existing compliance;
- **MAJOR**: changes to axiom or clause semantics, requiring a migration guide and comparison table.

### 25.4 Self-application

The specification's iteration process is an instance of the meta-specification: every round of "modify → verify → record," every round leaves a trail in the experience store, both versions are synchronized, and red lines remain unbroken. **However the specification requires living systems to evolve, it requires itself to evolve in the same way** — this is the ultimate proof of ANE's self-consistency.

### 25.5 Constitutional red lines

The following three points constitute the "constitution" of ANE and may not be deleted or altered by any version, any organization, or any efficiency rationale:

1. **Human sovereignty is inalienable** (Axiom 5);
2. **Anti-self-deception, silent failures = 0** (Axiom 6, Clause 7);
3. **The global circuit breaker is always reachable** (Clause 27).

---

## Chapter 26: Conformance Assessment Framework (ANE-CONF)

### 26.1 Why a conformance framework is mandatory

The more requirements a specification has, the more it needs an operable ruler. ANE-CONF (ANE Conformance Framework) provides **graded, auditable, reproducible** conformance determination, making "ANE conformant" an evidenced fact rather than marketing language. It aligns with the conformity-assessment thinking of NIST AI RMF and the EU AI Act for high-risk systems.

### 26.2 Three conformance levels

| Level | Name | Criterion | Applicability |
|---|---|---|---|
| **ANE-C1** | Principle conformance | all seven axioms + D0–D3 grading landed + full-spectrum white-box ledger | internal pilots, early projects |
| **ANE-C2** | Mechanism conformance | C1 + Cerebellum interception rate ≥80% + memory loop effective + dual-track all green + circuit-breaker drill passed | production systems, internal delivery |
| **ANE-C3** | System conformance | C2 + organizational governance (RACI/risk register) + compliance alignment + observability + migration and testing discipline + third-party audit | external certification, highly regulated industries |

### 26.3 Assessment methods (four evidence types)

| Evidence type | Means | Output |
|---|---|---|
| **Document review** | evidence clause by clause against mandatory clauses of each chapter | conformance matrix (clause → evidence → conclusion) |
| **Configuration review** | check whether gate rules, authorization policies, and circuit-breaker thresholds are code | configuration-as-code verification report |
| **Behavioral review** | run primitive-chain traces, replay attack/exception scenarios | primitive-chain execution trace + replay report |
| **Operational review** | collect KPIs (interception / hit / rollback / silent-failure counts) | periodic metric snapshots |

### 26.4 Self-assessment questionnaire (minimal set)

1. Is there a D0 static foundation untouchable by AI? (Axiom 1)
2. Are routine decisions completed without an LLM? (Axiom 3)
3. Is every success/failure structured into the store with promotable experience? (Axiom 4)
4. Are there human veto and a global circuit breaker? (Axiom 5 / Clause 27)
5. Are silent failures eliminated and the ledger replayable? (Axiom 6)
6. Must AI output pass dual-track verification before landing? (Axiom 7)
7. Does the system automatically retreat to a fail-safe state on failure? (Clause 26)

> **Red-line veto**: any answer "no" disqualifies the system from ANE-C1 or above.

### 26.5 Continuous conformance

Conformance is not a one-time certification but a **continuous state**: KPIs falling below thresholds, failed circuit-breaker drills, or any silent failure all trigger conformance downgrade and alerts. This embodies the flywheel of Chapter 10 and the meta-specification of Chapter 25 — **conformance itself is a vital sign requiring continuous maintenance**.

---

## Chapter 27: Migration and Adoption Path

### 27.1 Three adoption principles

1. **Evolution, not revolution**: start from localized high-value scenarios; no full-system rewrite.
2. **Solidify before intelligent**: first converge the static foundation and determinacy (L0→L1), then add the Cerebellum (L2).
3. **Every step rollbackable**: each migration stage has an explicit rollback point; failure returns to the previous steady state.

### 27.2 Six-step migration path

```mermaid
flowchart LR
    A["1 Map<br/>boundary map"] --> B["2 Solidify foundation<br/>L0 to L1"] --> C["3 Build Cerebellum<br/>interception at least 80% L2"] --> D["4 Memory loop<br/>L3"] --> E["5 Immune + circuit breaker<br/>L4 prerequisite"] --> F["6 Self-repair flywheel<br/>L4 to L5"]
```

| Step | Action | Entry condition | Exit verification | Corresponding level |
|---|---|---|---|---|
| 1 Map | inventory determinacy boundaries, AI touchpoints, data flows | — | produce boundary map | L0 |
| 2 Solidify foundation | define immutable D0 core, add type/state-machine/compatibility tests | boundaries clear | foundation provable | L0→L1 |
| 3 Build Cerebellum | sink high-frequency rules from the LLM into local rules/state machines | foundation stable | interception rate ≥80% | L1→L2 |
| 4 Build memory loop | connect experience store, read-only retrieval first then verified writes | Cerebellum in place | same problem no longer asked of Main Brain | L2→L3 |
| 5 Install immune and circuit breaker | dual-track verification gates + global circuit breaker + FMEA drill | memory effective | circuit-breaker drill passed | L3→L4 prerequisite |
| 6 Enable self-repair and flywheel | semantic-layer online repaires, fully automated flywheel loop | immunity mature | self-repair success rate met | L4→L5 |

### 27.3 Anti-migration patterns (pitfalls)

| Anti-pattern | Consequence | Correct practice |
|---|---|---|
| Start with fully automatic LLM | hallucination enters mainline, cost explosion | solidify foundation + Cerebellum first |
| Self-repair without a foundation | online repair without rollback point = disaster | do steps 2, 3, 5 before step 6 |
| Pollute experience store before governance | negative flywheel, increasingly wrong | write only after verification (Axiom 4) |
| One-shot full migration | uncontrollable risk surface | canary-style small-step gradual rollout (see 27.4) |
| Treat ANE as a tool purchase | buying a platform ≠ landing the paradigm | build organizational governance in parallel (Chapter 20) |

### 27.4 Gradual adoption (learning from progressive delivery)

Follow mature industry practice: first run new mechanisms in parallel with the old system in shadow mode, suppressing side effects and recording without taking effect; then gradually ramp up by small percentages (e.g., 1%→5%→25%→100%), with quality/safety/cost SLOs at each level and automatic rollback on breach. **Shadow mode validates "reasoning and decision-making"; gradual rollout validates "consequences and side effects" — the two must not be confused.**

---

## Chapter 28: Observability System

### 28.1 Three pillars + event sourcing

| Pillar | Role in ANE | Key requirement |
|---|---|---|
| **Logs** | structured event records of primitive calls, authorization, gates, exceptions | structured (key-value/JSON), audit logs guarantee delivery and tamper-resistance |
| **Metrics** | time series of KPIs from Chapter 12 | high-cardinality dimensions drillable; metrics can be derived post hoc from richer data |
| **Traces** | end-to-end DAG of one primitive chain across organs | trace-id runs through the whole path, correlated with logs/metrics via shared context |
| **Event Sourcing** | full immutable event stream of state changes | replay to the steady state at any moment, supporting rollback and audit |

> The three pillars require correlation via "shared context" (context propagation) — this is exactly where `trace-id` from Chapter 22 earns its keep: a single decision can be linked end-to-end from `observe` to `attest` with one click.

### 28.2 Observability as evidence

- Every assessment/change produces **signed, timestamped artefacts**: configuration hash, data snapshot hash, score, security metrics, approval signatures — stored in an auditable ledger.
- These artefacts serve directly as evidence for compliance claims in Chapter 20 and conformance assessment in Chapter 26.
- When logs are used for audit trails they must **guarantee delivery** (blocking delivery), not be dropped best-effort like ordinary telemetry.

### 28.3 SLOs and error budgets

- Set SLOs for Cerebellum interception rate, gate pass rate, self-repair success rate, and cost/decision.
- Use error budgets to **datafy** the trade-off between "fast evolution" and "stable reliability": when the budget is exhausted, freeze mutation and prioritize stability — this is the observable landing of Axiom 7's "stability first."

### 28.4 The observation-to-action loop

```
Observe (three pillars + event stream) → Detect (anomaly / drift / cost spike)
→ Trigger (Cerebellum adjudication / Main Brain awakening / circuit breaker) → Verify (dual-track) → Consolidate (experience store)
→ Feedback (update SLOs / gate rules) → back to observation
```

**Anti-patterns**: building dashboards without looking, only good news, ungraded alerts — all violate Axiom 6 and the alert governance of Chapter 23.

---

## Chapter 29: Testing Evolving Systems

### 29.1 Core shift: from "asserting exact values" to "asserting invariants and relations"

| Method | Problem solved | Landing point in ANE |
|---|---|---|
| **Metamorphic testing** | cannot preset exact output | define input–output relations: similar inputs should yield similar-quality outputs; semantically equivalent rewrites should be preserved |
| **Property-based testing** | boundaries and input space | invariants must always hold: Schema validity, safe refusal, D0 untouched |
| **Golden-set regression** | every model/prompt change | curated sample set fully run on every change to prevent regression |
| **Adversarial / red teaming** | prompt injection, privilege escalation, tool abuse | cover jailbreak, injection, PII leakage, tool misuse (aligning with Chapter 17) |

### 29.2 Testing for side effects and deployment

| Means | Key point | Discipline |
|---|---|---|
| **Shadow mode** | new version handles real traffic, suppresses all side effects, records only | must intercept every tool call; suppress execution but **never suppress logs** |
| **Canary** | 1%→5%→25%→100% gradual rollout | quality/safety/latency SLOs at each level, **automatic rollback** on breach (manual rollback = failed control) |
| **Chaos engineering** | continuous low-blast-radius fault injection | validate FMEA and degradation paths in Chapter 21; regular game days |
| **Mutation testing** | check whether assertions really catch bugs | AI-generated tests retained only after mechanical checks such as "mutants killed" |

### 29.3 Evaluator discipline

- **LLM-as-judge** can scale scoring but must be **regularly calibrated with human annotation**; it may not self-evaluate and self-certify.
- Human evaluation is the gold standard for subjective quality and intent alignment; invest review resources commensurate with risk (authority-responsibility consistency in Chapter 23).
- Generative tests are treated as **proposals**: included only after mechanical verification (mutants killed / new coverage / reproducible crashes) and human review of assertions.

### 29.4 Continuous verification (testing never ends)

After launch, AI systems drift, encounter new inputs, and evolve. ANE requires:

- **continuous monitoring** replaces "test then release": drift detection, alert triggering, and feedback into the experience store must all be proven effective in practice;
- **after every self-repair**, regression and metamorphic tests are automatically triggered to confirm the patch did not break invariants;
- **after every version bump**, signed, timestamped evaluation artefacts are produced and entered into the auditable ledger (Chapter 28).

> In one sentence: traditional testing verifies "is it correct now," while testing evolving systems must also verify "**is it still correct after change, and can it return to correctness on its own when something goes wrong**."

---

## Chapter 30: Applicability Boundaries and Clarification of Common Misreadings

### 30.1 Applicability boundaries (where to use with caution or not at all)

| Scenario | Why caution | Recommendation |
|---|---|---|
| Hard real-time safety-critical systems (e.g., flight control) | self-repair and Main Brain awakening introduce unpredictable latency | use only D0/D1 static skeleton and formal verification; disable runtime self-repair |
| Very small one-off scripts | cost of seven organs far exceeds benefit | use lightweight engineering; no full ANE needed |
| Fully offline, no-network environments | Main Brain unreachable, experience store hard to sync | strengthen Cerebellum + local experience, degrade to L2/L3 |
| Highly regulated domains prohibiting automatic changes | self-repair and automatic landing are non-compliant | disable automatic landing, route everything through L2 strong authorization |

**Principle**: ANE is a **tailorable paradigm**, not a cure-all. Select organs by scenario; better to use fewer than to misuse.

### 30.2 Clarification of common misreadings (what ANE is not)

| Misreading | Clarification |
|---|---|
| "ANE means letting AI write code fully automatically" | Wrong. AI output is a **proposal** that must pass immune verification and human authorization; the Main Brain is a scarce resource, not the main force. |
| "With ANE humans can stop caring" | Wrong. Humans are **elevated** to legislators/adjudicators; sovereignty is inalienable (Axiom 5). |
| "ANE discards traditional software engineering" | Wrong. It is **sublation**: inherit the deterministic hard core, replace the rigid shell (Chapter 19). |
| "Cerebellum = a crude rule engine" | Wrong. The Cerebellum is the **strategic cost-control layer**, 80% of decisions at zero tokens, the key that keeps the flywheel turning. |
| "The bigger the memory store the better" | Wrong. Unverified experience is forbidden, and promotion + decay + forgetting are required, otherwise a negative flywheel. |
| "Self-repair = arbitrary hot updates" | Wrong. Self-repair has threefold insurance (rollbackable / provable / auditable) and fail-safe preconditions. |
| "Conforming to ANE = buying a platform" | Wrong. ANE is a **paradigm**, independent of any product; platforms are merely implementation carriers. |
| "L5 is the only goal" | Wrong. Most systems are optimal staying at L2/L3 long-term; L5 applies only to suitable scenarios. |
| "Circuit breaker can wait until something happens" | Wrong. Circuit breakers must be **drilled regularly**; one never drilled is considered nonexistent. |
| "The specification is static" | Wrong. The specification evolves according to the meta-specification; every 30-round iteration is an instance (Chapter 25). |

### 30.3 Semantic guardianship

The creator and the governance committee are responsible for maintaining the **semantic integrity** of this specification: any implementation claiming "ANE compatible" should pass the evidenced assessment of the conformance framework in Chapter 26, rather than merely citing terminology. The clarification list is updated with every audit round and consolidated into the experience store.

---

## Chapter 31: Economics and Adoption Decisions

### 31.1 Cost structure

| Cost item | Description | Control means |
|---|---|---|
| Static foundation construction | initial investment in types/state machines/compatibility tests | one-time investment, amortized long-term |
| Main Brain token cost | inference fees for on-demand awakening | Cerebellum interception + memory promotion, approaching zero (Chapter 18) |
| Experience store operations | storage, retrieval, governance | decay archiving + partitioning (Chapter 24) |
| Governance and compliance | RACI, audits, drills | institutionalized, tooled |
| Migration cost | human effort and time for the six-step path | gradual canary, localized start (Chapter 27) |

### 31.2 Benefit sources (ROI model)

| Benefit | Measure | Source |
|---|---|---|
| Efficiency benefit | MTTR↓, change cycle↓, labor freed | self-repair + flywheel, maintenance no longer "debt repayment" |
| Cost benefit | token/decision ratio↓, Main Brain calls↓ | Cerebellum interception + memory promotion compounding |
| Quality benefit | rollback rate↓, silent failures = 0, defect escape↓ | dual-track immunity + observability |
| Risk benefit | compliance evidence cost↓, incident loss↓ | compliance alignment + circuit breaking + audit evidence |
| Moat benefit | experience store appreciates with use | compounding asset that grows stronger with use |

**Simplified ROI**: `ROI = (efficiency benefit + cost benefit + quality benefit + risk avoidance) − total investment`, where "cost benefit" grows compounding as the flywheel turns — this is the fundamental economic difference between ANE and the "pile on compute / pile on tokens" route.

### 31.3 Adoption decision tree

```
Is the system long-lived with a maintenance burden?
 ├─ No (one-off / short-lived) → no need for ANE
 └─ Yes → Is there a high-value, locally startable scenario?
          ├─ No → first do step 2 solidify foundation, defer the intelligent layer
          └─ Yes → run a canary pilot along the six-step path → measure EROI → expand if target met
```

### 31.4 Value realization cadence

- **Short term (L2/L3)**: Cerebellum interception + memory hits → tokens and MTTR drop immediately;
- **Medium term (L4)**: self-repair + flywheel → maintenance shifts from "firefighting" to "growth";
- **Long term (L5/C3)**: experience moat + system conformance → an organizational capability that is hard to replicate.

> Decision-makers need only remember: **the economics of ANE are to exchange deterministic "subtraction" (Cerebellum interception, memory promotion) for the "multiplication" of intelligence (growing stronger with use), rather than piling up "addition" with compute.**

---

## Chapter 32: Release Forms and Audience Views

### 32.1 Why a specification needs multiple release forms

One specification serves three audiences at once, whose needs conflict:

| Audience | Cares about | Does not need | Required form |
|---|---|---|---|
| Adoption decision-makers | value, cost, risk, feasibility | clause details, audit process | executive summary + conformance levels |
| Implementers / architects | precise clauses, interfaces, contracts, gates | background of design trade-offs | full normative text (formal release) |
| Maintainers / governance committee | why it is defined this way, what changed, basis | — | development view (including process layer) |

**Core contradiction**: one document cannot be both "minimal" and "complete." ANE's answer is **single source of truth, multiple projections** (see Chapter 34), rather than maintaining several documents that evolve independently.

### 32.2 Three-layer view model

- **View V1 · Decision Summary Layer**: one-page executive summary + conformance level explanation. Goal: decide "whether to adopt" within 5 minutes.
- **View V2 · Normative Text Layer**: all normative content (axioms, clauses, interfaces, contracts, glossary, conclusion). This is the main body of the **formal release** and the only authoritative text usable for conformance assessment.
- **View V3 · Development Process Layer**: design decision records, change rationale, version history, phase notes. This is exclusive to the **development view**, for traceability only, and **may not serve as a conformance criterion**.

**Iron law**: V2 is the sole authority; V1 may not distort V2 when citing it; V3 may not tamper with V2 when explaining it. Normative statements across the three layers must be word-for-word identical; any difference is a document defect.

### 32.3 View consistency constraints

1. **One-way derivation**: V1 and V3 are derived from or interpret V2; reverse modification of V2 from V1/V3 without synchronization is forbidden.
2. **Same clause source**: all "Clause X" numbers, wording, and semantics are consistent across the three views.
3. **Projection verifiable**: release views must be reproducible from the source through deterministic rules, word-for-word identical (Chapter 34).
4. **Process-layer isolation**: any content bearing version trails, phase markers, or process-record wording belongs only to V3.

---

## Chapter 33: Information Grading and Release Gates

### 33.1 Three-tier information grading (N / E / P)

| Tier | Code | Definition | Typical content | In formal release |
|---|---|---|---|---|
| Normative layer | **N (Normative)** | authoritative statements prescribing "how the system should be implemented" | axioms, clauses, interfaces, contracts, glossary, conclusion | ✅ all must be retained |
| Evidentiary layer | **E (Evidentiary)** | artefacts proving "the implementation conforms to the specification" | design review conclusions, verification records, traces, conformance assessments | ⚠️ trimmed as needed (full text not included by default) |
| Process layer | **P (Process)** | traces recording "how the specification was designed" | version history, phase notes, evolution plans, review rounds, draft notes | ❌ all removed |

**Decision mantra**: if it says "how the system should be" → N; if it says "how we prove/verify" → E; if it says "how this document came to be" → P.

### 33.2 Formal release purity checklist (prohibited items)

The following must not appear in the formal release (any occurrence = gate failure):

1. Version-number iteration trails (historical version wording);
2. Per-round versions, review rounds, continuous-revision timestamps;
3. Full design-review records and review-role labels;
4. Evolution plans, execution discipline, version-increment rules, and other development-process descriptions;
5. Development-history descriptions such as "early versions";
6. Form labels and multi-view release descriptions themselves.

**Boundary note**: external compliance references within the N layer (e.g., "aligned with EU AI Act Art.14") are normative content and are **retained**; this chapter itself, being N layer (prescribing release rules), is retained in the formal edition, but its example version wording is expressed with placeholders.

### 33.3 Release Gate

After the formal release is generated, it must pass the following gates before external release:

| Gate | Check item | Pass criterion |
|---|---|---|
| G1 purity | scan for prohibited keywords from 33.2 | zero hits |
| G2 completeness | word-for-word comparison of N-layer clauses with the source of truth | zero differences |
| G3 consistency | chapter numbering, terminology, anchors | fully aligned |
| G4 renderability | diagram syntax, label closure | no errors |
| G5 attribution | creator attribution retained | hit |

Failure of any item prohibits release — **this is the "anti-self-deception" principle applied to the document itself**: a draft with residual process traces may not masquerade as a formal standard.

---

## Chapter 34: Specification as Artefact: Single Source of Truth and Deterministic Projection

### 34.1 Specification as Artefact (Spec-as-Artefact)

A specification is not a one-off article, but an **artefact under version control, buildable and verifiable**:

- it has a **stable identity** (name + semantic version + creator attribution, see Chapter 22);
- it has a **build process** (projecting different views from the source of truth);
- it has **quality gates** (G1–G5 in Chapter 33);
- it follows **compatibility commitments** (PATCH/MINOR/MAJOR in Chapter 25).

This is fully isomorphic with ANE's requirements for living software systems — **however the specification uses ANE to govern itself is how it requires living systems to govern themselves** (the third self-application of the meta-specification).

### 34.2 Single Source of Truth (SSOT)

- **Development view as the source of truth (SSOT)**: all normative clauses are edited and maintained only in the source.
- **Release views are derived artefacts**: generated from the source through deterministic projection rules; **direct manual editing is forbidden**.
- **No dual writing**: any clause change is made in one place in the source and then re-projected — radically eliminating the risk of "content drift across views."

### 34.3 Deterministic projection rules

Projection is a pure function from the source to the formal release: `Release = Project(Debug, Rules)`. The rule set retains R1 (executive summary without process wording, preface, N-layer content of Chapters 0–34, glossary, conclusion), R2 (remove process descriptions, multi-view release notes, newly added chapter introductions, P-layer process appendices), R3 (header version fixed to the formal identifier, TOC without P-layer appendices, footer without process rounds), R4 (attribution, clause numbering, Mermaid diagrams, and table structure preserved word-for-word).

```mermaid
flowchart LR
  A["Development view - source of truth<br/>SSOT"] -->|"R1 keep N layer"| C["Release view"]
  A -->|"R2 remove P layer"| C
  A -->|"R3 rewrite header"| C
  A -->|"R4 verbatim keep"| C
  C --> G{"Release gate<br/>G1 to G5"}
  G -->|"pass"| R["Publish externally"]
  G -->|"fail"| A
  R -.->|"reproject verbatim diff"| V["Reproducibility verification"]
```

**Reproducibility**: the same source + the same rule set necessarily produce a word-for-word identical release view. If re-projection differs, the rules are ambiguous or manual intervention occurred; fix the rules, not the artefact.

### 34.4 Machine-readable contracts and consistency self-check

The specification should provide machine-readable interface contracts (NTP, experience-record structure, stable IDs, RACI, etc.) so organs can interoperate and be externally verified; and establish a **consistency self-check script** that automatically executes G1–G5 of Chapter 33:

- keyword scanning (zero hits for prohibited items);
- uniqueness of clause numbers, TOC anchors, diagram-count alignment;
- attribution placement, word-for-word diff of N-layer across both versions.

**Significance of this discipline**: turning "anti-self-deception" from a verbal principle into a **repeatedly runnable checker** — the specification no longer relies on humans claiming it is clean, but on machines proving it is clean.

---

## Chapter 35: Multi-Language and Localization Governance

### 35.1 The essence of the problem: translation is a derived view

A multi-language version of a specification is essentially **different language projections of the same N-layer content**, not several independent documents. Therefore:

- **The source of truth is unique**: at any moment only one authoritative language version is the sole source of truth for clauses; this specification uses Chinese as the source and English as the authoritative translation.
- **Translations are derived views**: like the formal release, they must be generated/verified from the source through a deterministic process; "dual writing" (source changed but translation not updated) is forbidden.
- **Terminology is the anchor**: cross-language consistency is guaranteed by a **frozen glossary**, not by translators' improvisation.

### 35.2 Three-language role model

| Role | Definition | Authority | Update method |
|---|---|---|---|
| **Source language** | language used for clause creation and adjudication (this specification = Chinese) | highest; the source prevails in ambiguity | edited directly in the source of truth |
| **Authoritative translation** | translation strictly derived from the source and verified by G7 (this specification = English) | equal effect to the source | derived from source + verification |
| **Reference translation** | community/third-party translation without G7 verification | reference only, not a basis for compliance | independently maintained, marked "non-authoritative" |

**Iron law for ambiguity adjudication**: any semantic divergence between language versions is resolved in favor of the **source language**; reference translations may not serve as evidence for conformance assessment (Chapter 26).

### 35.3 Frozen Glossary

The first engineering task of localization is to establish a **frozen glossary** — once the Chinese–English (and multilingual) mappings of key terms are approved by the governance committee, they are frozen; any change goes through the meta-specification revision process (Chapter 25):

| Source term | Authoritative English translation | Meaning anchor |
|---|---|---|
| Cerebellum (小脑) | Cerebellum | local deterministic high-frequency adjudication layer |
| Main Brain (大脑) | Main Brain / Deliberative Agent | on-demand LLM agent |
| Immune System (免疫系统) | Immune System | multi-layer quality gates + dual-track verification |
| Memory Moat (记忆护城河) | Memory Moat | learning barrier formed by experience store + retrieval augmentation |
| Deterministic Projection (确定性投影) | Deterministic Projection | pure-function release yielding word-for-word identical output from identical input |
| Process Layer / Normative Layer (过程层 / 规范层) | Process Layer / Normative Layer | P-layer / N-layer information grading |

**Freezing discipline**: translation renderings may not drift with versions; new terms must be entered into the table before use; terms not in the table may not appear in key clauses of authoritative translations.

### 35.4 Multi-language artefact governance rules

1. **Version lockstep**: version numbers of the source and all authoritative translations must be identical; when the source bumps version, authoritative translations must be synchronized in the same projection cycle; long-term "Chinese v0.5 / English v0.4" coexistence is not allowed.
2. **Structural alignment**: chapter/clause/axiom/diagram numbers of translations must align **one-to-one** with the source (verified by G6).
3. **Process layer not translated**: P-layer content in the source (design process records, evolution plans) does not enter formal translations — translations are likewise clean projections of the N layer.
4. **Translations traceable**: the header of each authoritative translation is marked "translated from source vX.Y.Z + localization gate G7 passed + verification date."

### 35.5 Localization fidelity gate G7

In addition to G1–G6, multilingual versions must additionally pass **G7, the localization fidelity gate**:

- **G7-a terminology consistency**: hit rate of the frozen glossary in the authoritative translation = 100%, with no unauthorized translation drift.
- **G7-b structural alignment**: chapter/clause/axiom/diagram numbers correspond one-to-one with the source, with no missing or misplaced numbers (assisted by G6).
- **G7-c semantic spot check**: bidirectional back-translation spot checks on every axiom and normative clause; semantic deviation beyond threshold requires human adjudication.
- **G7-d purity inheritance**: translations inherit the N-layer purity of the source — the G1 zero-hit process-trace scan is also run on translations.
- **G7-e version lockstep**: translation header version == source version; otherwise gate failure.

> **Key assertion**: without G7, multilingual means "copying one specification into several that will fight each other." With G7, multilingual means "several authoritative texts of the same law."

---

## Chapter 36: Artefact Naming and Identification Specification

### 36.1 Three elements of naming

The file identifier of every specification artefact consists of three parts, none optional:

```
<topic name> [form suffix] [language identifier] . <extension>
```

| Element | Values | Description |
|---|---|---|
| Topic name | fixed specification brand name | shared by all artefacts of the same specification family; no independent renaming |
| Form suffix | none / `<development form identifier>` | **the formal release has no form suffix**; the development view must have one |
| Language identifier | none (Chinese source) / `-en` (English) or the English name | distinguishes language versions |
| Extension | `.md` / `.html` | delivery format |

### 36.2 Semantic contract of the form suffix

**Core rule: the formal release view has no suffix; the development view has a form identifier.**

- **Formal release** = no form suffix. Reason: the formal version is the "default state"; a recipient seeing a file without a suffix can confirm it is the authoritative clean version, with no need for additional disclaimers in the filename.
- **Development view** = must carry the `<development form identifier>` suffix. Reason: the development view contains process-layer content (audits, evolution plans, version history) and **must be prominently marked in the filename** to prevent it from being mistaken for the formal release.
- **Anti-patterns**: adding suffixes such as "-formal / -final / -release" to the formal version (implying a more formal version exists), or omitting the form identifier on the development view (letting process traces masquerade as a formal specification) — both undermine audience judgment.

### 36.3 Three-track naming instances for this specification

| Artefact | File identifier | Audience | Purity |
|---|---|---|---|
| Formal release | `ANE-Specification-AI-Native-Engineering-Paradigm.md/.html` | implementers, auditors, adoption decision-makers | N layer, G1–G6 all passed |
| Development view | `ANE-Specification-AI-Native-Engineering-Paradigm<development form identifier>.md/.html` | maintainers, governance committee | full P-layer process |
| English authoritative translation | `ANE-Specification-...-en.md/.html` | international audience | N layer, G1–G7 all passed |

### 36.4 Naming stability and change discipline

1. **Published artefact names may not be changed arbitrarily**: once released externally, the filename becomes an external reference contract; renaming requires a minor version bump and registration in the change record.
2. **Form and content must match**: a file labeled "development view" must genuinely contain process-layer content; a file without a suffix must genuinely pass purity gates — name–reality mismatch is a release incident.
3. **Naming validation incorporated into G6**: the projection and delivery process must validate consistency between "form suffix ↔ content purity," preventing a development view from being misnamed as a formal view.

---

## Chapter 37: Structural Integrity and Post-Projection Verification

### 37.1 Problem: keyword purity and structural integrity are two different things

| Dimension | G1 purity gate | G6 structural integrity gate (new in this chapter) |
|---|---|---|
| Check object | words (whether process-trace words appear) | structure (numbering, anchors, pairing, sequence) |
| Meaning of pass | no words that should not appear | structure self-consistent, no breaks, no dangling references |
| Failure example | — | appendix has only B but not A; chapter number skipped; anchor points to deleted content |

**Lesson**: projection deletes whole blocks of content; after deletion, affected numbering must be **re-sequenced** — otherwise the higher the purity, the more hidden the structural break (because no one will look at the vacancy left by the deleted block).

### 37.2 G6 structural integrity gate (six items)

Before delivery, formal releases/translations must pass **G6, the structural integrity gate**, in addition to G1–G5:

- **G6-a appendix continuity**: appendix numbers run continuously from A with no skips. If a P-layer appendix is removed, N-layer appendices must be **renumbered** (continuous from A after renumbering), with TOC, body headings, and anchors updated synchronously.
- **G6-b chapter continuity**: body chapter numbers run continuously from zero/one, with no gaps or duplicates.
- **G6-c clause uniqueness**: each normative clause number is unique, with no duplicate definitions (cross-references do not count as definitions).
- **G6-d valid anchors**: every TOC anchor has a corresponding target in the body; no dangling links to deleted chapters.
- **G6-e diagram pairing**: Mermaid diagram counts match between MD and HTML; HTML `<section>` / `<div>` tags are balanced and closed.
- **G6-f name–reality consistency**: form suffix matches content purity (36.4 in Chapter 36); suffixless files must pass G1, files with the development-view suffix must contain the P layer.

### 37.3 Appendix renumbering rule (root-cause fix for this incident)

Projection rules must explicitly include appendix renumbering:

```
R5 (renumbering): after deleting P-layer appendices, re-sequence retained N-layer appendices as A, B, C... ;
                  update synchronously: TOC entries, body appendix headings, HTML section ids and <span class="num">, anchor references.
```

R5 is consolidated into the projection process, making appendix renumbering reproducible.

### 37.4 Engineering the structural self-check

G6 should not be checked by human eyes, but executed automatically by projection/verification scripts (e.g., `ane_release_projector.py` and the accompanying G1–G6 checker). **The ultimate form of "anti-self-deception" is: the structural correctness of the specification is proven by machines, not claimed by humans.** This is in one lineage with Chapter 34's "specification as artefact" and Chapter 25's "using ANE to govern ANE."

---

## Chapter 38: Inter-Organism Protocol (IOP)

> **【Original to this specification】** IOP = Inter-Organism Protocol. This chapter extends ANE from a single living system to an ecosystem of living systems. NTP (Chapter 5) handles distress inside one organism; IOP handles identification, delegation, and verification **between independent organisms**.

### 38.1 Why a single-organism protocol is not enough

| Dimension | NTP (Ch. 5) | IOP (this chapter) |
|---|---|---|
| Parties | Cerebellum ↔ Main Brain inside one organism | Organism ↔ organism |
| Trust premise | One sovereignty domain, shared ledger | Separate domains, zero trust by default |
| Payload | Compressed features + error code + budget | Capability claim + task digest + credential |
| Memory | Shared hippocampus | **Not shared by default** (38.5) |
| Failure | Route to `DEGRADED` | Refuse collaboration, keep running independently |

**【MUST】** Every cross-organism call goes through IOP. Never expose the internal NTP channel to an external organism's brain.

### 38.2 Four-layer IOP model

| Layer | Name | Solves | Artefact | Level |
|---|---|---|---|---|
| L1 | Identity | Who are you, who answers for you | Organism Card | 【MUST】 |
| L2 | Capability | What can you do, at which tier | Capability Set | 【MUST】 |
| L3 | Messaging | What is this request, where is the evidence | Envelope | 【MUST】 |
| L4 | Trust | Why should I believe you, who is liable | Credential + ledger ref | 【MUST】 |

Layers cannot be skipped: identity before capability, capability before task, credential before execution.

### 38.3 Organism Card

An Organism Card is the minimal, stable, verifiable self-description of an organism. It exposes identity and boundaries, never internals.

```json
{
  "organism_id": "org-7a31",
  "card_version": "1.0",
  "capabilities": ["classify", "digest"],
  "determinacy": "D1",
  "owner": "human:finlei",
  "card_digest": "sha256:309c06e49be85fc3b26eb8c6f2d1b355678aedef027c5521dba6a8e3b5932821"
}
```

| Field | Type | Plain meaning | Why needed | Level |
|---|---|---|---|---|
| `organism_id` | string | Stable identity | Recognize the same organism across sessions | 【MUST】 |
| `card_version` | string | Card format version | Capability evolves; card must be versioned | 【MUST】 |
| `capabilities` | string[] | Promised capability names | Undeclared capability may not be invoked | 【MUST】 |
| `determinacy` | enum D0–D3 | Highest determinacy tier accepted | Prevents delegating D0 work to a D2-only peer | 【MUST】 |
| `owner` | string | Ultimately responsible human | Axiom 5: liability must land on an accountable subject | 【MUST】 |
| `card_digest` | string | Card fingerprint | Anti-tampering during handshake | 【MUST】 |

**【MUST】** A card must not contain implementation details, model vendors, or secrets. **【MUST】** Card changes require a new `card_version` and a recomputed digest.

### 38.4 Envelope

The envelope carries "who to whom, what, where the evidence is". **The payload body is never inlined** — the same discipline as `candidate.digest` in 5.4.

```json
{
  "iop_version": "1.0",
  "msg_id": "m-4c81",
  "from": "org-7a31",
  "to": "org-9b42",
  "type": "TASK_DELEGATE",
  "payload_ref": "sha256:74490ea0feecf6e8246f97cc81c12544f136f596eb596cbd4ccbeed2c7ec6cbe",
  "payload_format": "ANS-1",
  "traceparent": "00-0af7651916cd43dd8448eb211c80319c-b7ad6b7169203331-01",
  "auth_ref": "cred-9d02",
  "ts": "2026-11-21T04:00:00Z",
  "ttl_ms": 30000,
  "determinacy_ceiling": "D1"
}
```

| Field | Plain meaning | Level |
|---|---|---|
| `iop_version` | Protocol version | 【MUST】 |
| `msg_id` | Unique message ID for dedup and replay | 【MUST】 |
| `from` / `to` | Parties, checked against cards | 【MUST】 |
| `type` | `CAPABILITY_QUERY` / `CAPABILITY_ADVERTISE` / `TASK_DELEGATE` / `RESULT_REPORT` / `VETO` | 【MUST】 |
| `payload_ref` | Digest instead of body | 【MUST】 |
| `payload_format` | Fixed to `ANS-1` so digests can be recomputed | 【MUST】 |
| `traceparent` | Distributed trace ID (**referenced** from W3C Trace Context) | 【SHOULD】 |
| `auth_ref` | Credential reference; requests without one are rejected | 【MUST】 |
| `ts` / `ttl_ms` | Timestamp and expiry to stop replay | 【MUST】 |
| `determinacy_ceiling` | Highest determinacy this message may exercise | 【MUST】 |

**【MUST】** Verify card digest, credential, and `ttl_ms` before accepting; discard and log on any failure. **【MAY】** Batch envelopes in high-throughput settings, but each keeps its own `auth_ref`.

### 38.5 Trust boundaries

| Principle | Meaning | Level |
|---|---|---|
| **No shared memory** | A peer never opens its hippocampus; only `digest`-compressed evidence crosses | 【MUST】 |
| **No inherited capability** | Calling a capability grants no permission; credentials are not forwarded | 【MUST】 |
| **No transferred liability** | The delegator remains responsible | 【MUST】 |
| **Veto retained** | Either side may issue `VETO` at any time | 【MUST】 |

### 38.6 Mandatory and optional

| Item | Level |
|---|---|
| Card identity + digest, capability + determinacy declaration | 【MUST】 |
| Six mandatory envelope fields, digest-only payload, credential + TTL | 【MUST】 |
| `traceparent` | 【SHOULD】 |
| Batched envelopes | 【MAY】 |

---

## Chapter 39: Suite Composition

> **【Original to this specification】** A suite is a temporary capability unit composed of independent organisms under a declarative contract. Composition is not fusion: members keep their own lifecycle, owner, and memory boundary.

### 39.1 Declarative contracts, not implicit fusion

| Approach | Risk | Level |
|---|---|---|
| **Declarative contract** (suite manifest) | Configuration overhead | 【MUST】 |
| Implicit shared memory | Memory poisoning, unclear liability | 【MUST NOT】 |
| Hard-coded call chain | One upgrade breaks the whole chain | 【MUST NOT】 |

### 39.2 Suite Manifest

```json
{
  "suite_id": "suite-1f2e",
  "members": ["org-7a31", "org-9b42"],
  "binding": "declarative",
  "suite_digest": "sha256:41cc1149e9108d1d286063a04c38143bee03aefdce7148ade900ef3c400065a5"
}
```

| Field | Plain meaning | Level |
|---|---|---|
| `suite_id` | Stable suite identity | 【MUST】 |
| `members` | Member organism IDs | 【MUST】 |
| `binding` | Fixed to `declarative`, banning implicit fusion at protocol level | 【MUST】 |
| `suite_digest` | Manifest fingerprint against silent member swapping | 【MUST】 |

**【MUST】** A suite may not lower any member's determinacy floor nor exceed the highest `determinacy` among members.

### 39.3 Three composition modes

| Mode | Structure | Use case | Level |
|---|---|---|---|
| Parallel | Same task, cross-verified results | High-assurance judgment | 【SHOULD】 |
| Pipeline | A's digest feeds B | Staged processing | 【SHOULD】 |
| Federation | Independent runs, conclusions only | Privacy-sensitive cross-domain work | 【MAY】 |

### 39.4 Weakest-link protection

- **【MUST】** Verify each member's card digest and promotion audit (24.3) before admission.
- **【MUST】** If any member trips a circuit breaker (21.4), the whole suite degrades — no "sick assembly".
- **【MUST】** D0 affairs are never delegated into a suite; only the human sovereignty layer may handle them.
- **【MAY】** Run member-replacement drills for resilience.

### 39.5 Retirement

Suites are temporary. **【MUST】** Invalidate the manifest and recompute `suite_digest` when the task ends or a member changes. **【MUST】** Retain all evidence and ledger entries: a suite may dissolve, liability may not.

### 39.6 Mandatory and optional

| Item | Level |
|---|---|
| Declarative manifest + digest, admission check, D0 non-delegation, breaker linkage | 【MUST】 |
| Parallel / pipeline modes | 【SHOULD】 |
| Federation, replacement drills | 【MAY】 |

---

## Chapter 40: Evolution Ladder toward an AGI Organism

> **【Original to this specification】** This chapter does not predict when AGI arrives; it defines how a software organism grades its capability boundary while sovereignty never decays.

### 40.1 Evolution is boundary expansion, not permission inflation

| Misconception | Correct reading | Level |
|---|---|---|
| "Stronger AGI automatically earns more authority" | Authority is granted explicitly by humans only | 【MUST】 |
| "Self-improvement may recurse without limit" | Recursion is bounded and every step leaves a verifiable credential | 【MUST】 |
| "Stronger intelligence replaces sovereignty" | Sovereignty is non-delegable (25.5) | 【MUST】 |

### 40.2 Five capability tiers A0–A4

| Tier | Name | Boundary | Authorization | Level |
|---|---|---|---|---|
| A0 | Reflex | Deterministic rules only; `UnknownSignal` on miss | No per-action approval | 【MUST】 start |
| A1 | Memory | Rules + promoted experience | Promotion needs human endorsement | 【MUST】 |
| A2 | Coordinator | A1 + external capability calls | Tool gates (15.6) | 【SHOULD】 |
| A3 | Reasoner | A2 + generalization; proposals only | Dual-track + human review per adoption | 【SHOULD】 |
| A4 | Evolver | A3 + controlled self-improvement proposals | Full promotion audit + human signature | 【MAY】 |

**【MUST】** A4 and above never receive D0 authority. **【MUST】** No direct jump from A3 execution to A4.

### 40.3 Non-decaying authority and bounded recursion

| Constraint | Meaning | Level |
|---|---|---|
| Non-decaying authority | Human veto, breaker, and audit rights never shrink | 【MUST】 |
| Bounded recursion | Improvement depth capped; over the cap returns to human approval | 【MUST】 |
| Reversible capability | Every tier can fall back to a lower tier, drilled in advance | 【MUST】 |
| Credential per step | Every upgrade leaves a verifiable credential in the ledger | 【MUST】 |

### 40.3b Admission checklist before enabling A4

> A4【MAY】does not mean "enable at will". The following is the **precondition gate** for A4; every item is 【MUST】. Failure of any item keeps the system at A3 — no "enable first, fix later".

| # | Admission condition | Verifiable evidence | Level |
|---|---|---|---|
| 1 | Written human-sovereignty authorization | Signature + scope + validity + recovery plan complete (42.5) | 【MUST】 |
| 2 | Promotion audit passed | Promotion record (24.3) contains N independent reproductions and anti-inbreeding check | 【MUST】 |
| 3 | No D0 authority | Permission list explicitly denies D0 to A4, not merely "unconfigured" | 【MUST】 |
| 4 | Recursion cap configured | `max_recursion_depth` is a finite integer; over the cap returns to human approval | 【MUST】 |
| 5 | Dual-track verification passed | Improvement Proposal accepted only after deterministic and intelligent verification agree (Ch.7) | 【MUST】 |
| 6 | Kill-switch drill executed | Human breaker can cut A4's improvement capability within a bounded time; drill in ledger | 【MUST】 |
| 7 | Fallback path drilled | A4→A3 fall-back steps, data and credential retention verified (40.3) | 【MUST】 |
| 8 | Full-chain replay | Proposal, evidence, signature and adoption decision replayable from the ledger | 【MUST】 |
| 9 | Validity and auto-review | A4 authorization has a review date; lapse degrades automatically (42.5) | 【SHOULD】 |
| 10 | Independent third-party audit | In high-regulation contexts an external auditor confirms the above | 【MAY】 |

> **【MUST】** The admission result is written into `evidence_refs` of the evolution attestation (40.4) and bound to `attestation_digest`; **【MUST】** on expiry or failure of any condition, automatically fall back to A3 with no manual "temporary waiver" (42.5).

### 40.4 Evolution Attestation

```json
{
  "organism_id": "org-7a31",
  "level": "A3",
  "evidence_refs": ["exp_077", "run_2048"],
  "attestation_digest": "sha256:7326a58cd20787f5dd97e8cb551354360aff2abe48e351c01ce14c1d28068f58"
}
```

| Field | Plain meaning | Level |
|---|---|---|
| `organism_id` | Which organism upgraded | 【MUST】 |
| `level` | Target tier A0–A4 | 【MUST】 |
| `evidence_refs` | Evidence IDs — upgrades rely on evidence, not claims | 【MUST】 |
| `attestation_digest` | Anti-forgery, replayable fingerprint | 【MUST】 |

### 40.5 RSI compatibility floor

**【Referenced】** RSI is an upper-bound reference, not a promise. **【MUST】** Three floors hold for any RSI form: human breaker, replayable decisions, traceable liability. **【MAY】** Reserve interfaces for A4; reservation is not activation.

### 40.6 Mandatory and optional

| Item | Level |
|---|---|
| A0/A1 baseline, non-decaying authority, bounded recursion, reversibility, attestation | 【MUST】 |
| A2/A3 | 【SHOULD】 |
| A4, RSI interface reservation | 【MAY】 |

---

## Chapter 41: Communication Data Format, Storage, and Connectivity

### 41.1 Data temperature tiers

| Tier | Holds | Retention | Level |
|---|---|---|---|
| Hot | Rules, state machine, current context | Process lifetime | 【MUST】 |
| Warm | Experience records, promotion audits, recent ledger | Migratable, rebuildable | 【MUST】 |
| Cold | Audit logs, evidence packs | Append-only, searchable | 【SHOULD】 |
| Frozen | Legal retention, liability credentials | Write-once | 【MAY】 |

**【MUST】** Hot data is never persisted to an external service. **【MUST】** Migrating warm data across organisms transfers digests only, never raw memory.

### 41.2 Three format classes

| Class | Format | Prohibited | Level |
|---|---|---|---|
| Envelope | ANS-1 JSON (38.4) | Inlined body, glosses inside values | 【MUST】 |
| Digest | `sha256:<64 lowercase hex>` | Truncated or non-hex digests | 【MUST】 |
| Credential | Unforgeable signature/token ref bound to `msg_id` + `ttl_ms` | Plaintext secrets, replayable tokens | 【MUST】 |

### 41.3 Storage: local-first, layered, migratable

- **【MUST】** Local-first: routine transactions never depend on remote storage.
- **【MUST】** Rebuildable: warm data can be reconstructed from the ledger and evidence packs.
- **【SHOULD】** Decouple tiers so one backend failure cannot take down all layers.
- **【MAY】** Cross-device migration preserving `organism_id` and experience lineage.

### 41.4 Connectivity tri-state

| State | Trigger | Allowed | Level |
|---|---|---|---|
| OFFLINE_FIRST | Default | Local rules + promoted experience handle all routine work | 【MUST】 |
| ON_DEMAND | Local miss + authorization | IOP request or Main Brain call under `budget_hint` | 【SHOULD】 |
| DEGRADED | Timeout / unreachable / budget exhausted | Fall back to Cerebellum-only L2 (21.3b); no guessing | 【MUST】 |

> Must a living organism be online? **It may work offline, but must not only work online.** Connectivity is an enhancement 【SHOULD】; offline capability is a survival floor 【MUST】.

| Risk | Countermeasure | Level |
|---|---|---|
| Data leakage | Transmit digests/features only | 【MUST】 |
| Supply-chain attack | Gate every carrier and tool (5.6 / 15.6) | 【MUST】 |
| Availability dependency | Timeout always degrades | 【MUST】 |
| Cross-sovereignty flow | Align with 20.2; block unlawful transfer | 【MUST】 |

### 41.5 Privacy across organisms

**【MUST】** When an organism executes forgetting (24.4), it notifies peers that received related digests. **【MUST】** Frozen personal data needs a legal basis, not merely audit convenience. **【MAY】** Keep a privacy budget ledger of cumulative outbound volume.

### 41.6 Mandatory and optional

| Item | Level |
|---|---|
| Hot layer never externalized, ANS-1 digests, offline-first + degraded | 【MUST】 |
| On-demand connectivity; cold/frozen tiers | 【SHOULD】/【MAY】 |
| Privacy budget ledger | 【MAY】 |

---

## Chapter 42: Normative Levels and Mandatory Checklist

> **【Referenced】** MUST / SHOULD / MAY follow RFC 2119 and RFC 8174 conventions (**referenced**), adapted into ANE's Chinese labels.

### 42.1 Four labels

| Label | English | Meaning | Consequence |
|---|---|---|---|
| 【MUST】 | MUST / REQUIRED | Mandatory | ANE-CONF fails if unmet |
| 【SHOULD】 | SHOULD / RECOMMENDED | Default expectation | Allowed with written rationale |
| 【MAY】 | MAY / OPTIONAL | Discretionary | No impact |
| 【MUST NOT】 | MUST NOT | Absolutely forbidden | Violates constitutional red line (25.5) |

### 42.2 Syntax and scope

- **【MUST】** Every normative clause carries exactly one level label.
- **【MUST】** The label sits next to the clause, not collected at chapter end.
- **【SHOULD】** Mixed-level clauses label each item separately.
- **【MAY】** The development view adds origin labels (original/referenced); the formal release keeps normative levels.

### 42.3 Mandatory quick reference

| Chapters | Mandatory items |
|---|---|
| 0–3 | Seven axioms, seven-organ model, D0–D3 |
| 4 | Cerebellum hard boundaries: offline / growable / no speculation |
| 5 | Proposal-only brain, NTP iron laws, ANS-1, binding credential |
| 6–9 | Promotion audit, dual-track verification, sovereignty, two folds |
| 10–21 | Flywheel, five-step order, compliance, fail-safe |
| 22–37 | Stable IDs, AI-BOM, memory isolation, single source, projection, G7 |
| 38 | Card, capability, envelope fields, credential, no shared memory |
| 39 | Declarative suite, admission, D0 non-delegation, breaker linkage |
| 40 | Non-decaying authority, bounded recursion, reversibility, attestation, A4 ten-item admission checklist (40.3b) |
| 41 | Local-first, ANS-1, offline-first and degraded |
| 42 | Four-level labels, per-clause labeling, written exceptions |
| 43 | Legacy fitness tiers, five-stage surgery, strangler dual-run, state migration, non-convertible isolation |

### 42.4 Conformance and exceptions

**【MUST】** ANE-CONF passes only when all 【MUST】 items pass and no 【MUST NOT】 is violated. **【MUST】** Conclusions state deviations with rationale — no bare pass/fail. **【MUST】** Any exception to a 【MUST】 requires written human approval with scope, expiry, and recovery plan. **【MUST】** Exceptions never touch constitutional red lines. **【MAY】** Exceptions auto-expire.

## Chapter 43 · Converting Legacy Software into a Living System

> **【Original to this specification】** This chapter answers a practical question: **how does an already-running legacy system become a living system conforming to this specification, step by step?** Chapter 27 gives the organization-level "six adoption steps" (macro path); this chapter gives the "surgical procedure" for a single system (micro tactics). They complement each other: Ch.27 decides whether and how far to go; Ch.43 decides where to make the incision.

### 43.1 Stance: no rewrite, progressive replacement

> Traces to Axiom 3 (prove what can be proved) and the adoption principles (27.1). Conversion is not a teardown — it is **block-by-block replacement of a running system, fully reversible throughout**.

| Stance | Meaning | Failure if violated | Level |
|---|---|---|---|
| **No wholesale rewrite** | Cut in at a local high-value module; no one-shot full rewrite | Uncontrolled risk, no rollback | 【MUST】 |
| **Observe before change** | Do not alter decision logic before interaction tracing (13.5) exists | Change without knowing right/wrong | 【MUST】 |
| **Static first** | Fix the deterministic base (types/state machine/invariants) before adding intelligence | Building on quicksand | 【MUST】 |
| **Dual-track reversible** | New and old coexist each stage; switch only after verification | Switching equals incident | 【MUST】 |

### 43.2 Legacy fitness tiers

**【Original to this specification】** Not every system suits the same degree of conversion. Classify before cutting to avoid "one size fits all".

| Tier | Legacy traits | Conversion strategy | Target tier | Level |
|---|---|---|---|---|
| **T1 easy** | Clear state machine, enumerable rules, defined boundaries | Apply the five-stage surgery (43.3) directly | L4–L5 | 【SHOULD】 |
| **T2 isolate** | Mixed logic, no state machine, stable interfaces | Add anti-corruption layer + observation, then strangler-replace module by module | L2–L4 | 【SHOULD】 |
| **T3 wrap** | Legacy closed-source / unmodifiable core | Connect as external capability via IOP (Ch.38); do not convert internals | As-is | 【MAY】 |
| **T4 avoid** | Hard real-time deadlines, legally immutable flows | Add observation + sovereignty layer around it; core untouched | L0–L1 | 【MUST】 preserve |

> **【MUST】** T3/T4 components must not be declared as converted living systems; **【MUST】** the tier decision is written to the conversion ledger as input to conformance assessment (ANE-CONF).

### 43.3 Five-stage conversion surgery

| Stage | Action (organ mapping) | Entry condition | Exit verification | Level |
|---|---|---|---|---|
| ① Observation implant (immunity pre) | Add L1/L2/L3 trace logs with trace-id (13.5), record only | Grey-deployable | Key paths fully traced and replayable | 【MUST】 |
| ② Base fixation (skeleton) | Extract D0 immutable core, add types/state machine/invariants/contract tests | Observation in place | Provable base with rollback point | 【MUST】 |
| ③ Cerebellum implant (cerebellum) | Sink high-frequency if-else rules into local deterministic layer; throw `UnknownSignal` on miss | Base stable | Local interception rate met | 【MUST】 |
| ④ Memory loop (hippocampus) | Attach experience records, read-only retrieval first, write only after validation (Ch.6) | Cerebellum ready | Similar questions no longer reach the brain | 【SHOULD】 |
| ⑤ Sovereignty + immunity (sovereignty + immunity) | Add dual-fold authorization (13.4), dual-track verification (Ch.7), breaker (21.4) | Memory active | Breaker drill passed, human can cut off | 【MUST】 |
| ⑥ Self-heal + flywheel (self-heal) | Enable automatic repair and sense→consolidate flywheel (Ch.8/11) | Immunity mature | Self-heal success rate met | 【MAY】 |

> Stage ⑥ matches step ⑥ of Ch.27 as a high-risk option; **【MUST】** enabling ⑥ before passing ⑤ is forbidden.

### 43.4 Strangler replacement and dual-track running

**【Adopted】** The Strangler Fig Pattern is an established industry practice for progressive replacement (**adopted**), adapted here to living-system conversion.

```mermaid
flowchart LR
    A["Legacy system<br/>all traffic"] --> B["Front router<br/>shadow mode"]
    B --> C["Dual-track<br/>record only"]
    C --> D["Small grey release<br/>1%→5%→25%"]
    D --> E["New living system<br/>full traffic"]
    E --> F["Legacy retired<br/>evidence archived"]
```

| Mechanism | Practice | Key discipline | Level |
|---|---|---|---|
| Shadow mode | New and old process same input; new produces output without effect | Compare diffs, no side effects | 【MUST】 |
| Dual-track consistency | Compare new/old output by digest; stop rollout if diff exceeds threshold | Visible diffs before scaling | 【MUST】 |
| Small grey release | Scale 1%→5%→25%→100%, SLO each step | Auto-rollback on breach (27.4) | 【MUST】 |
| Front router | Split traffic at a stable entry, avoid changing callers | Router itself observable and reversible | 【SHOULD】 |
| Legacy retirement | Retire after stable full traffic; archive evidence and ledger | Retireable but responsibility persists (39.5) | 【MUST】 |

### 43.5 State and data migration

| Data tier | Migration strategy (per 41.1 temperature tiers) | Forbidden | Level |
|---|---|---|---|
| Hot (rules/state/context) | Rebuild in new cerebellum, do not copy runtime memory from legacy | Direct memory-state copy | 【MUST】 |
| Warm (experience/audit/recent ledger) | Migrate only promoted experience digests and evidence refs, write after validation | Migrate raw unverified experience | 【MUST】 |
| Cold (audit logs/evidence) | Archive as-is, keep append-only and searchable | Clear history during conversion | 【MUST】 |
| Frozen (legal retention) | Do not migrate or rewrite; register reference in new system | Rewrite legal credentials | 【MUST】 |

> **【MUST】** Keep `organism_id` and experience lineage continuous during conversion so the responsibility chain holds (41.3); **【MUST】** cross-sovereign data migration follows 20.2 compliance alignment.

### 43.6 Non-convertible components and failure modes

| Component / failure mode | Handling | Level |
|---|---|---|
| Hard real-time deadline logic | Keep in deterministic layer, never delegate to intelligence (P1) | 【MUST】 |
| Legally immutable flows | Keep as-is, add sovereignty observation only | 【MUST】 |
| Closed-source unmodifiable core | Connect via IOP as external capability (T3) | 【MAY】 |
| "Two truths" coexisting too long | Set a conversion deadline; force convergence or rollback | 【MUST】 |
| Experience store polluted before governance | Insist on write-after-validation (Axiom 4) | 【MUST】 |
| Skip observation, go straight to self-heal | Forbidden (43.1) | 【MUST NOT】 |

### 43.7 Conversion completion criteria

**【MUST】** Declare conversion complete only when: ① target modules pass conformance checks at their declared tier (Ch.26); ② legacy system retired or explicitly labeled T3/T4 external/immutable core; ③ conversion ledger, evidence and rollback records fully archived; ④ human sovereignty layer confirms in writing. **【SHOULD】** Run a full observation period with no major degradation before closing the conversion ledger. **【MAY】** Publish an externally verifiable conversion report so ecosystem partners can check capability boundaries (Ch.38).

### 43.8 Chapter mandatory/optional checklist

| Item | Level | Rationale |
|---|---|---|
| No wholesale rewrite, observe before change | 【MUST】 | Control risk surface |
| Legacy fitness tiers (T1–T4) | 【MUST】 | Avoid one-size-fits-all |
| Five-stage surgery ①–⑤ | 【MUST】 | Skeleton and sovereignty baseline |
| Strangler dual-track + grey release + rollback | 【MUST】 | Switch safety |
| Tiered state migration, continuous responsibility chain | 【MUST】 | Memory moat and compliance |
| Self-heal flywheel stage ⑥ | 【MAY】 | High risk, needs mature immunity |
| Closed-source core via IOP | 【MAY】 | Depends on legacy structure |
| External conversion report | 【MAY】 | Ecosystem collaboration enhancement |

### 43.9 Machine-readable conversion ledger

**【Original to this specification】** Clause 43.2 requires that the fitness-tier conclusion be written into a conversion ledger. This section gives a machine-readable sample and field glossary so that tiering, stage exit verification, grey-release decisions and completion criteria can be checked by a program. The contract is defined in `schemas/conversion-1.0.schema.json` and routed automatically by `tools/validate_ntp.py` on payload markers.

**【MUST】** A conversion ledger MUST pass the conversion Schema validation and its `conversion_digest` MUST be reproducible by ANS-1 canonicalization; otherwise it MUST NOT be used as input to conformance assessment (ANE-CONF).

```json
{
  "conversion_version": "1.0",
  "conversion_id": "conv-legacy-core-01",
  "organism_id": "org-legacy-7a31",
  "fitness_tier": "T2",
  "target_tier": "L4",
  "stages": [
    { "stage_id": "OBSERVE", "state": "EXIT_VERIFIED", "exit_verified": true, "evidence_ref": "trace:2026-11-20/core-path" },
    { "stage_id": "BASE", "state": "EXIT_VERIFIED", "exit_verified": true, "evidence_ref": "test:suite-d0-invariants" },
    { "stage_id": "CEREBELLUM", "state": "EXIT_VERIFIED", "exit_verified": true, "evidence_ref": "metric:local-intercept-92pct" },
    { "stage_id": "MEMORY", "state": "IN_PROGRESS", "exit_verified": false, "evidence_ref": "review:memory-readonly-2026-11-21" },
    { "stage_id": "SOVEREIGNTY", "state": "NOT_STARTED", "exit_verified": false, "evidence_ref": "pending:sovereignty-cutover" }
  ],
  "gray_release": { "mode": "SHADOW", "current_step": "SHADOW", "diff_ratio": 0.012, "rollback_ready": true, "daily_readout": true },
  "data_migration": [
    { "temperature": "HOT", "strategy": "rebuild-in-cerebellum", "forbidden": false },
    { "temperature": "WARM", "strategy": "verified-digest-only", "forbidden": false },
    { "temperature": "COLD", "strategy": "archive-append-only", "forbidden": false },
    { "temperature": "FROZEN", "strategy": "register-reference-only", "forbidden": false }
  ],
  "non_convertible": [
    { "component": "hard-real-time-loop", "disposition": "keep-in-deterministic-layer", "declared_external": false }
  ],
  "completion": { "conformity_passed": false, "old_retired_or_declared": false, "ledger_archived": false, "human_signoff": false, "observation_cycle_done": false },
  "conversion_digest": "sha256:be5665230dccdff22f251cbb51f59cbc68e6f1e78aa25dc8442c891e07906434"
}
```

| Field | Type | Plain meaning | Why needed | Source of value |
|---|---|---|---|---|
| `conversion_version` | string | Ledger format version, fixed `1.0` | Old ledgers stay readable as the contract evolves | Schema `const` |
| `conversion_id` | string | Stable number for this conversion | Multiple conversions cannot be confused | `conv-` + lowercase id |
| `organism_id` | string | Identity of the system being converted | Responsibility chain stays continuous (41.3) | Ch.41 identity registry |
| `fitness_tier` | enum | Legacy fitness tier T1–T4 | One-size-fits-all conversion is unsafe | 43.2 tiering |
| `target_tier` | enum | Target maturity L0–L5, or unchanged | Completion criteria need a decidable target | Ch.26 maturity model |
| `stages` | array | Five surgery stages with exit-verification evidence | Stage ⑤ must pass before ⑥ may open | 43.3 exit verification |
| `gray_release` | object | Current grey-release step and diff ratio | Release must stop when diff exceeds threshold | 43.4 dual-track discipline |
| `data_migration` | array | Four temperature layers with strategies and forbidden flags | Prevents direct copy of runtime memory state | 43.5 + 41.1 |
| `non_convertible` | array | Non-convertible components and external-declaration state | T3/T4 must not pose as converted | 43.6 |
| `completion` | object | Five boolean completion criteria | Completion must be checkable item by item | 43.7 |
| `conversion_digest` | string | ANS-1 digest of the whole record | Ledger tampering becomes detectable | ANS-1 recomputation |

### 43.10 Three lifecycle states of a conversion ledger

**【Original to this specification】** The single sample in 43.9 shows only an in-progress state. The lifecycle is determined by field combinations and has three states: BLOCKED (stage exit interrupted), ROLLED_BACK (grey release retreated), CLOSED (conversion completed). All three MUST satisfy cross-field semantic constraints enforced by `tools/validate_ntp.py`.

**【MUST】** A `BLOCKED` stage MUST have `exit_verified` = false; an `EXIT_VERIFIED` stage MUST have `exit_verified` = true.

**【MUST】** A `RETIRED` current_step requires `RETIRED` mode; when all five completion criteria are true, every stage MUST be `EXIT_VERIFIED` or `SKIPPED`, and the grey-release mode MUST be `RETIRED`.

| State | Determining field combination | Semantic constraint |
|---|---|---|
| BLOCKED | any stage state=BLOCKED with exit_verified=false | no further rollout; rollback point must be ready |
| ROLLED_BACK | current_step retreated to SHADOW with diff_ratio above threshold | daily readout MUST be true; retain rollback evidence |
| CLOSED | all stages EXIT_VERIFIED or SKIPPED, completion all true | mode RETIRED, ledger archived and human sovereignty confirmed |

**【MUST】** All three payloads MUST pass Schema and cross-field semantic validation; any failure makes them inadmissible as conformance-assessment input.

#### 43.10.1 Stage interrupted (BLOCKED)

```json
{
  "conversion_version": "1.0",
  "conversion_id": "conv-legacy-core-blocked-01",
  "organism_id": "org-legacy-7a31",
  "fitness_tier": "T3",
  "target_tier": "L2",
  "stages": [
    {
      "stage_id": "OBSERVE",
      "state": "EXIT_VERIFIED",
      "exit_verified": true,
      "evidence_ref": "trace:2026-11-20/core-path"
    },
    {
      "stage_id": "BASE",
      "state": "EXIT_VERIFIED",
      "exit_verified": true,
      "evidence_ref": "test:suite-d0-invariants"
    },
    {
      "stage_id": "CEREBELLUM",
      "state": "BLOCKED",
      "exit_verified": false,
      "evidence_ref": "block:determinism-boundary-unresolved"
    },
    {
      "stage_id": "MEMORY",
      "state": "NOT_STARTED",
      "exit_verified": false,
      "evidence_ref": "pending:memory-readonly"
    },
    {
      "stage_id": "SOVEREIGNTY",
      "state": "NOT_STARTED",
      "exit_verified": false,
      "evidence_ref": "pending:sovereignty-cutover"
    }
  ],
  "gray_release": {
    "mode": "SHADOW",
    "current_step": "SHADOW",
    "diff_ratio": 0.37,
    "rollback_ready": true,
    "daily_readout": true
  },
  "data_migration": [
    {
      "temperature": "HOT",
      "strategy": "rebuild-in-cerebellum",
      "forbidden": false
    },
    {
      "temperature": "WARM",
      "strategy": "verified-digest-only",
      "forbidden": false
    },
    {
      "temperature": "COLD",
      "strategy": "archive-append-only",
      "forbidden": false
    },
    {
      "temperature": "FROZEN",
      "strategy": "register-reference-only",
      "forbidden": false
    }
  ],
  "non_convertible": [
    {
      "component": "hard-real-time-loop",
      "disposition": "keep-in-deterministic-layer",
      "declared_external": false
    }
  ],
  "completion": {
    "conformity_passed": false,
    "old_retired_or_declared": false,
    "ledger_archived": false,
    "human_signoff": false,
    "observation_cycle_done": false
  },
  "conversion_digest": "sha256:43cf3369e6c6415c43fb5bc22e49c00ee3225b7e8969f3e8e163c3d90f03933e"
}
```

#### 43.10.2 Grey release retreated (ROLLED_BACK)

```json
{
  "conversion_version": "1.0",
  "conversion_id": "conv-legacy-core-rollback-01",
  "organism_id": "org-legacy-7a31",
  "fitness_tier": "T2",
  "target_tier": "L3",
  "stages": [
    {
      "stage_id": "OBSERVE",
      "state": "EXIT_VERIFIED",
      "exit_verified": true,
      "evidence_ref": "trace:2026-11-20/core-path"
    },
    {
      "stage_id": "BASE",
      "state": "EXIT_VERIFIED",
      "exit_verified": true,
      "evidence_ref": "test:suite-d0-invariants"
    },
    {
      "stage_id": "CEREBELLUM",
      "state": "EXIT_VERIFIED",
      "exit_verified": true,
      "evidence_ref": "metric:local-intercept-92pct"
    },
    {
      "stage_id": "MEMORY",
      "state": "EXIT_VERIFIED",
      "exit_verified": true,
      "evidence_ref": "verify:memory-readonly-digest"
    },
    {
      "stage_id": "SOVEREIGNTY",
      "state": "BLOCKED",
      "exit_verified": false,
      "evidence_ref": "rollback:diff-ratio-above-threshold"
    }
  ],
  "gray_release": {
    "mode": "DUAL_TRACK",
    "current_step": "SHADOW",
    "diff_ratio": 0.42,
    "rollback_ready": true,
    "daily_readout": true
  },
  "data_migration": [
    {
      "temperature": "HOT",
      "strategy": "rebuild-in-cerebellum",
      "forbidden": false
    },
    {
      "temperature": "WARM",
      "strategy": "verified-digest-only",
      "forbidden": false
    },
    {
      "temperature": "COLD",
      "strategy": "archive-append-only",
      "forbidden": false
    },
    {
      "temperature": "FROZEN",
      "strategy": "register-reference-only",
      "forbidden": false
    }
  ],
  "non_convertible": [
    {
      "component": "hard-real-time-loop",
      "disposition": "keep-in-deterministic-layer",
      "declared_external": false
    }
  ],
  "completion": {
    "conformity_passed": false,
    "old_retired_or_declared": false,
    "ledger_archived": false,
    "human_signoff": false,
    "observation_cycle_done": false
  },
  "conversion_digest": "sha256:5d653ad8848c3a86358c0458b6ff0dac84ef91bc8554178267ba5fc15a0588bc"
}
```

#### 43.10.3 Completed and closed (CLOSED)

```json
{
  "conversion_version": "1.0",
  "conversion_id": "conv-legacy-core-closed-01",
  "organism_id": "org-legacy-7a31",
  "fitness_tier": "T1",
  "target_tier": "L4",
  "stages": [
    {
      "stage_id": "OBSERVE",
      "state": "EXIT_VERIFIED",
      "exit_verified": true,
      "evidence_ref": "trace:2026-11-20/core-path"
    },
    {
      "stage_id": "BASE",
      "state": "EXIT_VERIFIED",
      "exit_verified": true,
      "evidence_ref": "test:suite-d0-invariants"
    },
    {
      "stage_id": "CEREBELLUM",
      "state": "EXIT_VERIFIED",
      "exit_verified": true,
      "evidence_ref": "metric:local-intercept-92pct"
    },
    {
      "stage_id": "MEMORY",
      "state": "EXIT_VERIFIED",
      "exit_verified": true,
      "evidence_ref": "verify:memory-readonly-digest"
    },
    {
      "stage_id": "SOVEREIGNTY",
      "state": "EXIT_VERIFIED",
      "exit_verified": true,
      "evidence_ref": "audit:human-sovereignty-signoff"
    },
    {
      "stage_id": "SELF_HEAL",
      "state": "EXIT_VERIFIED",
      "exit_verified": true,
      "evidence_ref": "metric:flywheel-observation-cycle"
    }
  ],
  "gray_release": {
    "mode": "RETIRED",
    "current_step": "RETIRED",
    "diff_ratio": 0.0,
    "rollback_ready": true,
    "daily_readout": true
  },
  "data_migration": [
    {
      "temperature": "HOT",
      "strategy": "rebuild-in-cerebellum",
      "forbidden": false
    },
    {
      "temperature": "WARM",
      "strategy": "verified-digest-only",
      "forbidden": false
    },
    {
      "temperature": "COLD",
      "strategy": "archive-append-only",
      "forbidden": false
    },
    {
      "temperature": "FROZEN",
      "strategy": "register-reference-only",
      "forbidden": false
    }
  ],
  "non_convertible": [
    {
      "component": "hard-real-time-loop",
      "disposition": "keep-in-deterministic-layer",
      "declared_external": false
    }
  ],
  "completion": {
    "conformity_passed": true,
    "old_retired_or_declared": true,
    "ledger_archived": true,
    "human_signoff": true,
    "observation_cycle_done": true
  },
  "conversion_digest": "sha256:7369142daed52e2643b12905874b635bdf8333be70b6144687d2c3ca484e0889"
}
```

## Appendix A · Glossary

> This appendix has three parts: **A.0 core glossary in plain language** for first-time readers; **A.1 numbers and thresholds explained**, covering every figure in the document; the table below is the **complete term index**. Every entry states its source type — "original to this specification" means the term or definition is first proposed here; "adopted" means an established industry concept is used with an ANE-specific role.

### A.0 Core glossary in plain language

| Term | One sentence, plainly | Source type | Authoritative definition / first appearance | English |
|---|---|---|---|---|
| ANE | AI-native engineering: software that evolves while it runs | Original (acronym) | Executive summary · 0.2 | AI Native Engineering |
| Living system | Software that senses, decides, remembers, self-repairs, and remains under human control | Original (paradigm definition) | Preface · 0.4 | Living Software System |
| Skeleton | The part of the system that must not be changed: foundations and hard rules | Original (engineering role) | 2.2 · Axiom 1 | Skeleton |
| Cerebellum | Local fast reflex: consult a rule, decide immediately, never call the LLM | Original (role, biological metaphor) | 4.1 · 4.4 · Axiom 3 | Cerebellum |
| Main Brain | A reasoning engine awakened only for unseen problems; proposes but never executes | Original (role, biological metaphor) | 5.1 · 5.3 · Axiom 3 | Main Brain |
| Hippocampus | The memory store: successes and failures are recorded so they are not repeated | Original (role, biological metaphor) | 6.1 · 6.2 | Hippocampus |
| Immune System | Gates and verification: unproven generation is not admitted | Original (role, biological metaphor) | 7.1 · Axiom 6 | Immune System |
| Self-Repair | Detect a problem at runtime and repair in place, leaving a rollback record | Original (engineering role) | 8.1 · 8.3 | Self-Repair |
| Human Sovereignty | Humans decide: authorize, veto, and stop everything at any time | Original (engineering role) | 9.1 · Axiom 5 | Human Sovereignty |
| Unified Semantic Layer | The deterministic middle layer connecting high-level design and low-level execution; also the repair point | Original (generalized term) | 2.3 · 8.2 | Unified Semantic Layer |
| D0–D3 | Four risk tiers from "never touch" to "may generate" | Original (tier definition) | Chapter 3 · A.1 | Determinism Tiers |
| NTP | Structured distress/proposal packets between Cerebellum and Main Brain — not chat | Original (protocol name) | 5.2 · 5.4 | Neurotransmitter Protocol |
| Interaction primitive | The smallest action of human–AI interaction: observe, classify, invoke, verify, etc. | Original (primitive set) | 14.2 | Interaction Primitive |
| Experience promotion | Turning a successful experience into a local rule so the LLM need not be asked again | Original (mechanism) | 6.3 · 24.3 | Experience Promotion |
| Dual-Fold Collaboration | Fold 1 shows evidence; Fold 2 records human authorization; they cannot be merged | Original (interaction pattern) | 13.4 | Dual-Fold Collaboration |
| Flywheel | The sense → decide → collaborate → verify → consolidate → repair loop | Original (mechanism) | 10.1 | Flywheel |
| Audit ledger | A structured chain of who, when, on what grounds, and what happened | Adopted (audit-log idea) + specified here | 13.5 · 28.1 · Axiom 6 | Audit Ledger |
| trace-id | A globally unique identifier for one interaction, linking all its records | Adopted (distributed tracing) + named here | 22.1 · 13.5 | Trace Identifier |
| RAG | Retrieve past experience on demand rather than stuffing all material into the prompt | Adopted | 0.3 · 6.1 | Retrieval-Augmented Generation |
| MCP / A2A | Standard protocols for tool and agent integration | Adopted (industry protocols) | 15.1 · 16.1 | Model Context Protocol / Agent-to-Agent |
| NIST RMF / EU AI Act / ISO 42001 | External governance and compliance frameworks internalized as engineering mechanisms | Adopted (standards and law) | 20.1 · 20.2 | NIST AI RMF / EU AI Act / ISO/IEC 42001 |
| FMEA / RACI | Failure-mode analysis and responsibility matrices, used directly | Adopted (engineering methods) | 21.2 · 20.3 | FMEA / RACI |
| Conversion ledger | Machine-readable contract recording fitness tier, stage exit verification, grey-release decisions and completion criteria | Original (contract definition) | Ch.43 §43.9 · `schemas/conversion-1.0.schema.json` | Conversion Ledger |
| Term whitelist | List of technical identifiers permitted in normative clauses, preventing undefined new jargon | Original (gate mechanism) | `schemas/term-whitelist.json` | Term Whitelist |
| Unified gate entry | Payload, wording, dual-format and term-whitelist checks collapsed into one command and one exit code | Original (engineering practice) | `tools/check_all.py` | Unified Gate Entry |
| Evidence loop | A new term may enter the whitelist only with a source annotation and a located evidence reference | Original (gate mechanism) | `tools/check_term_whitelist.py --sync-from-evidence` | Evidence Loop |
| Branch protection | Making CI checks a precondition of merging, set with an administrator token | Adopted (GitHub branch protection) + adapted here | `tools/setup_branch_protection.py` | Branch Protection |
| CI evidence receipt | A real API-queried workflow run record and conclusion, not a local simulation | Original (engineering practice) | README · `tools/setup_branch_protection.py --check` | CI Evidence Receipt |
| Cerebellar admissibility | Five gates an experience must pass at once to enter the Cerebellum: decidable, stable, sharp boundary, observable staleness, positive net benefit | Original (criteria) | 4.5 | Cerebellar Admissibility |
| Distillation ladder | The six-level path compressing experience from free trace to compiled baseline; level skipping is forbidden | Original (process model) | 4.6 | Distillation Ladder |
| Weighted Cerebellum | Rules trained offline into micro neural weights and inferred locally; in this specification it may rank only, never decide | Adopted (Program-as-Weights idea) + narrowed here | 4.7 · `schemas/paw-1.0.schema.json` | Weighted Cerebellum |
| Ranking layer | A component that emits candidates and their order but never a verdict; its correctness is measured by whether it drops the right rule | Original (role split) | 4.7 | Ranking Layer |
| Exhaustive fallback | Reverting to a full rule-base scan when every candidate fails, so that "a ranking miss" and "genuinely no rule" can be told apart | Original (engineering constraint) | 4.7 | Exhaustive Fallback |
| Semantic extreme tag | A fingerprint built for equivalence rather than tamper detection: synonymous inputs share it, irrelevant differences do not move it | Original (conceptual distinction) | 4.8 | Semantic Extreme Tag |
| Two-stage cache | A probabilistic pre-filter followed by an exact comparison | Adopted (Bloom filter idea) + adapted here | 4.8 | Two-Stage Cache |
| Quenching | Hardening an experience into a rule after N independent reproductions, regression, and a canary window | Adopted (heat-treatment metaphor) + defined here | 4.9 · `schemas/promotion-1.0.schema.json` | Quenching |
| Token-per-decision ratio | average tokens consumed per decision, denominator = all landed decisions (including locally decided and cache-hit reuse); see 12.1, must not be narrowed to Main-Brain calls or cache misses only | Original (metric contract) | Chapter 12.1 - `schemas/concept-consistency.json` | Token-per-decision ratio |
| Cerebellum interception rate | locally decided / all decisions, all decisions include cache-hit reuse; symmetric with the token-per-decision ratio | Original (metric contract) | Chapter 12.1 - `schemas/concept-consistency.json` | Cerebellum interception rate |
| Verdict drift | The same input yielding different verdicts under different load or at different times; a red line here | Original (failure mode) | 4.9 · 12.1 | Verdict Drift |
| Process memory | Decomposition skeletons, retrieval paths and negative knowledge distilled from Main Brain assistance, recorded in six kinds | Original (memory classification) | 6.5 | Process Memory |
| Zombie instinct | A rule still executing after its review horizon or after failing, with silent and unnoticed errors | Original (failure mode) | 6.6 · 12.2 | Zombie Instinct |

> **Source discipline**: terms marked "original" are defined authoritatively by this specification — cite ANE when reusing them. "Adopted" terms retain their industry meaning; this specification only assigns them a role inside the living system.

### A.1 Numbers and thresholds explained (every figure has provenance and rationale)

| Value | Detailed meaning | Why this value | Source type | Provenance | How to adjust |
|---|---|---|---|---|---|
| **7 axioms / 7 organs** | Seven supreme laws; seven engineering roles (Skeleton, Cerebellum, Main Brain, Hippocampus, Immune, Self-Repair, Sovereignty) | Covers structure, decision, memory, sovereignty, auditability, safety, plus one law constraining mutation; roles map one-to-one to axioms | Original | Ch. 1 · 2.2 · 25.5 | Meta-specification revision only; no merging |
| **D0–D3 (4 tiers)** | Immutable / provably mutable / auditable mutable / generatable | Further subdivision costs more authorization effort than it saves | Original | Chapter 3 | Subdivide within tiers; never reduce the count |
| **L0–L5 (6 levels)** | Uncontrolled / visible / Cerebellum / memory / self-repair / living system | Each level adds exactly one verifiable capability and evidence gate, supporting gradual adoption | Original | Chapter 11 | Assessment in 26.2; no level skipping |
| **G1–G7 (7 gates)** | First five protect release purity; G6 protects structure; G7 protects translations | Three distinct objects of inspection cannot substitute for one another | Original (gate idea adopted) | 33.3 · 37.2 · 35.5 | Add sub-items; never break numbering |
| **≥80% interception / offline availability** | Eight in ten routine decisions are local; eight in ten transactions survive without the Main Brain | The intersection of token saving, low latency, and offline capability; below it, grow rules rather than raise budget | Original (threshold) | 4.4 · 12.1 · 21.3b | Adjust per SLO with recorded rationale |
| **N ≥ 3 reproductions** | At least three independent reproductions before promotion | Once may be chance, twice may be same-source coincidence, three begins to exclude inbreeding | Original (threshold) | 24.3 · 13.6 ⑧ | Raise by risk; never lower to 1 |
| **99% grey release** | Release at 99% certainty rather than waiting for 100% | 100% means the feedback loop has stopped; grey release buys real feedback | Original (threshold) | 10.5 · 27.4 | Tighten by D-tier; D0 never grey |
| **1–3 uplinks** | Maximum Main Brain escalations per task in Exploit mode | Tolerates one retry but cannot mask missing rules | Original (threshold) | 5.5 parameter table | D1 config; gate required to change |
| **D0 seconds / D1 tens of seconds / D2 minutes** | Maximum wait for the Main Brain by risk tier | Higher risk cannot wait; documentation may wait minutes | Original (default range) | 5.5 parameter table | Register within range; absent config uses conservative end |
| **2 min/round · 60 min cycle** | One topic per round; one cycle forms an auditable evolution unit | Two minutes forces focus; thirty rounds yield a reviewable unit | Original (cadence) | Appendices C–H | Cadence may change; the modify→verify→record loop may not |
| **Minor version every 10 rounds** | Minor version every ten rounds; formal release at cycle end | Ten rounds make an acceptable stage without version fragmentation | Original (semver discipline adopted) | Appendices C–H · 22.2 | Follow semantic versioning |
| **Five steps / six stages / four iron laws** | Delete→Simplify→Optimize→Accelerate→Automate; flywheel stages; NTP iron laws | Cover the full de-bloating chain, the evolution loop, and four common two-brain failures | Original | 10.4 · 10.1 · 5.4 | Order and count are invariant |
| **Two folds / three log tiers / eight visualization stages / seven friendliness criteria** | Judgment vs authorization; L1/L2/L3; eight must-see stages; seven usability criteria | Correspond respectively to understanding vs approval, three audiences, all nodes affecting approval or later questioning, and seven dimensions of cognition/trust/safety/feedback/load/inclusion/accountability | Original | 13.4 · 13.5 · 13.6 · 13.7 | May add; may not delete |
| **3–5 items at a time** | Upper bound on items shown at once in an interface | Beyond working-memory capacity, readers miss items; details move to drill-down | Adopted (cognitive load theory) + chosen here | 13.7 · 23.2 | Adjust per user research |

> **Numerical discipline**: thresholds are defaults plus auditable adjustments, not physical constants. Every adjustment records the new value, rationale, approver, review date, and D-tier configuration (22.4). **A number without provenance may not enter a normative clause.**

### Term definitions (complete index)

| Term | Definition |
|---|---|
| ANE | AI Native Engineering — AI-native software engineering |
| semantic layer | deterministic foundation connecting high-level semantics and low-level operations, serving as both semantic transformation hub and self-repair carrier |
| Cerebellum | local deterministic high-frequency adjudication layer: rule base + state machine + deterministic cost model |
| Main Brain | on-demand LLM agent handling unknown, complex problems |
| NTP | Neural Transmitter Protocol, the structured compressed-context format from Cerebellum to Main Brain |
| Hippocampus | experience vector store + retrieval augmentation mechanism |
| Immune System | multi-layer quality gates + dual-track verification + anti-self-deception |
| Dual-track verification | symbolic track (semantic equivalence) + statistical track (behavioral regression) passing simultaneously |
| Tiered confirmation | dual confirmation interaction: judgment layer display + authorization layer approval |
| Experience promotion | high-frequency experience consolidated into Cerebellum local rules |
| Flywheel | closed loop of sense–deliberate–collaborate–verify–consolidate–repair |
| Steady state | stable version after immune filtering of mutation |
| Interaction pattern | chain / routing / parallel / planning / reflection / tool / RAG / multi-agent / HITL / event-driven |
| Interaction primitive | observe·retrieve·digest / classify·decide·plan / invoke·generate·patch / prove·regress·attest / write·promote·decay |
| Tool-context protocol | contractual integration protocol between agents and tools (Host/Client/Server + capability negotiation) |
| Agent-to-agent protocol | protocol for capability advertising and task delegation between agents |
| Least agency | grant only time-limited autonomy and tool permissions required by the task |
| Sublation | inherit the deterministic hard core, replace the rigid shell |
| Four governance functions | NIST AI RMF GOVERN/MAP/MEASURE/MANAGE, based on which this specification maps organs |
| RACI | responsibility matrix: Responsible R / Accountable A / Consulted C / Informed I; the Main Brain never holds A |
| Fail-safe state | predefined safe state the system retreats to when an organ fails |
| Global circuit breaker | stop switch that lets humans freeze all automation and lock the verified steady state at any time |
| FMEA | Failure Mode and Effects Analysis, enumerating failure modes/effects/signals/degradation actions organ by organ |
| Stable identifier | URN-style globally unique ID; rules/experience/primitives/gates/agents/snapshots all have versioned identities |
| AI-BOM | AI bill of materials, registering the composition and versions of models/data/tools/rules/prompts |
| Automation bias | the cognitive tendency of humans to over-trust automated conclusions, which must be actively guarded against |
| Memory partition | four-level experience isolation: global/tenant/project/sandbox, prohibiting unauthorized cross-zone flow |
| Meta-specification | governance rules of the specification itself; three-layer structure (axioms immutable / clauses evolvable / guides replaceable) |
| Constitutional red lines | three bottom lines never to be deleted or altered: human sovereignty, anti-self-deception, global circuit breaker |
| ANE-CONF | ANE conformance framework; three certification levels: C1 principle / C2 mechanism / C3 system |
| Conformance assessment | four evidence types — document / configuration / behavioral / operational review — determining whether a system truly conforms to ANE |
| Six migration steps | map → solidify foundation → build Cerebellum → memory loop → immune and circuit breaker → self-repair flywheel |
| Three pillars | observability logs / metrics / traces, requiring shared-context correlation |
| Event sourcing | full immutable stream of state-change events, supporting replay to the steady state at any moment |
| Metamorphic testing | asserts input–output relations rather than exact values, suited to nondeterministic systems |
| Shadow mode | new version handles real traffic but suppresses all side effects, recording without taking effect |
| Canary | gradual rollout 1%→5%→25%→100%, automatic rollback on breach |
| SLO / error budget | service-level objective and tolerable unreliability allowance, datafying the stability–evolution trade-off |
| Misreading clarification | the "what ANE is not" list, guarding paradigm semantics against dilution and misuse |
| ROI model | economic calculation of five benefit types (efficiency/cost/quality/risk/moat) minus total investment |
| Release form | ways the same specification is presented to different audiences; three views: V1 decision summary / V2 normative text / V3 development process |
| Information grading | three tiers: N normative / E evidentiary / P process; determines whether content may enter the formal release |
| Release gate | five pre-release checks: G1 purity / G2 completeness / G3 consistency / G4 renderability / G5 attribution |
| Single Source of Truth (SSOT) | development view is the sole editing source; release views are generated by projection, with no dual writing |
| Deterministic Projection | `Release = Project(Debug, Rules)`, pure-function release yielding word-for-word identical output from identical input |
| Source / authoritative translation | the sole source-of-truth language for clauses / a translation strictly derived from the source and verified by G7 |
| Frozen glossary | cross-language locked mappings of key terms, approved by the governance committee and not allowed to drift with versions |
| G6 structural integrity | gate verifying appendix continuity / chapter continuity / clause uniqueness / valid anchors / diagram pairing / name–reality consistency |
| G7 localization fidelity | gate verifying terminology consistency / structural alignment / semantic spot check / purity inheritance / version lockstep |
| Seed Rules | initial golden rule set injected by human experts during cold start, immune-verified |
| Explore / Exploit modes | two memory-usage modes: Explore (high-frequency Main Brain sampling) / Exploit (local-priority token saving), switched by coverage threshold |
| Knowledge quenching | process by which seed rules and Explore-phase samples are quenched into stable rules after immune verification |
| Hardware-topology awareness | semantic layer adaptively optimizing execution strategies by runtime physical characteristics (processor capabilities / accelerator units / memory and storage characteristics / interconnect affinity) |
| Dual-Fold Collaboration | mandatory human-machine pattern: Fold 1 judgment layer (Cognitive Summary) + Fold 2 authorization layer (Intent Binding) |
| Cognitive Summary | Fold 1 output: AI intent, candidates, evidence, verification conclusions, and risk warnings, not directly executable |
| Intent Binding | Fold 2 output: a deterministic credential binding human approval to a specific candidate action |
| Promotion Audit | N independent reproductions + human signature endorsement + anti-inbreeding check before experience is promoted to a global rule |
| Inbreeding | rule corruption caused by promotion evidence depending heavily on homologous / self-referential samples; must be checked and rejected |
| Appendix renumbering R5 | after projection deletes P-layer appendices, retained N-layer appendices are renumbered continuously with anchors synchronized |
| Form-suffix contract | naming rule: formal release has no suffix, development view carries the `<development form identifier>` suffix |
| Five-Step Algorithm | mandatory evolution order — delete → simplify → optimize → accelerate → automate; inverting it is forbidden |
| Feedback-loop duration | time from signal generation to completed consolidation; the core metric of the speed law |
| Integrated high-cohesion fusion | fusing a long call chain into a high-cohesion module at the base layer to cut cross-boundary communication loss |
| No Speculation | the Cerebellum must throw `UnknownSignal` when no rule matches; guessing or approximate substitution is forbidden |
| Offline capability | requirement that the Cerebellum sustain ≥80% of routine transactions while the Main Brain is unreachable |
| Uplink | Cerebellum → Main Brain distress payload: feature vector, error code, tried rules, environment profile, budget |
| Downlink | Main Brain → Cerebellum proposal payload: candidate patch, confidence, reasoning summary; status always pending verification |
| Communication state machine | the two-brain link sequence Pending → Proposal → Verifying → Applied/Rollback → Ledger |
| Channel arbitration | unified queuing of competing requests for Main Brain quota by urgency and budget |
| Model carrier | the physical implementation of the Main Brain, replaceable through a uniform capability interface and never an architectural dependency |
| Model card | mandatory carrier record of version, boundaries, biases, evaluation, and accountable owner, entered into the AI-BOM |
| Prompt asset | an artefact under version control with a stable ID, owner, evaluation, and rollback path |
| Injection guard | mandatory boundary under which external content is data only and may never be elevated to instructions |
| Blameless postmortem | mechanism-focused incident review; concealment and ledger tampering are the real red lines |
| Arbitration observability | three metrics — quota exhaustion rate / rejection rate / D0-D1 preemption rate — for auditing arbitration fairness |
| Timeout disposition | an uplink timeout always routes to DEGRADED, never to "Main Brain refused" or a silent retry |

---

---

> **Conclusion**: While an organization is still doing "addition" — piling up compute, models, and tokens — ANE is doing "subtraction and multiplication": setting rules for the Cerebellum, drawing boundaries for the Main Brain, building a moat for memory, and installing an immune system for evolution.
>
> Even this specification obeys the rules it defines — projecting a clean formal release from a single source of truth and proving its own purity with gates. **Only a specification that can govern itself is qualified to govern living systems.**

*Created by Feng Lei (冯磊), continuously evolving, planned to v1.0.0. New experience records are welcome via issue / PR.*
