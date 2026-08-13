# Revised-Direction Canonical Transition Model

Status: draft target contract; technical companion to the draft successor plan

Date: 2026-08-06

Governing direction:
[direction-revised.md](direction-revised.md)

Owner-confirmed decision provenance:
[authority, state meaning, and recovery bound](direction-revised-authority-state-and-recovery-delta.md),
and [recovery, correction, and verification reconciliation](direction-revised-recovery-correction-and-verification-delta.md)

Draft successor proposal:
[direction-revised-implementation-plan.md](direction-revised-implementation-plan.md)

This document defines the target transition vocabulary for briefing unfinished
work. It does not claim that the current controller implements the target.
`controller-contract.md` and current code remain authoritative for existing run
directories until the relevant candidates are implemented and accepted.

Every state name below is component-qualified. In particular, `task.ready`
means launch eligibility; owner-facing completed readiness is represented by
the separate `task_completion.completion_ready` record.

## Proposal and authority

Owner: preparer for candidate records; controller for publication of active run
authority.

| State | Allowed next state | Trigger and evidence |
|---|---|---|
| `proposal.candidate` | `proposal.presented` or `proposal.rejected` | Deterministic manifest, policy, flow, task-source bytes, and digests either validate or return an immediate preparation result. |
| `proposal.presented` | `proposal.confirmed` or `proposal.superseded` | The owner confirms the exact presentation, or any byte edit retires this presentation and creates a new candidate. |
| `proposal.confirmed` | `proposal.published` or `proposal.rejected` | The controller revalidates the confirmation and exact digests before atomically publishing immutable run inputs. |
| `proposal.published` | terminal for this authority | A confirmed run's flow and other authority bytes never change in place. A later change starts a successor proposal. |
| `proposal.rejected` | terminal | Validation, confirmation, or publication failed without creating active run authority. |
| `proposal.superseded` | terminal | A replacement candidate may be prepared, but the old presentation is never revived. |

`revise-flow` may revise only an unconfirmed proposal. After
`proposal.published`, it may prepare a successor proposal but cannot repoint the
active run to different flow bytes.

## Run lifecycle

Owner: controller ledger.

| State | Meaning | Allowed next state |
|---|---|---|
| `run.initialized` | Immutable authority exists; dependency eligibility has not yet been published. | `run.ready` or `run.stopped` |
| `run.ready` | No task or attempt owns the run, and at least one approved `task.ready` may be selected. | `run.running` or `run.stopped` |
| `run.running` | The selected task has one live owned attempt. | `run.awaiting_inspection`, `run.resumable`, or `run.stopped` |
| `run.awaiting_inspection` | No process is live; verification, review, or correction routing owns the selected task. | `run.resumable`, `run.finalizing`, or `run.stopped` |
| `run.resumable` | Safe continuation is allowed and no process is live. | `run.running` or `run.stopped` |
| `run.finalizing` | Commit publication is being prepared or reconciled. | `run.ready`, `run.complete`, or `run.stopped` |
| `run.complete` | All approved tasks have durable completion evidence. | terminal |
| `run.stopped` | The immutable run needs attention and cannot continue under its present authority. | terminal; continuation requires a successor run |

`run.finalizing → run.complete` is the one-task/final-task branch.
`run.finalizing → run.ready` is available only after completion readiness,
advance eligibility, and dependency release establish another launch-eligible
task.

## Task lifecycle

Owner: controller ledger.

| State | Meaning | Allowed next state |
|---|---|---|
| `task.initialized` | Approved but dependencies are not yet satisfied. | `task.ready` or `task.stopped` |
| `task.ready` | Dependencies are satisfied and the task is eligible to launch. | `task.running` or `task.stopped` |
| `task.running` | The task owns the run's live attempt. | `task.awaiting_inspection`, `task.resumable`, or `task.stopped` |
| `task.awaiting_inspection` | The process is absent and controller checks/review routing may proceed. | `task.accepted`, `task.resumable`, or `task.stopped` |
| `task.resumable` | A safe actor continuation may be authorized. | `task.running` or `task.stopped` |
| `task.accepted` | Matching finalization and local-commit evidence are durable. | terminal task lifecycle state |
| `task.stopped` | The task cannot continue inside this immutable run. | terminal task lifecycle state |

`task.accepted` does not mean launch-ready and does not itself release
dependencies. Completion reporting belongs to the separate task-completion
component below.

## Flow cursor

Owner: controller state transition functions; requested by the restartable
runner.

| State | Allowed next state |
|---|---|
| `flow.idle` (persisted as a null step) | First configured step when a task is selected |
| `flow.preflight` | Next configured step or a routed stop |
| `flow.implement` | `flow.verify`, `flow.semantic_review`, or a routed stop, depending on the confirmed profile |
| `flow.verify` | `flow.semantic_review` or a routed stop |
| `flow.semantic_review` | `flow.correction`, `flow.accept`, or a routed stop |
| `flow.correction` | `flow.semantic_review` after the authorized correction or no-edit disposition finishes normally, or a routed needs-attention stop after `correction_cycle.incomplete_due_to_recovery` |
| `flow.accept` | Finalization, then `flow.idle` at a completed task boundary |

Optional configured steps may be skipped only as already represented by the
confirmed flow bytes. A post-confirmation cursor transition never changes those
bytes. `CHANGES_REQUESTED` authorizes correction only when both the affected
finding counters and the task counter permit the next cycle.

## Attempts and recovery

Owner: controller for attempt identity, authorization, and recovery accounting;
actor transport for process execution and terminal result publication.

Attempt lifecycle: `attempt.prepared → attempt.running → attempt.terminal`.
A failure before process launch still publishes a terminal attempt. Terminal
reasons are `complete`, `needs_input`, `blocked`, `failed`, `timed_out`,
`interrupted`, `missing_result`, and `failed_to_start`; they are outcomes, not
task acceptance states.

Every logical task has a durable `task_lineage_id`. Recovery continuations,
task-wide correction usage, and stable per-finding correction usage are keyed
to that lineage. A successor continuing substantially the same scope and
outcome inherits the lineage and counters even when the work is renamed,
re-proposed, or moved to another run. A separately documented task with a
distinct, measurable, non-duplicative outcome and scope receives a new lineage
and counters. Preparation rejects duplicate tasks with substantially the same
scope and outcome; this does not create dynamic runtime task spawning.

Each task lineage persists `recovery_continuations_used` from 0 through 3. Authorizing
an actor resume or relaunch increments it before launch. The authorized third
continuation may finish. If another continuation is required, stop before
authorizing a fourth. A successful recovery does not reset the counter.
Read-only record reconciliation and process cleanup do not consume it. A live
or ambiguously owned process rejects another launch and stops immediately when
safe ownership cannot be established.

## Verification outcome routing

Owner: verification executor for evidence; controller for transition and
accounting.

| Outcome and precondition | Exactly one next route | Counter and evidence effect |
|---|---|---|
| `passed` | `flow.semantic_review` | No counter is consumed. |
| `authorized_gap` for the exact startup-authorized repository gate, with every targeted check passed | `flow.semantic_review` | Bind the exact gap into verification, review, finalization, and completion evidence. It consumes no counter and may eventually reach `task_completion.completion_ready`. |
| `authorized_gap` when any targeted check failed | Treat as `failed`; create or update the stable verification finding and route to `flow.correction` when bounds permit. | A targeted check failed, so the gap cannot mask it. Correction authorization consumes task-wide and affected-finding counters. |
| `failed` | Create or update the stable verification finding and route to `flow.correction` when bounds permit. | Correction authorization consumes task-wide and affected-finding counters. |
| `timed_out` | Create or update the stable verification finding and route to `flow.correction` when bounds permit. | Correction authorization consumes task-wide and affected-finding counters. |
| `interrupted` with safe recovery capacity | D1-01 recovery, then retry the same verification subject. | Consume recovery accounting, not correction accounting. |
| `interrupted` with exhausted recovery or unsafe/ambiguous ownership | `task.stopped` and `run.stopped`, followed by `run_status.needs_attention`. | Consume no new correction authorization. If an authorized correction is open, first publish `correction_cycle.incomplete_due_to_recovery` and preserve all consumed counts. |

## Findings and correction

Owner: controller finding ledger; fresh reviewers supply dispositions but do
not mutate state.

| State | Allowed next state | Meaning |
|---|---|---|
| `finding.open` | `finding.correction_authorized`, `finding.resolved`, or `finding.exhausted` | A current fresh review reports the stable finding identity. |
| `finding.correction_authorized` | `finding.awaiting_fresh_review` or `correction_cycle.incomplete_due_to_recovery` | The correction or no-edit disposition consumes the task-lineage and affected-finding counters and normally finishes; exhausted or unsafe recovery takes the explicit incomplete route. |
| `finding.awaiting_fresh_review` | `finding.resolved`, `finding.open`, or `finding.exhausted` | A new independent review decides whether the issue is gone, persists within bounds, or requires a forbidden next cycle. |
| `finding.resolved` | terminal for that finding occurrence | Fresh review no longer reports the issue. |
| `finding.exhausted` | terminal and routes the task to `task.stopped` | Fresh review requests another correction but the next authorization would exceed a confirmed limit. |
| `correction_cycle.incomplete_due_to_recovery` | terminal and routes to `task.stopped`, `run.stopped`, then `run_status.needs_attention` | Recovery is exhausted or process ownership is unsafe/ambiguous during an authorized correction. Preserve already-consumed task-lineage and finding accounting; authorize no further correction in this run. Partial work is ineligible for acceptance, completion, or successor carry-forward. |

The normal `finding.correction_authorized → finding.awaiting_fresh_review`
transition applies only when the correction completes safely. Safety and
recovery limits override its normal completion guarantee.

Ambiguous finding correlation returns reviewer `INCONCLUSIVE` and stops; it
never resets a counter by inventing a new identity.

## Finalization

Owner: controller finalization operation; Git supplies observed effect evidence.

| State | Allowed next state | Meaning |
|---|---|---|
| `finalization.prepared` | `finalization.effects_complete` or `finalization.mismatch` | Immutable subject, exact paths, expected workspace, evidence digests, and commit intent are bound. |
| `finalization.effects_complete` | `finalization.complete` or `finalization.mismatch` | The exact local task commit is durably identified. |
| `finalization.complete` | terminal | Terminal `task.accepted` and matching commit evidence may be published. |
| `finalization.mismatch` | terminal and routes to `run.stopped` | Scope drift or ambiguous/mismatched effect evidence prevents acceptance. |

## Completion and advancement

Owner: controller.

`task_completion.completion_ready` is a separate immutable record. It is
published once after `task.accepted` and binds the task, finalization operation,
local commit, and owner-facing completion status. It is not a task lifecycle
state and never means launch eligibility.

After publication, exactly one branch applies:

- No approved task remains: publish `run.complete`. Stage 1 uses this branch and
  does not require an advancement record. D1-06 owns
  `run.finalizing → run.complete → run_status.run_complete`.
- Approved tasks remain: publish `advance.advance_eligible`, release only the
  satisfied dependencies, transition each newly eligible
  `task.initialized → task.ready`, then transition `run.finalizing → run.ready`.

Reviewer `ACCEPT`, `task.accepted`, and `completion_ready` do not independently
select or launch another task. Replay of completion or advancement is a no-op
after the matching immutable evidence exists.

## Terminal status and notification

Owner: controller for `run_status.run_complete` or
`run_status.needs_attention`; record-only publisher for the logical event
outcome.

The controller publishes terminal status after active authority exists. For a
completed run, `run.complete` is durable before `run_status.run_complete`. It
then derives one deterministic logical event identity. The publisher returns
`notification.accepted` or `notification.known_failed`. A crash may leave the
physical call outcome unknown; recovery may repeat the call only with the same
logical identity. This is not a prepared publication state machine, and no
notification outcome changes acceptance, completion, advancement, or terminal
run status.

## Successor runs

Owner: preparer and controller through the ordinary proposal-publication path.

A published run never changes authority. A requested flow, permission, task
range, or stop-rule change first leaves the predecessor terminal with no live
or ambiguously owned process. The successor proposal may carry a predecessor
task forward as completed only when mutually bound evidence contains terminal
`task.accepted`, the exact local task commit/finalization evidence, and
`task_completion.completion_ready`, plus the remaining approved work. A commit
without matching acceptance and completion readiness is not complete;
successor preparation stops while predecessor finalization is unresolved so the
controller can reconcile the predecessor first instead of skipping or rerunning
the task.
It carries no selected task, live attempt, recovery ownership, review verdict,
uncommitted finalization, or stale acceptance evidence. The owner receives the
new presentation and confirms its exact bytes before the successor is
published. For substantially the same scope and outcome, it inherits the
lineage and counters: `task_lineage_id`, `recovery_continuations_used`,
task-wide correction usage, and stable per-finding correction usage. Renaming,
re-proposing, or moving the same work cannot reset them. A separately documented
task with a distinct, measurable, non-duplicative outcome and scope receives a
new lineage and counters; preparation rejects a duplicate same-scope task.

## External outcomes that trigger transitions

These values are evidence or decisions, not additional controller-owned state
machines:

| Source | Outcomes used by the transition model |
|---|---|
| Actor transport | `complete`, `needs_input`, `blocked`, `failed`, `timed_out`, `interrupted`, `missing_result`, `failed_to_start` |
| Verification executor | The outcomes and preconditions in [Verification outcome routing](#verification-outcome-routing); the list alone never determines a transition. |
| Fresh semantic reviewer | `ACCEPT`, `CHANGES_REQUESTED`, `INCONCLUSIVE` |
| Git reconciliation | matching commit, proven no effect, ambiguous or mismatched effect |
| Notification publisher | accepted, known failed, or physically ambiguous with same-ID replay |
