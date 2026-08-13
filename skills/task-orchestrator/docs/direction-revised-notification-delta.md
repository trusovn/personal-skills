# Direction Delta: Notification Publication Boundary

Status: owner-confirmed; incorporated into `direction-revised.md` on 2026-08-06

> Later reconciliation: the
> [recovery, correction, and verification delta](direction-revised-recovery-correction-and-verification-delta.md)
> confirms that notification publication remains after durable terminal status
> and outside correction and recovery authority. Original wording below is
> preserved as provenance.

Source: reviewer feedback and owner correction on 2026-08-06

## What changed

- Previous direction: the task orchestrator itself had to produce an active
  notification when work became ready or needed attention.
- New direction: when the run completes or needs attention, the task
  orchestrator first preserves a concise durable terminal status, derives one
  logical idempotent notification event from that status, then makes a
  best-effort publication call and finishes without waiting for delivery. A
  physical call may repeat with the same event identity after an ambiguous
  crash. A separate notification mechanism or service owns delivery to the
  owner, delivery retries, and delivery visibility.
- Why: Notification is a convenience and must not complicate, block, or raise
  the cost of proving the reviewed task flow.

## What remains unchanged

- Ready still requires completed implementation, required checks, independent
  acceptance, and a durable local task commit.
- Ready and needs-attention outcomes still require a concise durable status that
  the owner can inspect.
- The intended complete experience still actively notifies the owner; this
  delta moves that responsibility outside the task orchestrator.
- Notification publication or delivery failure does not undo task acceptance,
  the local commit, completion readiness, advancement, run completion, baseline acceptance, or
  the durable terminal status. Publication is already the end of orchestrator
  work, so failure blocks nothing.

## Practical impact

- Priority or conflict-rule impact: none. Trustworthy readiness and the
  approved task boundary still take priority over uninterrupted progress.
- Scenario impact: after publishing run-complete or needs-attention status, the
  orchestrator derives one deterministic logical event identity and makes a
  best-effort publication call. Known success or failure ends orchestrator work.
  If a crash makes the outcome unknowable, recovery may repeat the physical call
  with the same event identity. Intermediate `completion_ready` transitions do not
  publish notification events.
- Boundary impact: the orchestrator owns event publication only. A separate
  notification mechanism or service owns delivery and any retry policy. That
  service's retry policy is technical policy and is not part of startup
  confirmation for an orchestrator run.
- First useful proof impact: the proof checks logical event identity and that
  known failure or ambiguous same-identity replay blocks nothing. Publisher
  success, active delivery, and owner visibility are not acceptance criteria.

## Downstream plans reviewed

- `direction-revised-implementation-plan.md`: limits publication to terminal
  run outcomes and defers active delivery.
- `direction-revised-architecture-guide.md`: separates the publisher boundary
  from the delivery service and removes delivery retries from run authority.
- `direction-revised-implementation-map.md`: makes D1-06 own the record-only
  publisher stub and keeps delivery outside the current candidate set.

## Decision status

- Confirmed decisions: terminal publication blocks nothing; notification is a
  best-effort convenience; one logical idempotent event may have more than one
  physical invocation after ambiguous crash recovery; notification delivery is
  a separate mechanism or service; the current baseline uses a record-only
  publisher stub; intermediate task advancement requires durable completion readiness
  status but no notification event.
- Recommendations awaiting approval: none.
- Assumptions: the separate notification service will consume the durable event
  format in later work without changing completion or needs-attention semantics.
- Unresolved direction questions: none block owner review of the draft successor
  proposal.
