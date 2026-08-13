# Recovery, Correction, and Verification Reconciliation Delta

Status: owner-confirmed

Date: 2026-08-06

Governing direction:
[direction-revised.md](direction-revised.md)

Earlier owner-confirmed deltas:
[notification boundary](direction-revised-notification-delta.md),
[correction/pre-launch boundary](direction-revised-correction-and-prelaunch-delta.md), and
[authority/state/recovery boundary](direction-revised-authority-state-and-recovery-delta.md)

## Purpose and precedence

This delta reconciles recovery, correction, verification, successor, and gate
ownership across the earlier decisions. Safety and recovery limits override
the normal correction-completion guarantee. Where an earlier delta says every
authorized correction completes and receives fresh review, that rule now means
every authorized correction **normally** completes and receives fresh review,
subject to the exhausted-recovery and unsafe-ownership exception below. All
other earlier decisions remain in force.

## Confirmed decisions

### Safety precedence during an authorized correction

- An authorized correction normally completes and receives fresh review.
- If recovery is exhausted or process ownership is unsafe or ambiguous while
  that cycle is open, publish
  `correction_cycle.incomplete_due_to_recovery`.
- Preserve already-consumed correction accounting, stop the task and run with
  needs-attention status, and authorize no further correction in that run.
- Partial work cannot become accepted, completed, or successor carry-forward
  evidence.
- The first and third recovery continuations may be authorized and completed.
  A requested fourth continuation, or unsafe or ambiguous ownership at any
  count, takes the incomplete-correction route when a correction is open.

### Durable task lineage

All task-scoped circuit breakers follow a durable `task_lineage_id`:

- recovery continuations;
- task-wide correction usage; and
- stable per-finding correction usage.

A successor continuing materially the same scope and outcome inherits the
lineage and counters. Renaming, re-proposing, or moving substantially the same
scope and outcome to another run cannot reset them. A separately documented
task with a distinct, measurable, non-duplicative outcome and scope receives a
new lineage and counters. Preparation rejects duplicate tasks with
substantially the same scope and outcome. This rule does not authorize dynamic
runtime task spawning.

### Deterministic verification routing

| Verification outcome | Required next route | Accounting and evidence |
|---|---|---|
| `passed` | Semantic review. | No recovery or correction counter is consumed. |
| `authorized_gap` | Semantic review only for the exact startup-authorized repository gate and only when every targeted check passed. | Bind the exact gap into verification, review, finalization, and completion evidence. It consumes no counter and may eventually reach `task_completion.completion_ready`. |
| `authorized_gap` with any targeted check failed | Treat as `failed`; create or update the stable verification finding and route to correction when bounds permit. | The gap cannot mask targeted failure. Correction authorization consumes the task-wide and affected-finding counters. |
| `failed` | Create or update a stable verification finding and route to correction when bounds permit. | Correction authorization consumes the task-wide and affected-finding counters. |
| `timed_out` | Create or update a stable verification finding and route to correction when bounds permit. | Correction authorization consumes the task-wide and affected-finding counters. |
| `interrupted` with safe recovery capacity | D1 recovery, then retry the same verification subject. | Consume recovery accounting, not correction accounting. |
| `interrupted` with exhausted recovery or unsafe/ambiguous ownership | Needs-attention stop. | Consume no new correction authorization; use `correction_cycle.incomplete_due_to_recovery` when an authorized correction is open. |

Each verification outcome has exactly one route. Notification publication
occurs only after durable terminal status and owns no correction or recovery
authority.

### Gate and preparation ownership

- F0 proves inherited authority compatibility and denial of same-run mutation;
  it does not prove successor reconfirmation.
- D1-05 and G1 own preparation and reconfirmation for a one-task successor.
- D2-04 and G4 own stopped task-set successor reconfirmation and carry-forward
  of the predecessor's task lineages and counters.
- G1 retains synthetic known-failure and ambiguous same-identity notification
  replay injection.
- The real G3 task must reach `task_completion.completion_ready`,
  `run.complete`, `run_status.run_complete`, and a deterministic logical
  terminal-event identity. Publisher success remains non-blocking.

## Finite contract cases

Planning and gate evidence must cover:

- safety precedence: normal correction completion; first and third recovery;
  requested fourth recovery; and ambiguous ownership during correction;
- lineage: same task in a successor, renamed same-scope work, a distinct
  documented subtask, and rejection of a duplicate same-scope subtask;
- verification: passed, exact authorized repository gap, targeted failure plus
  a gap, failed, timed out, interrupted with capacity, and interrupted with
  exhausted or ambiguous recovery;
- gate ownership: F0 denial, D1-05 one-task successor, D2-04 stopped task-set
  successor, and the complete G3 terminal branch; and
- retrieval: D1-01 for single-task recovery, while D2-02 restores task-set
  position after controller restart and delegates actor continuation to D1-01.

## Direction ledger

- Confirmed decisions: all clauses above.
- Assumptions: stable task lineage is assigned during preparation and is
  persisted across successor references.
- Unresolved direction questions: none.
