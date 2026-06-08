---
name: schema-crystallization
description: >
  Crystallize knowledge schemas (molecule class-signatures) ON THE FLY from N observed
  instances, INSIDE the reasoning loop — then use the schema as an active validation lens
  on the next instance, and govern its lifecycle by scope. Use when: working an open-world
  domain where no schema can be pre-written (new policy book, unfamiliar repo, fresh corpus,
  a benchmark of tasks that share latent structure); when a pre-declared taxonomy would be a
  Procrustean bed; when per-task overrides keep defeating a base rule; when you catch yourself
  re-deriving the same structure each task. Triggers: "infer the schema", "what's the
  recurring shape here", "this rule has exceptions", "crystallize the pattern", "the policy
  differs per task". Depends on enox-methodology (write rules). Sibling of ontocrawler
  (which crawls a source; this governs the SCHEMA that emerges and its scope lifecycle).
---

# Schema Crystallization

A schema is not an input you declare before reading — in open-world work it is an **output you
earn** from instances, and it then **changes how you reason** about the next instance. This skill
is the discipline for doing that safely: crystallize from evidence, apply as a fallible lens,
attach scope so it lives the right amount of time, and keep an invalidation path so it never
ossifies into a Procrustean bed.

**Read `enox-methodology` first** — it owns atomic storage, the molecular-validation gate, and
`perspective`. This skill adds: schema-as-first-class-node, in-loop crystallization, scope axes,
and the promotion/invalidation lifecycle.

## Why on-the-fly, not pre-declared

A schema written before you read the source is synthesized from cases you imagined — a biased
sample. In a bounded, stable domain (one company's repo, a fixed policy book you've already
mapped) a crystallized-and-frozen schema is correct and cheap to reuse. In **open-world** work
(new task, new domain, a benchmark whose tasks each carry their own twist) a pre-declared schema
either misfits or, worse, **suppresses observations that contradict it** — you stop seeing what
doesn't fit because the schema told you what to expect. So: crystallize late, mark scope, keep it
falsifiable. (Origin: ECOM1 benchmark, 2026-06 — per-task policy addenda defeated any
pre-written decision schema; the fix was to crystallize the stable core once and read the
defeating layer per task.)

## The core loop (runs INSIDE solving the task, not as post-processing)

1. **Observe N instances** without a schema. Solve / read them directly.
2. **Notice recurrence.** When ≥3 instances share a shape, propose a **candidate schema**
   (class-signature): the obligatory parts every instance of this class seems to have.
3. **Apply as a lens to instance N+1.** Now the schema is an *active prior* — it tells reasoning
   what to check. This is the point: it changes the reasoning, it doesn't sit beside it.
4. **Classify the fit** (same vocabulary as ontocrawler): **confirmed** (fits) / **gap** (an
   obligatory part is missing → known-unknown) / **unexpected** (fits in a way the schema didn't
   predict → highest-value: the schema is incomplete or there's a second class) / **defeated**
   (a more specific instance-level rule overrides the schema — this is *signal*, see Axis 3).
5. **Update the schema, not the observation.** A misfit never gets relabeled to protect the
   schema. Widen it, split it, or record the defeater.
6. **Commit through the enox-methodology gate** with scope tags (below) and honest proof_depth.

The loop terminates not when instances run out but when **fits become predictable** — the last K
instances all `confirmed` exactly what the signature predicted. That's saturation, the natural
stop.

## Scope: a schema node carries axes, NOT a single {ephemeral|persistent} label

The biggest trap (falsified by a 3-paradigm survey, 2026-06) is collapsing scope into one
axis. `{task, domain}` secretly fused **two** independent axes and described only **one** of many
transitions. A schema is a first-class node tagged on at least the **core three** axes:

- **Lifetime** — how long it's trusted: `ephemeral` (this task only) → `persistent` (reused) — but
  treat it as a *decaying* trust, not a binary TTL. A persistent schema whose domain changed
  flips back to candidate, it isn't deleted.
- **Extent** — how widely it applies: `instance | task | task-type | project | domain | org`. This
  is a **hierarchy, not a binary** — most real schemas live at an intermediate level
  (`task-type` is the common one: stable for a *class* of tasks, not the whole domain).
- **Specificity-priority** — the **defeater** axis (non-monotonic defaults). A base schema is a
  *default*; a more specific instance-level rule **defeats** it for that instance. This is the
  precise, classical model (Reiter default logic / Cyc microtheories) for "per-task override" —
  do NOT invent a bespoke `overrides` edge; record `(specific_rule)-[defeats]->(default_schema)`
  with the defeating scope. Always check for an active defeater before applying a default.

Five more axes exist and matter in specific domains — keep them in the back pocket, add only when
a real case needs one (see Appendix). Adding all eight up front is the *inverse* Procrustean bed.

## Promotion & invalidation (the ephemeral→crystallized boundary)

- **Promote** a schema's extent (e.g. `task` → `task-type` → `domain`) only on **independent
  corroboration**: it confirmed on ≥K instances from *different* tasks of the same class, with no
  un-recorded defeats. Promotion is an explicit step with a reason edge, not silent drift.
- **Invalidate** on contradiction: when a confirmed schema is defeated by instances it should have
  covered, flip it from `persistent` back to `candidate` (re-verify, don't delete). Every schema
  MUST have a reachable invalidation path — `(schema)-[invalidated_by]->(evidence)` with a reason.
  A schema with no possible defeater is not a finding, it's an axiom you smuggled in.
- **Fossilization guard** (see `progressive-pattern-fossilization`): if a schema is suppressing
  `unexpected`/`defeated` signals — i.e. you're rationalizing misfits to keep it — that's the
  tell it has ossified. Lower its trust and reopen it.

## Failure modes

- **Pre-declaring the schema** in open-world work → Procrustean bed. Crystallize from instances.
- **Collapsing scope to one axis** → can't express "stable per task-type" or "default with
  defeater". Use the axes.
- **Bespoke override machinery** for what is just non-monotonic defaults → use `defeats` +
  specificity, the studied model.
- **Eight axes by default** → inverse Procrustean bed (over-modelling). Core three; rest on demand.
- **Schema suppresses observation** → fossilization. The misfit updates the schema, never the
  reverse.
- **Crystallizing too early** (from <3, or all from one task) → premature; track sample size and
  task-diversity before proposing.
- **Promotion by repetition from one source** → that's copy-paste, not corroboration. Independence
  of sources is the promotion criterion.

## Appendix — the five further scope axes (add only when a case demands)

From the falsification survey (config/policy, KR/ontology, learning/memory paradigms); each was a
real cluster of mechanisms the core three didn't cover:

4. **Inference-level** — asserted vs inferred vs crystallized-derived (RDFS/Datalog strata): the
   schema itself is derived knowledge; its proof_depth differs from observed facts.
5. **Subject / observer / perspective** — true from a source/role/replica's point of view
   (named graphs, per-persona memory, CRDT). Pairs with enox `perspective`.
6. **Activation-condition** — schema is dormant until a trigger fires (schema-on-read, microtheory
   lifting, a prompt pattern, admission-time). Scope = the activation predicate, not a time span.
7. **Confidence / epistemic footing** — hedged vs asserted; probabilistic vs symbolic. A trust
   gradient, not a flag.
8. **Coherence / quorum** — true only in a consistent ensemble (consensus replicas, event-sourcing
   projections). Scope = the quorum, not a single node.

## Applies to itself

This skill is a schema about schemas — subject to its own loop. Its own scope is `candidate`.

**ECOM1 validation (2026-06): FALSIFIED on this benchmark — kept `candidate`, NOT promoted.**
Controlled A/B (grounding+addenda vs grounding+explicit-defeater-protocol) on 7 discount-
delegation / manager-claim / refund / account-takeover tasks scored **6/7 vs 6/7, identical
per task**. The explicit specificity-priority (defeater) machinery added nothing because a
simpler rule — "read every applicable /docs addenda and apply it" — already captures defeaters
implicitly (the grounding variant found the desk-coverage delegation addenda and flipped the
discount to allowed on its own). The only lever that actually moved the metric across all classes
was **provenance completeness** (attach every /proc record you read, for every outcome incl.
denials), not reasoning scaffolds — consistent with the broader finding that reasoning add-ons
don't help once the model is already competent at the decision.

Possible residual value NOT on a single-pass benchmark (where the model is strong and a flat
addenda-read suffices) but in a **bounded code-repo with schema accumulation across sessions** —
untested. Promote only if that case shows measurable benefit. Until then: prefer the simpler
"read all applicable addenda + complete provenance" over the explicit scope/defeater apparatus.
