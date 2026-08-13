# Direction Delta: Authority, State Meaning, and Recovery Bound

Status: owner-confirmed

> Later reconciliation: the
> [recovery, correction, and verification delta](direction-revised-recovery-correction-and-verification-delta.md)
> makes the recovery bound follow durable task lineage, defines the
> incomplete-correction disposition at exhausted or unsafe recovery, and fixes
> verification routing. Original wording below is preserved as provenance.

Source: reviewer feedback and owner decisions recorded on 2026-08-06

## What changed

- Previous direction: startup confirmation bound the presented run inputs, but
  inherited technical planning still allowed the active run's flow to change at
  a later task boundary.
- New direction: A confirmed run's flow is immutable. `revise-flow` may shape an
  unconfirmed proposal. After authority publication, any flow change requires a
  newly presented and confirmed successor run.
- Previous direction: “ready” described successful owner-facing completion,
  while the existing controller also used `ready` for launch eligibility.
- New direction: the existing component-scoped launch meaning remains. Durable
  successful completion is a separate controller-owned `completion_ready`
  record, reported to the owner as ready work.
- Previous direction: repeated recovery eventually stopped, but no owner-chosen
  threshold determined when intervention began.
- New direction: each task permits at most three controller-authorized actor
  recovery continuations. Read-only reconciliation and process cleanup are
  free; unsafe or ambiguous ownership still stops immediately.
- Why: exact startup authority must remain truthful, state names must not have
  conflicting meanings, and the intervention boundary must be finite without
  adding another routine startup choice.

## What remains unchanged

- The owner confirms the complete presented authority once for an ordinary run.
- Completed task work still requires independent acceptance and a local commit.
- Correction limits remain three per finding by default and 10 per task.
- Notification publication remains a non-blocking convenience.
- A stopped run never silently acquires new authority.

## Practical impact

- Priority or conflict-rule impact: none. Trustworthy authority and readiness
  still take priority over uninterrupted progress.
- Scenario impact: proposal edits remain easy before confirmation. A later flow
  change stops the immutable run and prepares a successor. The third authorized
  recovery may finish; if another actor recovery is needed, the task stops
  before a fourth is authorized.
- Boundary impact: flow changes and recovery exhaustion are owner-visible
  authority and intervention rules, not values a task brief may invent.
- First useful proof impact: the one-task proof ends from durable
  `completion_ready` evidence without entering the task-set advancement
  protocol.

## Downstream plans to review

- `direction-revised-implementation-plan.md`: remove same-run flow revision,
  define the fixed recovery bound, and separate launch readiness from completed
  readiness.
- `direction-revised-implementation-map.md`: expand F0 compatibility review and
  remove the D2-02 briefing decision for the recovery threshold.
- `direction-revised-architecture-guide.md`: use component-qualified names and
  branch finalization between run completion and task-set advancement.
- `MVP-2-flow-contract.md`: retain as implementation provenance, not authority
  for post-confirmation flow revision.

## Decision status

- Confirmed decisions: post-confirmation flow changes require a successor run;
  lifecycle `ready` remains launch eligibility; successful completion uses a
  separate controller-owned `completion_ready` record; and each task has three
  actor recovery continuations.
- Recommendations awaiting approval: none.
- Assumptions: a successor run receives a new confirmation and carries only
  durable completed-task evidence, not live ownership or stale review state.
- Unresolved direction questions: none.
