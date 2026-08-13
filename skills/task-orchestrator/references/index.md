# Task Orchestrator Current-Information Index

Status: operator reference

Freshness: 2026-08-06

Use current references first. Treat `docs/history/` as opt-in implementation
evidence, never as ordinary operating authority.

| Need | Read | Avoid initially |
|---|---|---|
| Initialize, launch, or inspect a run | [operator-guide.md](operator-guide.md) | `docs/history/` and direct adapter commands |
| Understand authority and state | [controller contract](../docs/controller-contract.md) | old stage contracts |
| Modify controller behavior | [architecture-map.md](architecture-map.md), then the owning source and test | unrelated modules |
| Diagnose interruption or request recovery | [operator-guide.md](operator-guide.md#interruption-and-recovery) | direct `codex_worker.py resume` |
| Plan unfinished work | [revised direction](../docs/direction-revised.md), [notification boundary delta](../docs/direction-revised-notification-delta.md), [correction/pre-launch boundary delta](../docs/direction-revised-correction-and-prelaunch-delta.md), [authority/state/recovery boundary delta](../docs/direction-revised-authority-state-and-recovery-delta.md), [recovery/correction/verification reconciliation delta](../docs/direction-revised-recovery-correction-and-verification-delta.md), [draft implementation proposal](../docs/direction-revised-implementation-plan.md), then [candidate map](../docs/direction-revised-implementation-map.md) to select one unit, then the relevant [architecture and briefing guide](../docs/direction-revised-architecture-guide.md) sections and [canonical transition model](../docs/direction-revised-transition-model.md) | superseded Stage/MVP plans and completed task briefs |
| Construct current inputs | [minimal run policy](../assets/examples/minimal-run-policy.json), [minimal manifest](../assets/examples/minimal-task-manifest.json), then the schemas | hand-authored fields not in schemas |

Current public entry point:
`python3 scripts/controller.py {init,run-next,inspect,revise-flow}`.

Current limitation: the controller does not yet expose safe recovery, semantic
review/correction, recoverable acceptance finalization and local commit,
durable `completion_ready`, advance eligibility and automatic advance, or
plan-to-manifest preparation.
