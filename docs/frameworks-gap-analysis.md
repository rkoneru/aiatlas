# My frameworks: summary and gap analysis for a production AI platform (4 Dec 2026)

**Scope.** This reviews the seven frameworks on the *My frameworks* page (`/frameworks/`, data in `source/atlas.html`, `const FW`). It asks: if they were assembled into one production AI platform, what is covered, what is partial, and what is missing?

**Benchmark.** The Atlas's own production checklists:
- the six layers of AI system design (`/ai-system-design/`);
- the enterprise AI tech stack (`/ai-tech-stack/`);
- AgentOps (`/agent-runtime/`);
- human-in-the-loop controls (`/hitl-controls/`);
- AI security (`/ai-security/`);
- agent evaluation (`/agent-evals/`).

**Evidence used.** Only what the page states. Six of the seven frameworks have no status label. The one that has one, AXIS, says "Concept + Prototype". So maturity below is read from the stated facts, not assumed.

## 1. Summary

The portfolio is a **governed, cost-efficient agent runtime**. It covers the agent's *control plane* well:
- how an agent is declared;
- how it runs and is orchestrated;
- how each request is routed to the cheapest capable layer;
- how actions are gated;
- how outcomes are explained to people.

| Framework | Role | What it does | Stated evidence | Maturity (from the page) |
|---|---|---|---|---|
| **ABL** | Declare | Declarative YAML agent blueprints: role, tools, policies, behaviour as a reviewable spec | AXIS includes an ABL-to-runtime kernel | Spec exists; loaded by the AXIS prototype |
| **AXIS** | Run | Agentic OS: agents as OS-style processes behind a fail-closed policy gate | Five-file Python reference kernel; cold-start docs (CLAUDE.md, ARCHITECTURE.md, DESIGN-DECISIONS.md, ABL-SPEC.md, ROADMAP.md) | **Concept + Prototype** (only explicit label) |
| **TKI** | Orchestrate | Multi-agent orchestration kernel with per-agent token budgets | 900-line TypeScript orchestrator with an agent SDK; claims-processing example; platform blueprint | Prototype-level code (unlabelled) |
| **NEXUS Brain v2** | Route | Cheapest-capable-layer routing: cache → rules → MPM → RAG → selective LLM | "About 94% token reduction" | Design with a headline claim; no published method |
| **MPM** | Specialize | 100M–500M-parameter specialist models invoked before large LLMs | 16-week build timeline and financial model | Plan (not yet built) |
| **Risk Kernel** | Gate | Fail-closed six-gate pre-action check upstream of all execution, MCP calls included | YAML plus a TypeScript stub; whitepaper targeted for W10 of Q3 2026 | Designed, stub code |
| **AGIL** | Explain | Human-facing explanation layer, never on the decision path | Independent work | Concept (unlabelled) |

**Strengths worth keeping:**
- **Governance is designed in, not bolted on.** The Risk Kernel's gate is fail-closed, sits upstream of every action, MCP included, and blocks when a gate can't be evaluated.
- **Cost is an architectural concern.** NEXUS and MPM tackle the biggest running cost (LLM tokens) at the routing layer, and TKI enforces token budgets per agent.
- **Agents are declared, not hidden in code.** ABL makes agent behaviour reviewable and versionable, the basis for change control.
- **Explaining is kept separate from deciding.** AGIL never governs, which avoids a common failure: an LLM "explanation" quietly influencing the action.
- **Built for AI-assisted development.** The AXIS cold-start docs (CLAUDE.md, ARCHITECTURE.md and others) make the system easy for coding agents to pick up.

## 2. Coverage against a production platform

Legend: **●** covered by design · **◐** partial · **○** gap (nothing in the portfolio).

| Platform capability | Coverage | By | Note |
|---|---|---|---|
| Agent definition, versioning, change control | ◐ | ABL | Spec format exists. No schema validation, versioning, promotion (dev → test → prod) or diff review described |
| Runtime, process model, scheduling | ◐ | AXIS | Process model and policy gate in a prototype. No durability, concurrency, isolation or scaling story |
| Multi-agent orchestration | ◐ | TKI | Orchestrator and budgets exist. No stopping rules beyond tokens (rounds, time, cost), and no hand-off contracts |
| Model routing and cost control | ◐ | NEXUS, MPM | Strong design. Claim unverified; no router-quality evals or fallback; MPM not built |
| Pre-action governance (policy gate) | ◐ | Risk Kernel, AXIS | Fail-closed design. Gates are **trading-specific** (position size, venue cap, drawdown); stub status |
| Human-in-the-loop (approval, escalation, sampling) | ◐ | Risk Kernel (kill switch) | Gate is allow or block only. No approval queue, escalation path or sampled review |
| Explanation to people | ◐ | AGIL | Depends on a trace schema that isn't defined; no faithfulness check |
| **Identity, access and secrets** | ○ | none | No agent identity, user delegation (on-behalf-of tokens), tool credentials or secrets handling |
| **Observability and tracing** | ○ | none (AGIL consumes it) | No trace schema, OpenTelemetry mapping, dashboards or alerting; AgentOps' first pillar is missing |
| **Evaluation and release gates** | ○ | none | No golden sets, trajectory evals, regression gates, online quality monitoring, or evidence for the routing claims |
| **Data, retrieval and memory** | ○ | none (NEXUS calls RAG) | No ingestion, permission-aware retrieval, vector store, durable memory or data governance |
| **Security** | ○ | partly via Risk Kernel | No prompt-injection defence, tool/MCP supply-chain controls, sandboxing, exfiltration controls or red-teaming |
| **Reliability** | ○ | none | No retries with idempotency, timeouts, checkpoint/resume, fallback model or region, rate limits, rollback |
| **Gateway, quotas and FinOps** | ◐ | TKI budgets, NEXUS | Per-agent token budgets only. No tenant or team quotas, spend caps, chargeback or anomaly alerts |
| **Deployment and infrastructure** | ○ | none | No hosting model, CI/CD, environment promotion, multi-region or capacity plan |
| **Compliance and audit** | ◐ | Risk Kernel, AGIL | Gate decisions are loggable. No retention policy, audit replay, data residency or EU AI Act oversight mapping |
| **Interoperability** | ◐ | Risk Kernel covers MCP calls | MCP execution is gated, but there's no MCP server registry or allowlist; A2A not addressed |
| **Developer experience** | ◐ | AXIS docs, TKI SDK | Good cold-start docs. No templates, local test harness or blueprint linting |

**Result:** 0 of 18 capabilities are fully covered; 11 are partial and 7 are gaps. That's expected for a portfolio at concept-to-prototype stage. The gaps sit almost entirely in the **data plane and operations**: identity, data, evaluation, observability, reliability, security, deployment. The **control plane** (declare, run, route, gate, explain) is where the portfolio is strong.

## 3. Gaps that matter most

### Integration gaps (between the frameworks)
1. **No shared contracts.** Nothing defines how an ABL blueprint references a TKI budget, a NEXUS routing policy or a Risk Kernel policy, or what trace AGIL reads. These need one blueprint schema, one policy schema and one **trace schema**.
2. **Two runtimes, two languages.** AXIS is a Python kernel and TKI a TypeScript orchestrator. Decide which owns the process lifecycle, and define the boundary (an API or a protocol) between them.
3. **The Risk Kernel is domain-specific.** Its six gates are trading gates. A platform needs a **general policy model**:
   - per-tool scopes;
   - amount and rate limits;
   - data sensitivity;
   - tenant policy;
   - approvals.

   The trading gates then become one policy pack among several.

### Platform gaps
4. **Observability first.** Without traces you can't run AgentOps, prove NEXUS's savings, debug TKI, or feed AGIL. Adopt OpenTelemetry GenAI conventions with run, step, tool, tokens, cost and outcome.
5. **Evaluation and evidence.** The 94% token-reduction claim needs a published method: the workload, quality held constant, and the baseline. Add golden sets and trajectory evals per agent, and make evals a release gate for ABL changes.
6. **Identity and secrets.**
   - Each agent gets its own identity.
   - Agents act for users through delegated, scoped tokens.
   - Tool credentials stay in a vault, out of blueprints and prompts.
7. **Human-in-the-loop beyond allow or block.** Add an approval queue, an escalation ladder, dual control for the top risk tier, and sampled review. The Risk Kernel can return *needs approval* as well as allow or block.
8. **Reliability and durability.**
   - Checkpoint and resume long agent runs.
   - Idempotency keys on write tools.
   - Timeouts and retries with backoff.
   - A tested fallback model and region.
   - Rollback for agent-made changes.
9. **Security.** Defences for the "lethal trifecta" (untrusted input + private data + outbound tools):
   - injection screening;
   - MCP server allowlisting and pinning;
   - sandboxed execution;
   - egress controls;
   - periodic red-teaming.
10. **Data and memory.** Permission-aware retrieval (access lists carried on every chunk), durable cross-session memory with retention rules, and data lineage. NEXUS's RAG layer depends on this.

## 4. Suggested roadmap

| Priority | Work | Builds on | Done when |
|---|---|---|---|
| **P0: before any production pilot** | Trace schema + OpenTelemetry export; cost and latency dashboards | AXIS, TKI, AGIL | Every run is traceable end to end, with cost per agent |
| P0 | General policy model in the Risk Kernel (scopes, limits, approvals, tenant policy); trading gates become one pack | Risk Kernel, AXIS gate | A non-trading agent runs behind the gate with a *needs approval* path |
| P0 | Agent identity, delegated user tokens, secrets vault | AXIS | No credential in any blueprint, prompt or log |
| P0 | Eval harness: golden sets, trajectory evals, release gate on ABL changes | ABL, TKI | A blueprint change can't ship if evals regress |
| **P1: hardening** | Durable execution (checkpoint and resume), idempotent tools, retries, fallback model | AXIS, TKI | A killed run resumes; a retried write doesn't duplicate |
| P1 | NEXUS benchmark: method, workload and quality parity behind the 94% claim | NEXUS | Published, repeatable result |
| P1 | Security pack: injection screening, MCP allowlist, sandbox, egress rules | Risk Kernel | Red-team scenarios blocked |
| P1 | Tenant quotas, spend caps, anomaly alerts, chargeback | TKI, NEXUS | Spend per team visible and capped |
| P1 | Unify the runtime boundary (AXIS Python ↔ TKI TypeScript) | AXIS, TKI | One documented process and orchestration API |
| **P2: scale and completeness** | Build MPM per its 16-week plan, with evals per specialist | MPM, NEXUS | Specialists beat the LLM layer on their tasks at lower cost |
| P2 | Permission-aware retrieval and durable memory | NEXUS (RAG) | Retrieval honours source permissions |
| P2 | Compliance pack: audit replay, retention, residency, EU AI Act oversight mapping | Risk Kernel, AGIL | Any decision can be replayed and explained |
| P2 | A2A support, blueprint linting, templates, local test harness | ABL, TKI | A new agent goes from template to tested in a day |

## 5. Housekeeping on the frameworks page

- **Add status labels.** Six of seven frameworks have an empty status. The page's own convention (Concept · Designed · Prototype · Built · Deployed) should be applied to each, for example:
  - TKI and the Risk Kernel: Prototype;
  - MPM: Designed;
  - NEXUS and AGIL: Concept.
- **Qualify the numbers.** "About 94% token reduction" should say what it was measured on, or be labelled a target.
- **Link the gaps.** Each card could link to the Atlas page that covers its missing pieces, for example Risk Kernel → Human-in-the-loop controls; NEXUS → Agent evaluation.
