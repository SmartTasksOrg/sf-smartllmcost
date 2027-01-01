# sf-smartllmcost — per-call LLM cost attribution — stop the surprise bill

**Price every model call in tokens-to-dollars, compare endpoints, and see where the spend goes.**

```
pip install sf-smartllmcost        # one command · imports out of the box
```

Keywords: LLM cost tracking · token cost calculator · AI spend attribution · model cost comparison · FinOps for AI · inference cost · per-call pricing · self-hosted vs API cost.

🏛 **Maps to:** NIST AI RMF MEASURE · FinOps · ISO 42001 — supporting technical controls + audit evidence, **not** a compliance product (see COMPLIANCE-CROSSWALK.md; not legal advice).

---

<!-- smarttasks-stackmap -->
## ðŸ§± Where this fits in the stack

Position of **sf-smartllmcost** in the SmartTasks / IAIso dependency graph, derived from the repos' own manifests. Full map: [dependency & link matrix](https://github.com/SmartTasksOrg/IAISO/blob/main/IAIso/DEPENDENCY_MATRIX.md).

**Supporting repos it depends on (upstream):** none declared â€” this repo stands alone at the base of its chain.

**Dependent repos that build on it (downstream):** none declared yet.

```mermaid
flowchart TD
  sf_smartllmcost([sf-smartllmcost]):::self
  fam([SmartTasks / IAIso family]) -.composes with.- sf_smartllmcost
  classDef self fill:#0b6,stroke:#073,color:#fff;
```
<!-- /smarttasks-stackmap -->

## 🔎 Symptoms you may be seeing

- You got a **surprise LLM bill** and can't attribute it to calls, agents or endpoints.
- You can't **compare the cost** of one model/endpoint vs another on the same work.
- Spend is **invisible until the invoice** arrives.
- You can't tell when **self-hosting** would beat per-token API pricing.

## 👥 Who this is for

FinOps, platform owners, and anyone accountable for AI spend across models and endpoints.

## ⚠️  The problem

Token counts don't feel like money until the invoice. Pricing each call — and comparing a hosted API against self-hosting on the same load — turns spend from a surprise into a decision.

## 🔥  The risk

| if this happens … | area | unchecked |
|---|---|:--:|
| unattributed spend | FinOps | ✕ surprise bill |
| no endpoint comparison | cost control | ✕ guesswork |
| self-host vs API unclear | architecture | ✕ unmodeled |

## ✅  The solution

```python
from sf_smartllmcost.pricing import token_cost, load_pricing
snap = load_pricing()
token_cost("openai:gpt-4o", 100_000, 20_000, snapshot=snap)   # -> 0.45  (hosted API)
token_cost("self-hosted",   100_000, 20_000, snapshot=snap)   # -> 0.00  (your own GPUs)
```

## 🔌  Snaps into your stack

| you have | the one line |
|---|---|
| a model + token counts | `token_cost(model_id, in, out, snapshot=…)` |
| a price snapshot | `load_pricing()` |
| self-host economics | `self_hosted_cost(...)` / `amortized_gpu_hour(...)` |
| provenance of a price | `pricing_provenance(...)` |

## ▶  Reproduce *your* symptom in 60 seconds

```
python -m pytest tests/test_symptoms.py -q
python tests/test_symptoms.py
```

## 🔬  Proof

```
 ✓ imports out of the box
 ✓ prices real token counts to dollars from a dated snapshot
 ✓ symptom tests pass — same load priced across three endpoints
```

## 🧩 The rest of the stack — this is one control; the family is the moat

| the gap this package doesn't close alone | the sibling that does |
|---|---|
| route to the cheapest trusted model | **sf-smartroute** |
| gate expensive runs | **sf-process-governor** |
| roll up across the fleet | **sf-smartfabric** |

Closure is a property of the **stack** (24 installable packages + `iaiso-layer0-governor`, the out-of-process Layer-0 enforcer) plus the infra you run (egress proxy, the hypervisor/KVM host) — not of any single package.

Part of the IAIso / Smart family. Apache-2.0.

<!-- smarttasks-funding -->
## Supporting this work

Open-source work from **[SmartTasks.Cloud](https://smarttasks.cloud)**. We give back about 80% of
what we learn building SmartTasks - the vetted registry, [IAIso](https://github.com/SmartTasksOrg/IAISO)
and SmartFabric - as free, open tools, and we're for keeping a **human in the loop (HITL)**. Two ways
to keep it going:

- **[Fund the work](https://smarttasks.cloud/open-source)** - one-time or monthly, any amount helps
  keep these tools free. Already a monthly supporter? [Manage it here](https://smarttasks.cloud/open-source/manage).
- **[Rep the crew that keeps a human in the loop](https://smarttasks.cloud/shop)** - HITL merch
  (print-on-demand, U.S. shipping). The badge; the mission is the point.

Prefer not to spend anything? Sign up for updates on the same page - and share the work.
