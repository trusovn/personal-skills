# Task Orchestrator: Revised-Direction Implementation Plan

Status: draft successor plan for owner review

Date: 2026-08-06

Governing direction, including the incorporated notification, correction,
authority/state/recovery, and reconciliation boundaries:
[direction-revised.md](direction-revised.md)

Decision provenance: [notification boundary](direction-revised-notification-delta.md),
[correction/pre-launch boundary](direction-revised-correction-and-prelaunch-delta.md),
[authority/state/recovery boundary](direction-revised-authority-state-and-recovery-delta.md),
and [recovery/correction/verification reconciliation](direction-revised-recovery-correction-and-verification-delta.md)

Superseded forward plan:
[stage-3-mvp-rebaseline.md](stage-3-mvp-rebaseline.md)

Implemented foundation evidence:
[MVP-2-result.md](stage-3-mvp-tasks/MVP-2-result.md)

Candidate briefing units:
[direction-revised-implementation-map.md](direction-revised-implementation-map.md)

Architecture and data-flow decisions for briefing:
[direction-revised-architecture-guide.md](direction-revised-architecture-guide.md)

Canonical target transitions for briefing:
[direction-revised-transition-model.md](direction-revised-transition-model.md)

## Purpose and authority

If approved, this document replaces the old Stage 3 MVP rebaseline for
unfinished work. It does not rewrite completed plans or result records. Those
files remain evidence of how the current controller was built, but they do not
define the remaining product path where they conflict with the revised
direction.

The revised direction, which incorporates the owner-confirmed notification,
correction, pre-launch, authority, state-meaning, recovery, lineage, and
verification-routing boundaries, is
the authority for owner-visible outcomes, priorities, scope, trust, and
intervention. This draft proposes an
implementation order inside those boundaries. If approved, a future task brief
may choose technical details, but it may not weaken completed readiness,
independent review, bounded correction, the startup authority grant, the
required local commit, or the stop rules.

## Decision summary

The shortest useful path is one dependable reviewed flow, not an operator
choice among workflow profiles:

```text
prepare and confirm one task
    -> implement
    -> check
    -> fresh independent review
    -> correct and fresh re-review when required
    -> reviewer ACCEPT / become acceptance eligible
    -> create one local task commit
    -> publish and report completion_ready
    -> best-effort publish one logical “I'm done” notification event
```

The first proof must complete that path without routine owner intervention
after startup, including recovery through the Stage 1 task-local primitive.
The next delivery stage extends the same path to an ordered task set and
coordinates controller restarts by reusing that recovery authority.
Configuration already implemented by
MVP-2 may remain underneath the reviewed default, but it is not a product
milestone and should not complicate the initial operator experience.

## Current position

### Implemented foundation

- The deterministic controller persists run policy, task authority, process
  and attempt records, Git observations, verification evidence, and a
  one-task-at-a-time ledger.
- The current public commands are `init`, `run-next`, `inspect`, and
  `revise-flow`.
- Inspection can establish mechanical eligibility. It does not yet perform
  semantic acceptance, commit task work, or advance through a run.
- MVP-2 implemented a versioned closed flow contract, built-in profile data,
  a controller-owned flow revision pointer that the revised direction now
  restricts to unconfirmed proposals or confirmed successor runs, a persisted
  step/correction cursor, bounded correction transitions, and strict
  handoff/outcome envelopes.

### MVP-2 evidence status

The MVP-2 result is marked `READY_FOR_REVIEW`, not independently accepted. Its
implementation and focused test evidence are useful, but downstream work must
not silently convert that status into an acceptance claim. Before relying on
the contract as a stable foundation, run a fresh bounded acceptance check
against the current bytes, the relevant owning suites, and the revised
direction. Matching the recorded MVP-2 result is insufficient when the recorded
contract conflicts with current authority. Defects found there belong to a
bounded foundation correction, not to a redesign of the remaining stages.

### Still missing from the desired experience

- preparing reviewable run inputs from a well-defined task document;
- one startup summary and confirmation covering scope, outcomes, permissions,
  and task-specific stop rules;
- an implementation/check/review/correct/re-review runner;
- a separate reviewer that cannot accept its own implementation;
- safe task-local correction using the existing implementation context while
  useful and a complete handoff when it is not;
- recoverable finalization that commits the accepted bytes before publishing
  terminal task acceptance;
- durable task-completion and terminal run status, plus best-effort notification
  event publication for run-complete and needs-attention outcomes; active
  delivery belongs to a separate deferred service;
- safe recovery from interruption without duplicate launch;
- completion-ready-gated advance through an ordered task set; and
- real single-task and multi-task evidence that ordinary work needs no
  babysitting.

## Disposition of the implemented configurable flow

Keep the implemented contract, but narrow its role:

- `reviewed` is the one initial operator path.
- Other valid profiles remain testable data and possible later capabilities;
  they are not initial owner-facing choices or exit criteria.
- Omitted review may remain representable internally, but it can never produce
  `task_completion.completion_ready`.
- The current 50% context-use threshold remains an implementation baseline
  while evidence is gathered. The governing requirement is to reuse useful
  context and hand off before it harms reliability or wastes tokens. Changing
  the threshold later is a technical correction unless it changes an
  owner-visible trust or intervention boundary.
- `revise-flow` may revise only an unconfirmed proposal. A published run's flow
  is immutable; any later flow change is presented and confirmed as a successor
  run. Actors cannot revise the flow, permissions, task range, owner-confirmed
  correction bounds, or stop rules.
- The existing task-level correction cursor may remain as implementation data,
  but it is not the governing default stop rule. D1-03 must enforce the
  confirmed per-finding recurrence limit and a mandatory finite overall task
  correction ceiling presented and owner-confirmed upfront.

Do not remove the completed configuration work merely because it is no longer
on the product critical path. Do not build additional configuration UI,
profiles, step kinds, or plugin machinery before the reviewed path is proven.

## New delivery stages

The old Stage 1-5 and Stage 3 MVP labels remain implementation history. Forward
tracking uses the stages below. Candidate IDs and dependencies are listed in
the companion implementation map; they are not executable briefs.

### Foundation checkpoint — confirm the inherited boundary

Outcome: establish that the current controller and MVP-2 contract are a sound,
truthfully documented starting point for the new path.

Required result:

- independently review the current MVP-2 bytes and its recorded findings;
- run the flow/state/controller owning suites on the reviewed bytes;
- record any accepted correction beside the MVP-2 result;
- keep mechanical eligibility distinct from semantic acceptance; and
- freeze unrelated hardening unless a later stage exposes a relevant defect.

Exit evidence: a fresh review disposition and passing behavioral evidence for
profile validation, cursor coherence, correction bounds, pre-confirmation flow
revision, rejection of same-run post-confirmation revision, and wrong-actor
launch denial. One-task successor preparation and reconfirmation belong to
D1-05/G1, not F0.

This checkpoint confirms inherited infrastructure. It is not a user-facing
delivery stage.

### Direction Stage 1 — prove one task reaches completion readiness

Outcome: launch the system from one well-defined task document, confirm its
authority once, and receive durable `completion_ready` evidence with a local
commit and no routine intervention.

#### 1. Prepare and confirm authority

- Normalize one supported task-document form into reviewable run inputs.
- Present the task scope, intended outcome, required permissions, applicable
  stop rules, per-finding recurrence limit, confirmed finite task-wide
  correction ceiling of 10 authorized corrections per task, and whether each
  permission restriction is
  mechanically enforced before execution.
- Stop on ambiguity instead of inferring missing product, architecture, scope,
  or permission decisions.
- Obtain one explicit startup confirmation that binds the effective permission
  envelope, including any unenforced fallback disclosed because a sandbox is
  unavailable. Ordinary implementation, checking, review, correction,
  acceptance, and local commit then proceed without more confirmation.
- Submit the confirmed digest-bound proposal to the controller; only the
  controller may revalidate and atomically publish active run authority.
- Reject duplicate tasks with substantially the same scope and outcome. Assign
  a new `task_lineage_id` only to a separately documented task with a distinct,
  measurable, non-duplicative outcome and scope. A one-task successor that
  continues materially the same work inherits the lineage and all counters and
  is presented and reconfirmed through D1-05/G1.

Evidence: a complete supported task document produces deterministic reviewable
inputs; ambiguous scope, dependencies, verification, or permission authority
returns an immediate actionable preparation result before any run authority or
agent launch, leaves the repository unchanged, and creates no terminal run
status or notification-publication attempt.

#### 2. Implement, check, review, and correct

- Run the implementation agent inside the confirmed effective permission
  envelope. Use an approved sandbox when available; otherwise use only the
  explicitly disclosed and owner-confirmed unenforced envelope.
- Run controller-owned mechanical checks and configured behavioral checks.
- Route verification deterministically. `passed` proceeds to semantic review.
  `authorized_gap` proceeds to semantic review only for the exact
  startup-authorized repository gate when every targeted check passed; bind the
  gap into verification, review, finalization, and completion evidence, and
  consume no counter. A targeted failure plus a gap is `failed`. `failed` or
  `timed_out` creates or updates a stable verification finding and routes to
  correction when bounds permit; correction authorization consumes the
  task-wide and affected-finding counters. `interrupted` routes through D1
  recovery and consumes recovery accounting, not correction accounting.
- Start every semantic review in a fresh reviewer session that did not
  implement the work. Give it intended read-only authority and enforce that
  boundary when available; otherwise disclose and confirm the actual effective
  permissions before startup.
- Carry stable finding identity and evidence, source review and outcome,
  correction linkage and stated approach, changed areas, check evidence,
  fresh-review disposition, and durable artifact references through the
  structured history and handoff.
- Route ordinary task-local `CHANGES_REQUESTED` findings to correction without
  owner involvement.
- Reuse the implementation context while useful; otherwise start a fresh
  implementation session from a concise complete handoff.
- Route every genuine-interruption resume or relaunch through the single
  controller-owned task-recovery authority. Persist
  `recovery_continuations_used`, increment it before actor resume or relaunch,
  and permit at most three controller-authorized recovery continuations per
  durable task lineage. Finish an authorized third
  continuation, then stop before a fourth. Successful recovery does not reset
  the counter. Read-only reconciliation and process cleanup do not consume it;
  live or ambiguous ownership denies launch immediately.
- Require a fresh review after every correction.
- Each durable task lineage has its own counters. Authorize at most 10
  corrections per lineage and
  at most the confirmed number for each stable finding identity. Authorization
  consumes one task-wide cycle and one cycle for every affected finding,
  including a correction disposition that makes no repository edit.
- An authorized correction normally completes and receives fresh review.
  Safety and recovery limits override that guarantee. Recovery resumes the
  in-flight cycle rather than authorizing another one; if recovery is exhausted
  or process ownership is unsafe or ambiguous, publish
  `correction_cycle.incomplete_due_to_recovery`, preserve already-consumed
  correction accounting, stop the task and run with needs-attention status,
  and authorize no further correction in that run. Partial work cannot become
  accepted, completed, or successor carry-forward evidence.
- If the fresh review after the tenth task correction requests another
  correction, stop before authorizing an eleventh correction. Apply the same
  rule when a fresh review continues to report a finding after its per-finding
  limit. Also stop on `INCONCLUSIVE`, unclear intent, permission expansion,
  scope expansion, or unsafe state.

Evidence: a synthetic task passes after at least one injected
`CHANGES_REQUESTED` cycle; the first reviewer never becomes the implementer;
the re-review is fresh; unsupported questions and exact same-issue
exhaustion stop with durable evidence and no acceptance. Alternating and newly
introduced findings exercise the exact task-wide boundary and cannot reset or
bypass it. Recovery evidence covers the first and third authorized
continuations, stop-before-fourth, free reconciliation and cleanup, non-reset
after success, and immediate live or ambiguous process denial. Verification
evidence covers `passed`, the exact `authorized_gap`, targeted failure plus a
gap, `failed`, `timed_out`, `interrupted` with recovery capacity, and
`interrupted` with exhausted or ambiguous recovery. The final two cases use the
incomplete-correction disposition when a correction is open, retain consumed
counts, and cannot produce acceptance.

#### 3. Finalize acceptance, commit, report, and publish an event

- Treat a fresh reviewer `ACCEPT` as eligibility to begin controller-owned
  finalization, not as terminal task acceptance or dependency release.
- Revalidate the evidence required by the reviewed path, prepare one
  replay-safe finalization operation for exactly the selected task, and create
  one local commit containing the accepted task work.
- Never push commits or publish repository changes remotely.
- Publish terminal task `accepted` only after the required commit is durably
  identified and the finalization operation is complete.
- Do not publish `completion_ready` until the commit is durably identified and
  the repository is in the expected post-task state.
- After the immutable completion record is durable and no approved task
  remains, D1-06 owns
  `run.finalizing → run.complete → run_status.run_complete`.
- Make commit failure or ambiguous commit publication recoverable without
  duplicate acceptance or a second task commit.
- Publish a concise durable status, then derive one logical idempotent
  notification event and invoke the publisher on a best-effort basis when the
  one-task run completes.
- After active run authority exists, publish the same quality of durable
  terminal status and event for any needs-attention stop exercised by this
  stage. Pre-launch preparation errors remain outside this lifecycle.
- Implement the baseline publisher as a record-only stub: idempotently accept
  the logical event identity, status identity and digest, acknowledge when
  possible, and perform no delivery or retry work.
- Treat known publisher success or failure as terminal. Do not wait for delivery
  or claim that the owner saw a notification. If a crash leaves the call outcome
  unknown, recovery may invoke the same logical event identity again; do not
  promise exactly one physical invocation and do not add a prepared publication
  protocol. Notification failure never blocks task acceptance, completion
  readiness, advancement, run completion, or baseline closure.

Evidence: accepted task bytes become exactly one local commit; an unaccepted,
inconclusive, out-of-scope, or exhausted task creates no commit; replay is a
no-op; an injected interruption around commit publication recovers to one
unambiguous outcome; run complete and needs attention each leave durable status
and one deterministic logical notification-event identity. The normal stub path
may record success, known failure records visible best-effort failure, and an
injected crash ambiguity may replay only the same event identity. All outcomes
leave terminal status and acceptance unchanged and require no delivery system.

#### 4. Expose one thin runner path

- Provide one prepare/confirm/start-or-continue route for the reviewed flow.
- Keep raw transcripts and future task documents out of the normal supervisor
  context.
- Report current task, current step, completed work, next action, and stop
  reason from controller-owned records.
- Do not expose fast/strong profile selection as required startup work.

Evidence: after the single startup confirmation, one persistent or
automatically restartable runner path completes every ordinary transition
without owner-issued commands, manual ledger edits, or direct
transport-adapter commands. A documented resume command may recover a genuine
interruption; it cannot be required for ordinary stepping.

#### Stage 1 exit

Stage 1 is complete only after:

1. the foundation checkpoint passes;
2. a disposable synthetic task exercises correction, fresh re-review,
   acceptance, local commit, `completion_ready`, run-complete status, and
   non-blocking logical notification-event publication to the record-only stub;
3. stop probes exercise ambiguity, missing authority, inconclusive review, and
   same-issue correction exhaustion without commit; alternating or newly
   introduced findings also exhaust the mandatory task-wide ceiling without
   commit, while pre-launch ambiguity creates no run or notification attempt;
4. every distinct implementer/correction, reviewer, and verification execution
   boundary proves that its effective authority matches the startup
   confirmation, using behavioral enforcement probes where available or
   durable disclosure and confirmation of the unenforced envelope otherwise;
5. one owner-approved real local task reaches
   `task_completion.completion_ready`, `run.complete`,
   `run_status.run_complete`, and a deterministic logical terminal-event
   identity after one startup confirmation and no later routine intervention;
   publisher success remains non-blocking.

The successful real-task run in item 5 is the revised direction's first useful
proof. Items 1–4 are separate Stage 1 exit assurance; no single successful run
is expected to produce the negative stop outcomes. Before item 5 begins, a
fresh review must record a passing G1/G2 gate disposition on the synthetic and
effective-authority evidence.

### Direction Stage 2 — leave an ordered task set running

Outcome: submit several approved tasks once and let the system complete them in
order, recovering from ordinary interruptions and stopping only for a genuine
owner decision.

#### 1. Prepare and confirm the ordered task set once

- Normalize one supported set of already well-defined, ordered task documents
  into the complete manifest and run policy without inventing intent,
  dependencies, verification authority, permissions, or stop conditions.
- Present the run-wide scope and intended outcomes, effective permissions, task
  order and dependencies, and each task's applicable stop conditions and finite
  correction bounds, including its independent ceiling of 10 authorized
  corrections per task.
- Reject material ambiguity before launch without publishing active authority,
  creating a run, or attempting a notification event.
- Digest-bind the full task set, normalized authority, and presentation, obtain
  one owner confirmation, then submit the proposal for controller revalidation
  and authority publication.

Evidence: a supported ordered task set produces one complete reviewable
presentation and one confirmation-bound publication request. Any task-document,
manifest, policy, permission, or stop-rule change invalidates that confirmation;
pre-launch rejection leaves no run or notification attempt.

#### 2. Recover safely

- On controller restart, identify the selected interrupted task and restore the
  task-set position without launching an actor directly.
- Delegate task-local reconciliation, same-thread continuation, or fresh
  handoff to the Stage 1 recovery authority. Do not add another counter,
  recovery policy, or actor-launch path in Stage 2.

Evidence: controller-restart, selected-task restoration, timeout, missing
result, and handoff cases delegate through the D1 primitive; no case creates a
second recovery authority, overlapping agents, or duplicated work.

#### 3. Advance only after completion readiness

- Only when approved tasks remain, recompute dependency readiness after the
  selected task's local commit is durably established, its
  `task_completion.completion_ready` record is durable, and the controller
  publishes a separate `advance.advance_eligible` transition.
- Select and start only the next approved lifecycle `task.ready` task.
- Never let reviewer acceptance or terminal task `accepted` hide the separate
  completion-readiness, advance-eligibility, and advance transitions.
- Replay after acceptance, commit, completion readiness, or advance without
  duplicate selection, launch, acceptance, commit, or status.
- When the final task completes, reuse D1-06's
  `run.finalizing → run.complete → run_status.run_complete` branch instead of
  publishing an advancement record.

Evidence: a two-task dependency chain completes with exactly one accepted
commit per task and zero manual controller-state fabrication. Commit failure,
missing completion readiness, or stop prevents advancement. Intermediate task
advance emits no notification event; only terminal run completion or
needs-attention does.

#### 4. Preserve an inspectable run

- Keep a concise cumulative status for completed, active, stopped, and
  remaining tasks.
- Derive one logical idempotent notification event when the run completes or
  needs attention and invoke the publisher best effort. Known success or failure
  finishes the orchestrator; ambiguous crash recovery may invoke the same event
  identity again. Leave delivery and retries to the separate notification
  service.
- Preserve enough evidence to continue through a confirmed successor run after
  an owner resolves a stopped decision without rewriting the original
  authority.
- Carry a predecessor task forward as completed only when mutually bound
  evidence contains terminal `task.accepted`, the exact local task
  commit/finalization evidence, and `task_completion.completion_ready`. A
  commit without matching acceptance and completion readiness is not complete;
  stop successor preparation and reconcile the predecessor first instead of
  skipping or rerunning it.
- D2-04/G4 owns stopped task-set successor reconfirmation. Carry every
  predecessor `task_lineage_id`, recovery count, task-wide correction count,
  and stable per-finding correction count for materially the same scope and
  outcome. Renaming or re-proposing cannot reset them. Reject a duplicate task
  with substantially the same scope and outcome; only a separately documented
  task with a distinct, measurable, non-duplicative outcome and scope receives
  a new lineage and counters.

Evidence: each terminal run status has one logical event identity; known success
or failure is recorded when available, ambiguous recovery reuses the same
identity, and no notification outcome blocks completion. A resolved stop
continues only through an explicitly confirmed successor run and carries
forward only tasks whose mutually bound completion triple is durable.

#### Stage 2 exit

Stage 2 is complete when a synthetic dependency chain and an owner-approved
short real task set both start from supported ordered task documents, receive
one confirmation, and finish through the same reviewed path. The synthetic G4
evidence must exercise correction and interruption recovery or a fresh context
handoff. The real G5 task set proves the owner-facing preparation and startup
experience and that multiple approved tasks finish in order through the
reviewed path; it does not require artificial fault injection. There must be no
manual controller commands between ordinary steps after startup. A fresh review
must record a passing G4 gate disposition before the real G5 task set begins.

### Direction Stage 3 — validate, simplify, and close the baseline

Outcome: turn the proven single-machine flow into the small, current operating
surface future work can safely extend.

- Run the owning suites, the complete synthetic flow matrix, every applicable
  effective-authority enforcement or disclosure check, the real single-task
  proof, and the real task-set proof on the release candidate bytes.
- Derive one versioned run summary and one concise human report from existing
  controller artifacts and raw logs. Do not add a database, dashboard, or
  parallel telemetry system.
- Record interventions, false stops, correction and recovery cycles, duplicate
  or unnecessary launches, elapsed time, actor/model/reasoning data, available
  token/context usage, verification reuse/reruns, commit outcomes, and
  logical notification-event identities and known publication outcomes.
- Update `SKILL.md`, the operator guide, architecture map, examples, and evals
  to describe only commands and behavior that passed the gates.
- Retire superseded direction and planning files through a separate link-safe
  documentation migration. Preserve completed results and historical plans as
  opt-in evidence.

Stage 3 is complete when the current reference surface leads an operator from
approved task documents to the runnable reviewed flow in one hop, the real
task-set evidence is recorded, and no current document presents the old Stage
3 MVP plan or original direction as forward authority.

## Evaluation ladder

| Gate | Proof | Blocks |
|---|---|---|
| F0 — inherited foundation | Fresh MVP-2 review plus owning behavioral suites | Any task that depends on the flow/cursor contract |
| G1 — synthetic one-task flow | Correction, fresh review, explicit verification routing (`passed`, exact `authorized_gap`, targeted failure plus gap, `failed`, `timed_out`, and `interrupted` recovery/stop), acceptance, commit, `completion_ready` and terminal status, known-failure and ambiguous same-identity notification replay, and decisive stops | Real one-task pilot |
| G2 — effective execution authority | Every distinct actor and verification boundary matches the owner-confirmed effective envelope; enforced restrictions have behavioral probes, and unenforced fallbacks have durable disclosure and confirmation evidence | Real one-task pilot |
| G3 — real one-task proof | One confirmed real task reaches `task_completion.completion_ready`, `run.complete`, `run_status.run_complete`, and a deterministic logical terminal-event identity without routine intervention; publisher success remains non-blocking | Multi-task advance |
| G4 — synthetic task set | Ordered-set preparation and one-confirmation binding, dependency order, recovery/handoff, completion-ready-gated advance, replay, and stops | Real task-set pilot |
| G5 — real task-set proof | One owner-confirmed supported task set is prepared, presented, and completed in order through the reviewed path | Baseline closure |
| G6 — current-surface closure | Docs, examples, evals, and run summary match proven behavior | Declaring the revised baseline complete |

Schema, syntax, link, and configuration checks may support these gates but do
not prove successful runtime behavior. Every successful gate must supply the
repository/setup, actor behavior, commands or events, and observable outcomes
needed to exercise the claimed path.

## Scope carried from the direction

### Required in this baseline

- already well-defined task documents and ordered task sets;
- one startup confirmation and bounded authority grant;
- one dependable reviewed path;
- separate implementer and reviewer sessions;
- bounded correction and fresh re-review;
- safe interruption recovery and context handoff;
- local commit after acceptance and before task-set advance;
- durable task-completion and terminal run status, plus best-effort logical
  notification events for run complete and needs attention; and
- truthful stops for ambiguity, missing authority, unsafe recovery, repeated
  failure, or untrustworthy readiness.

### Explicitly deferred

- owner-facing workflow-profile choice or a general workflow language;
- automatic root-cause diagnosis of a persistently poor approach and
  architecture-driven replanning, except for preserving the structured history
  required by the post-baseline candidate below;
- remote pushes, publishing, or other remote mutations;
- automatic permission expansion;
- parallel tasks, parallel worktrees, remote workers, or multiple operators;
- tracker integration unless pilot evidence demonstrates a need;
- active notification delivery, delivery retries, and delivery visibility;
- a custom sandbox product when the supported local boundary is sufficient;
- protection from a malicious actor controlling the trusted local machine,
  repository, run directory, or controller source; and
- optimization or assurance machinery unsupported by pilot evidence.

### Post-baseline architectural-diagnosis candidate

This candidate is not part of G1-G6 or baseline closure:

1. Add a fresh diagnostic actor that reads the task, architecture constraints,
   immutable finding/correction history, relevant diffs, and verification
   evidence. In shadow mode it records a structured recommendation—continue,
   restart with another approach, broader task-local refactor, or stop—without
   redirecting the run. Evaluate missed diagnoses and unnecessary-refactor
   false positives on synthetic and real completed histories.
2. Only after advisory evidence is trustworthy, allow the controller to act on
   a recommendation when startup authority explicitly permits the proposed
   task-local replanning. Otherwise stop with the proposal and require a
   confirmed successor run. Any replan invalidates prior checks and review,
   starts a fresh implementation/review path, and consumes a separate finite
   replan limit without extending the correction ceiling.

## Stop and return at the smallest owning level

Stop task briefing or implementation when:

- a task requires weakening independent review, bounded correction, the local
  commit, or the meaning of completed readiness;
- a useful approach requires routine owner prompts after startup;
- plan preparation would need to invent intent, scope, dependencies,
  verification authority, permissions, or stop conditions;
- recovery cannot distinguish a live or ambiguous process from an absent one;
- accepted task work cannot be isolated into a trustworthy local commit
  without incorporating unrelated owner work;
- a required execution boundary cannot represent and launch within the exact
  confirmed effective envelope, or would silently substitute an unenforced
  envelope; or
- configuration, tracker, telemetry, remote, or parallel-execution work starts
  displacing the one reviewed path.

Return a direction delta to the owner only when recovery needs new authority,
wider scope, or another change to owner-controlled behavior. Route an
implementation defect to a bounded technical correction or plan review. Do not
disguise a technical defect as a missing owner decision, or an owner decision
as an implementation detail.

## Document transition

Do not move files as part of approving this plan. Once the successor plan is
accepted, perform one bounded documentation-migration task that:

1. moves `direction.md` and superseded forward plans into `docs/history/`;
2. preserves completed result and task-brief provenance;
3. repairs links from both current and historical documents;
4. updates retrieval evals and current-reference tests; and
5. verifies that current planning and operation no longer load history by
   default.

Until that migration is complete, `direction.md` and
`stage-3-mvp-rebaseline.md` remain at their existing paths for link stability,
but they are non-authoritative for unfinished work.
