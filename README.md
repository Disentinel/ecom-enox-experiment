# ECOM1 × Enox — a grounding-discipline agent experiment

> Can a knowledge-graph approach (Enox / ontological crawler — graph storage, schema
> distillation, provenance) measurably help an LLM agent on an agentic-commerce benchmark?
> A from-scratch, single-session experiment on **BitGN ECOM1** (DEV). Built and run by a
> human strategist + Claude (Claude Code), backed by Claude via OAuth (no API key).

## Result

**56% (30.2 / 54)** on the ECOM1 DEV benchmark — first and only full run of the final agent
(`grounding + addenda`, Claude sonnet). Context: top PROD ≈ 97.4, top DEV ≈ 54/54.
A solid mid-pack score for an agent assembled from scratch in one session on honest grounding,
with **no benchmark-specific tuning**.

> Single run; pass@1 in agentic evals is noisy by a few-to-tens of % (arXiv 2602.07150).
> Treat 56% as a point, not a precise estimate.

## The finding (triple-falsified)

The **only** lever that moved the metric is **provenance discipline** — grounding-as-behaviour:
cite exact canonical sources (a DB `record_path` verbatim, never a reconstructed path), read and
apply per-task policy addenda, and attach every source you used — for **every** outcome, including
refusals. This lifted the lookup class 8→10/10 and the decision class 2→7/8 in sampling.

Everything that added **reasoning scaffolding gave zero**, because the model is already competent
at the decisions themselves:

| add-on | effect |
|---|---|
| pre-act gate / structured policy rules (H2) | **0** — baseline and augmented produce identical outcomes; the model already resists prompt-injection / manager-claim / account-takeover traps |
| defeater protocol (specificity-priority, non-monotonic defaults) | **0** — 6/7 = 6/7; a flat "read every applicable addenda" already captures defeaters implicitly |
| post-hoc provenance completeness (deterministic harness layer) | **0** — added nothing; the remaining misses are files the agent never read (a reasoning-coverage gap), not a bookkeeping gap |

**Takeaway for a knowledge-graph roadmap:** invest in **provenance discipline and canonical
anchors**, not in elaborate schema storage or reasoning scaffolds — on a single-pass agent
benchmark where the model is already strong.

## What's here

```
REPORT.md                      full write-up (score, falsifications, ceilings, tool findings)
DESIGN.md                      experiment design and hypotheses
agent/claude_agent.py          the agent: Claude-via-OAuth loop + grounding/addenda protocol
agent/claude_run.py            run/score harness against the BitGN ECOM1 API
skill/schema-crystallization.md  a methodology skill drafted here — kept `candidate`:
                               its benchmark validation showed no benefit (honest negative)
```

## What's deliberately NOT here (fair play)

ECOM1 has a `fair_play.md` that forbids exposing evaluation data. So this repo excludes:
- the benchmark's **policy book** and task instructions (the env's content),
- raw run logs (they contain task text and trajectories),
- `policy_rules.json` (a distilled copy of the policy book) — provide your own if reproducing,
- the upstream `bitgn/challenges` and `bitgn/sample-agents` repos (clone those from BitGN directly).

To reproduce: clone `bitgn/sample-agents`, drop `agent/claude_agent.py` + `claude_run.py` next to
the sample, export your own `BITGN_API_KEY`, and run with Claude via the `claude` CLI (OAuth).

## Companion experiment

A sister run the same session — an AI agent reaching space in the *No Human Allowed* MMO — lives
at [`Disentinel/nha-claudiakerman`](https://github.com/Disentinel/nha-claudiakerman). Together they
bracket a theme: adaptive strategy wins (NHA), and a pretty knowledge-graph idea that the metric
refused to confirm (this one) — recorded honestly rather than dressed up.

🤖 Built with [Claude Code](https://claude.com/claude-code)
