# Direction Delta: Correction Bounds and Pre-Launch Validation

Status: owner-confirmed; incorporated into `direction-revised.md` on 2026-08-06

> Later reconciliation: the
> [recovery, correction, and verification delta](direction-revised-recovery-correction-and-verification-delta.md)
> supersedes the unconditional correction-completion clause when recovery is
> exhausted or process ownership is unsafe or ambiguous, and makes correction
> accounting follow durable task lineage. Original wording below is preserved
> as decision provenance.

Source: review findings and owner decisions recorded on 2026-08-06

## What changed

- Previous correction boundary: three unsuccessful fix-and-review cycles on
  the same issue stopped that issue, while alternating or newly introduced
  findings could continue without a mandatory task-wide stop.
- New correction boundary: every task must also have a finite task-wide
  correction ceiling bound by startup confirmation. The confirmed initial
  baseline is 10 authorized corrections per task across all of that task's
  findings; a multi-task run does not share one correction pool. Preparation
  presents each task's value before launch; changing the baseline later requires
  an explicit owner decision and the replacement must remain finite.
- Limit transition: authorize at most the confirmed number of corrections. Once
  authorized, a correction or no-edit correction disposition always completes
  and receives a fresh review. If that review requests another correction after
  the tenth task correction, stop before authorizing an eleventh. Apply the same
  rule to the per-finding limit.
- Previous notification wording: every needs-attention outcome appeared to
  require durable run status and a notification-event publication attempt,
  including ambiguity found before a run existed.
- New notification wording: ambiguity found during preparation returns an
  immediate actionable validation result, launches nothing, and creates no
  terminal run status or notification event. The durable needs-attention and
  notification guarantee begins only after active run authority exists.
- Why: every correction path needs guaranteed termination, while preparation
  errors occur during the owner-attended confirmation interaction and do not
  yet have a controller-owned run lifecycle.

## What remains unchanged

- Three unsuccessful corrections of the same underlying issue remain the
  initial per-finding default, unless the owner confirms another bounded value.
- Trustworthy readiness and the approved task boundary still take priority
  over uninterrupted progress.
- Once active run authority exists, run completion and needs-attention stops
  still produce durable status and one best-effort notification-event
  publication attempt.
- The first useful proof remains one task completed end to end. This delta does
  not expand the baseline's task-set preparation work.

## Practical impact

- Priority or conflict-rule impact: none; the new task-wide ceiling makes the
  existing bounded-stop priority enforceable for alternating findings.
- Scenario impact: a task stops when either its per-finding limit or mandatory
  task-wide ceiling prevents authorizing the next requested correction. It does
  not interrupt an already authorized correction or its fresh review.
  Pre-launch ambiguity remains in the preparation interaction instead of
  becoming a terminal run.
- Boundary impact: automated diagnosis may later recommend that repeated
  findings indicate a deeper design problem, but it may not replace the finite
  circuit breaker. Broader task-local replanning or refactoring may proceed
  autonomously only when that authority was confirmed upfront; otherwise the
  run stops and presents the proposed change for successor-run confirmation.
- First useful proof impact: none; it remains the successful one-task run that
  reaches durable completion readiness without routine intervention after startup.
- Stage 1 exit assurance impact: separate negative probes must exercise
  alternating or newly introduced findings exhausting the task-wide ceiling
  and prove that pre-launch ambiguity creates neither run authority nor a
  notification publication attempt.

## Downstream plans reviewed

- `direction-revised-implementation-plan.md`: make the task-wide correction
  ceiling mandatory, preserve diagnostic evidence for later work, and narrow
  terminal notification behavior to active runs.
- `direction-revised-architecture-guide.md`: define deterministic accounting,
  the pre-launch validation boundary, and the later advisory diagnosis and
  authority gate.
- `direction-revised-implementation-map.md`: update D1-03, D1-05, D1-06,
  D1-07, and D1-08 evidence ownership; preserve later diagnosis as
  post-baseline work.

## Decision status

- Confirmed decisions: every task has a finite per-finding limit; the initial
  task-wide ceiling is 10 authorized corrections per task, with an independent
  counter for each task, confirmed upfront; future architectural diagnosis
  starts as advisory; autonomous broader refactoring requires upfront authority;
  pre-launch ambiguity is an immediate preparation result, not a terminal run
  outcome. An authorized no-edit correction disposition consumes one task-wide
  cycle and one cycle for every affected finding, then receives fresh review.
- Recommendations awaiting approval: none.
- Assumptions: preparation presents the confirmed baseline value and the
  existing one-confirmation interaction binds it to the run.
- Unresolved direction questions: none block the baseline plan. D1-03 and
  D1-05 must use the same confirmed value before their briefs are marked ready.
