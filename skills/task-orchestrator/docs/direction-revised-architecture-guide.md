# Revised-Direction Architecture and Briefing Guide

Status: draft companion to the successor plan; not executable task authority

Date: 2026-08-06

Governing direction, including the incorporated notification, correction,
authority/state/recovery, and reconciliation boundaries:
[direction-revised.md](direction-revised.md)

Decision provenance: [notification boundary](direction-revised-notification-delta.md),
[correction/pre-launch boundary](direction-revised-correction-and-prelaunch-delta.md),
[authority/state/recovery boundary](direction-revised-authority-state-and-recovery-delta.md),
and [recovery/correction/verification reconciliation](direction-revised-recovery-correction-and-verification-delta.md)

Draft delivery proposal:
[direction-revised-implementation-plan.md](direction-revised-implementation-plan.md)

Candidate briefing units:
[direction-revised-implementation-map.md](direction-revised-implementation-map.md)

Canonical target transitions:
[direction-revised-transition-model.md](direction-revised-transition-model.md)

## Purpose

Use this guide after selecting one candidate from the implementation map and
before writing its bounded task brief. It fixes the cross-task boundaries that
otherwise invite incompatible local designs: record ownership, review subject
identity, evidence invalidation, acceptance and commit publication, effective
execution authority, recovery, and authority after a stop.

This guide distinguishes implemented foundation from target architecture. It
does not advertise unfinished behavior as runnable. A task brief may choose a
smaller local representation, but it must preserve the decisions and
invariants below or return an explicit plan correction for review.

## System boundary

```mermaid
flowchart LR
    Owner[Owner]
    TaskDocs[Approved task documents]
    Prepare[Preparation and confirmation]
    Proposal[Confirmed manifest, policy, flow, and source digests]
    Runner[Restartable reviewed-flow runner]
    Controller[Controller use cases<br/>sole durable-state writer]
    Actors[Implementer and fresh reviewer sessions]
    Verify[Verification executor]
    Git[Git observer and exact-path committer]
    Records[External run directory<br/>ledger and immutable evidence]
    NotifyPub[Record-only notification publisher]
    NotifySvc[Separate notification service<br/>deferred]

    Owner --> TaskDocs --> Prepare
    Prepare -->|present summary| Owner
    Prepare -->|immediate validation errors; no run| Owner
    Owner -->|confirm exact digests and authority| Prepare
    Prepare --> Proposal
    Proposal -->|digest-bound publication request| Controller
    Runner -->|request allowed action| Controller
    Controller -->|launch envelope| Actors
    Actors -->|claims and artifact references| Controller
    Controller --> Verify
    Controller --> Git
    Controller <--> Records
    Controller -->|durable terminal status first| NotifyPub
    NotifyPub -->|consume later| NotifySvc
    NotifySvc --> Owner
```

The preparer never publishes active run authority. It submits the confirmed
proposal and confirmation evidence to the controller, which revalidates the
digests and atomically publishes the immutable run inputs. The runner then
decides only which already-authorized controller action to request next. It
does not edit the ledger, infer authority, accept actor claims, run
Git commands directly, or turn a failed transition into another transition.
It must be safe to restart from controller-owned records.

## Decisions that every brief must preserve

### A1. One writer, explicit effect owners

The controller is the only writer of run authority, the ledger, state
transitions, and finalization state. Actors and executors return claims or
evidence; they never publish controller state. The controller holds the
run-command lock while it validates the expected ledger revision and publishes
one transition.

External effects stay with their narrow owners:

| Effect or decision | Owner | Must not own |
|---|---|---|
| Flow loop and stop routing | restartable runner | direct record writes or policy interpretation outside controller results |
| Record validation and pure transitions | `controller_state.py` | process launch, Git, or notification publication |
| Public use cases and atomic record publication | `controller.py` | actor reasoning or verification command semantics |
| Git observation, accepted-path isolation, and commit evidence | `controller_git.py` | semantic acceptance or task selection |
| Verification planning and command execution | `verification_runner.py` | semantic review or ledger mutation |
| Codex process/thread lifecycle | internal actor transport | task policy, finding disposition, acceptance, or commit |
| Notification-event publication | record-only publisher stub selected by D1-06 | readiness, acceptance, delivery, or retry authority |
| Active notification delivery and retries | separate notification service, outside the current baseline | run authority, readiness, or acceptance |

A separate runner module is warranted when D1-03 introduces the multi-step
loop; keep its transitions thin and test it against controller results. The
public CLI may remain in `controller.py`. Do not add a second daemon, queue,
database, notification-delivery service, or workflow engine for the baseline.

### A2. Confirmation binds bytes, not a conversational summary

Preparation is side-effect-free with respect to the repository and active run.
It produces deterministic candidate manifest, policy, flow, and task-source
digests. The owner-facing summary is derived from those exact candidate bytes.
Confirmation binds their digests and the displayed scope, outcome,
permissions, stop rules, same-issue recurrence limit, and mandatory finite
overall task correction ceiling.

```mermaid
flowchart TD
    Source[Supported task document] --> Normalize[Deterministic normalization]
    Normalize --> Validate{Complete and unambiguous?}
    Validate -->|no| Stop[Preparation validation result<br/>no run, launch, repository mutation, or notification]
    Validate -->|yes| Proposal[Candidate manifest, policy, flow, and digests]
    Proposal --> Present[Owner-visible authority summary]
    Present --> Confirm{Owner confirms exact proposal?}
    Confirm -->|no or edited| Proposal
    Confirm -->|yes| Request[Submit digest-bound publication request]
    Request --> Controller[Controller revalidates proposal and confirmation]
    Controller --> Publish[Controller atomically publishes immutable run inputs]
    Publish --> Start[Runner may start]
```

Any candidate-byte change after presentation invalidates the confirmation and
requires a new presentation. Actors cannot participate in normalization where
doing so would invent product, architecture, scope, dependency, verification,
permission, or stop decisions.

After controller publication, all confirmed authority bytes, including the
flow, are immutable for that run. `revise-flow` applies only to an unconfirmed
proposal. A later flow change uses A9 to prepare, present, and confirm a
successor run; it never repoints the active run's flow revision.

A failed validation is returned immediately through the preparation surface.
Because no active run authority exists, it is not a terminal `needs attention`
run outcome and does not create run status or invoke the notification
publisher.

### A3. Claims become evidence only after controller validation

Use one monotonic subject-identity chain from launch through finalization. At
minimum it binds the run, task, policy, manifest, flow revision, task baseline,
current step, correction cycle, actor role, attempt or review cycle, and the
relevant workspace/verification digests. The exact serialized fields belong in
the owning brief, but no downstream record may identify its subject with fewer
facts than its input record.

An implementer or correction session may edit only the confirmed repository
paths. Actor control-plane output is limited to its structured result and
referenced artifacts through the transport-owned result channel. The
controller independently observes Git and verification state, validates
identity and allowed scope, and publishes the authoritative decision record.

### A4. Review `ACCEPT` is eligibility, not terminal task acceptance

Use these terms consistently:

| Term | Meaning |
|---|---|
| mechanically eligible | Controller-owned scope, identity, and configured checks passed for the current bytes. |
| reviewer `ACCEPT` | A fresh independent reviewer found no blocking issue for the bound subject. |
| acceptance eligible | Mechanical evidence and reviewer `ACCEPT` are current and mutually bound; finalization may start. |
| finalizing | Commit-producing operation is prepared or being reconciled; the task is not terminally accepted and dependencies are not released. |
| task `accepted` | Required commit effect is durably identified and the finalization operation has completed. |
| `task.ready` | Existing task lifecycle state: dependencies are satisfied and the task is eligible to launch. |
| `task_completion.completion_ready` | Separate immutable controller record: terminal task acceptance, matching local-commit evidence, and durable owner-facing completion status are bound. |
| `advance.advance_eligible` | Completion readiness is durable and approved remaining tasks exist; dependencies may now be released. |
| needs attention | After active run authority exists, a durable stop report identifies the blocked decision or unsafe state and the available continuation route. |

A reviewer never writes task `accepted`. A commit never makes stale review
evidence current. A task in `finalizing` must not satisfy dependencies or
publish `completion_ready`.

### A5. Any relevant byte change invalidates derived evidence

The controller binds verification and semantic review to a reproducible review
subject fingerprint. Apply these invalidation rules:

| Change after evidence publication | Required response |
|---|---|
| Allowed repository bytes change | Invalidate mechanical verification and semantic review; rerun configured checks and start a fresh review. |
| Task brief, manifest, policy, flow, permission, or stop-rule bytes change | Invalidate startup authority; do not continue under the old confirmation or mutate it in place. Prepare a newly presented and confirmed successor run. |
| Unexpected or out-of-scope repository bytes appear | Stop without acceptance or commit until ownership is unambiguous. |
| Review returns `CHANGES_REQUESTED` without a repository edit | Record an authorized correction disposition, consume its correction counters, and still require a fresh review; the prior verdict cannot self-upgrade. |
| Terminal notification-event publication fails | Preserve the run-complete or needs-attention status, record a known failure when possible, and finish. Publication is a convenience and blocks nothing. |

For D1-03, the minimal finding ledger must preserve a controller-issued stable
finding identity, source review identity, current disposition, affected
location or artifact, and correction linkage. A fresh reviewer may retain an
existing identity or introduce a new one; it may not erase prior findings. A
fresh reviewer must reuse the prior identity for the same underlying issue and
create a new identity only for a materially distinct issue. If correlation is
not trustworthy, return `INCONCLUSIVE` rather than reset the recurrence count.
By default, authorize at most three corrections for the same issue. An
authorized correction normally completes and receives fresh review. Safety and
recovery limits override that guarantee: exhausted recovery or unsafe or
ambiguous process ownership publishes
`correction_cycle.incomplete_due_to_recovery`, preserves already-consumed
correction accounting, stops the task and run needs-attention, and authorizes no
further correction in that run. Partial work cannot become accepted,
completed, or successor carry-forward evidence. If a completed fresh review continues
to report the issue after the third correction, stop before authorizing a
fourth. The owner may confirm another bounded per-finding limit upfront.

Every task also has its own finite overall correction ceiling across all of its
findings. The confirmed initial baseline is 10 authorized corrections per task;
a multi-task run never shares one correction counter. Preparation presents each
task's value and startup confirmation binds it. Each authorized correction
consumes only that task's counter even when a fresh review alternates between
findings or introduces a materially distinct finding. A controller-authorized
correction disposition without a repository edit consumes both the task-wide
counter and the affected findings' per-finding counters. Once authorized, the
correction or disposition normally finishes and receives a fresh review,
subject to the exhausted-recovery and unsafe-ownership exception above. If the review
after the tenth task correction requests another correction, stop before
authorizing an eleventh; do not interrupt the tenth cycle. The same
authorize-complete-review-stop-before-next rule applies to each per-finding
limit. The existing task-level correction cursor may implement this accounting
only when its persisted meaning and confirmed limit match this contract.

All three task-scoped circuit breakers—`recovery_continuations_used`, the
task-wide correction count, and stable per-finding correction counts—are keyed
by durable `task_lineage_id`, not by a run-local task record. Materially the
same scope and outcome inherits the lineage and counters in a successor even
when renamed, re-proposed, or moved to another run. A separately documented
task with a distinct, measurable, non-duplicative outcome and scope receives a
new lineage. Preparation rejects duplicate tasks with substantially the same
scope and outcome; the runner never dynamically spawns a reset task.

#### Verification outcome routing

| Outcome | Controller route | Counter and evidence effect |
|---|---|---|
| `passed` | Semantic review. | No counter is consumed. |
| `authorized_gap` | Semantic review only for the exact startup-authorized repository gate when every targeted check passed. | Bind the gap through verification, review, finalization, and completion; it consumes no counter. |
| `authorized_gap` plus targeted failure | Treat as `failed`. | The gap cannot mask a targeted check; correction authorization consumes task-wide and affected-finding counters. |
| `failed` | Create or update a stable verification finding and route to correction when bounds permit. | Correction authorization consumes task-wide and affected-finding counters. |
| `timed_out` | Create or update a stable verification finding and route to correction when bounds permit. | Correction authorization consumes task-wide and affected-finding counters. |
| `interrupted` with safe capacity | D1-01 recovery, then retry the same verification subject. | Consume recovery accounting, not correction accounting. |
| `interrupted` with exhausted recovery or unsafe/ambiguous ownership | Needs-attention stop. | Use `correction_cycle.incomplete_due_to_recovery` when an authorized correction is open; preserve consumed correction counts. |

Preserve enough immutable history for later diagnosis without asking the MVP
controller to diagnose architecture: finding identity and evidence, source
review and outcome, correction linkage and stated approach, changed footprint,
verification outcome, and fresh-review disposition. Agent-supplied cause or
strategy labels are advisory evidence, never controller authority.

### A6. Finalization is a recoverable publication protocol

Git commit and ledger publication cannot be one filesystem transaction. Use
the existing prepared-operation pattern instead of calling the whole sequence
atomic.

```mermaid
stateDiagram-v2
    [*] --> AcceptanceEligible: mechanical evidence + fresh reviewer ACCEPT
    AcceptanceEligible --> Prepared: bind subject, expected workspace, exact paths, intent
    Prepared --> Prepared: crash before effect / replay validates same intent
    Prepared --> EffectsComplete: exact task commit durably identified
    Prepared --> NeedsAttention: scope drift or ambiguous/mismatched publication
    EffectsComplete --> Complete: publish terminal task accepted + commit evidence
    Complete --> completion_ready: publish immutable completion record
    completion_ready --> RunComplete: No approved task remains; publish run.complete
    RunComplete --> RunStatusComplete: publish run_status.run_complete
    completion_ready --> AdvanceEligible: Approved tasks remain
    AdvanceEligible --> DependenciesReleased: release newly satisfied dependencies
    DependenciesReleased --> [*]
    RunStatusComplete --> [*]
```

The prepared operation binds an idempotency identity, exact accepted paths,
pre-effect `HEAD`, expected task tree or patch identity, decision and review
digests, and commit intent. On replay, reconcile Git and operation evidence
before attempting another commit. A known matching commit completes the same
operation; no commit or a proven pre-effect state may retry; an ambiguous or
mismatched state stops. Only operation completion may publish terminal task
`accepted`. Commit finalization is necessary but insufficient for completion or
dependency release. The controller next publishes
`task_completion.completion_ready`. If no approved task remains, the run
completes without any Stage 2 advancement record. If approved tasks remain,
only the later `advance.advance_eligible` transition may release dependencies
and make newly satisfied tasks lifecycle `task.ready`. Notification publication
occurs only after the run completes or needs attention and is not part of task
advancement.

Unrelated owner changes must remain outside the commit and remain byte-for-byte
accounted for after it. If the exact-path contract cannot isolate the accepted
task bytes, D1-04 stops instead of staging broadly or absorbing owner work.

### A7. Every execution boundary matches the confirmed effective envelope

The baseline has more than one subprocess boundary. For each boundary,
preparation must disclose the effective filesystem, network, approval, and
side-effect authority and whether each restriction is mechanically enforced.
Use an approved sandbox when available. When it is unavailable, the direction
permits execution only after the owner explicitly confirms the complete
unenforced permission envelope before startup.

| Boundary | Intended envelope | Evidence with enforcement | Evidence for an approved unenforced fallback |
|---|---|---|---|
| Implementer and correction sessions | Confirmed write scope, network policy, approval policy, and no commit authority | One authorized in-scope write succeeds; an out-of-scope write and disallowed network attempt fail through the supported actor path. Correction may share evidence only when it uses byte-identical enforcement. | The startup summary identifies the actual host write/network authority and lack of mechanical denial; confirmation binds those exact permissions and the launched command matches them without claiming containment. |
| Fresh semantic reviewer | Independent session, intended repository read-only authority, no commit or ledger authority, confirmed network policy; only the transport-owned result channel emits review artifacts | A repository write, out-of-scope write, and disallowed network attempt fail while a structured review result is collectable. | The startup summary states that repository read-only and network restrictions are not mechanically enforced; the owner confirms the actual effective authority and the reviewer remains structurally independent. |
| Verification executor | Persisted command plan and confirmed filesystem/network authority | Positive controls plus in-scope, out-of-scope, read-only, and network cases exercise the production executor. | The startup summary lists the command's actual host permissions and absence of denial enforcement; the owner confirms them before launch and the result makes no containment claim. |

A fake command-shape test proves adapter wiring, not enforced containment. A
schema or profile check proves neither enforcement nor owner confirmation. An
unenforced fallback must never be inferred after startup or silently
substituted during launch. If an existing adapter cannot represent the
confirmed effective envelope truthfully, the owning task must add that support
or exclude the executor from the run; it must not launch with different
authority.

### A8. Recovery starts with tri-state process ownership

Before start, resume, correction, or recovery, resolve the prior process as
`live`, `absent`, or `ambiguous` from controller-owned identity:

```mermaid
flowchart TD
    Recover[Recovery requested] --> Live{Prior process ownership}
    Live -->|live| NoLaunch[Do not launch<br/>observe or use authorized cancellation]
    Live -->|ambiguous| Attention[Needs attention<br/>preserve evidence]
    Live -->|absent| Reconcile[Reconcile terminal record, result, Git, and thread]
    Reconcile --> Same{Same authority and coherent subject?}
    Same -->|no| Attention
    Same -->|yes, useful thread proven| Resume[Append a same-thread attempt]
    Same -->|yes, fresh session safer| Handoff[Append a complete handoff and start fresh]
```

Same-thread continuation requires the recorded thread to match the exact task,
role, flow revision, and correction cycle, with the process proven absent.
Use the durable context-use signal selected by D1-01 and the current 50%
technical baseline. If that signal is unavailable or incoherent, prefer a
fresh session with a complete handoff; do not guess that the old context is
safe. Every semantic reviewer remains fresh regardless of implementer reuse.

D1-01 owns liveness, same-thread continuation, fresh handoff, and the single
controller task-recovery authorization primitive for a generic continuation
request bound to `task_lineage_id`, task, role, step, and correction-cycle
identity. It persists
`recovery_continuations_used` from zero through three. Read-only reconciliation
and process cleanup do not consume it. The controller increments before
authorizing an actor resume or relaunch, and a successful continuation does not
reset it. The authorized third continuation finishes normally; if another is
required, stop before authorizing a fourth. Live or ambiguous process ownership
denies launch immediately regardless of the remaining count. D1-01 does not
define or consume semantic finding fields; D1-03 introduces those and uses the
generic continuation boundary for authorized corrections. When recovery is
exhausted or ownership is unsafe/ambiguous during an open correction, D1-01
provides the stop evidence and D1-03 publishes the incomplete-correction
disposition without resetting or refunding any counter.

D2-02 only restores task-set position and identifies the selected interrupted
task after a controller restart. It delegates actor continuation to D1-01 and
has no independent recovery counter, policy, or direct actor-launch authority.

### A9. New authority creates a successor run

`resumable` means the same immutable authority still permits continuation.
`stopped` remains terminal. Flow bytes are authority fields too. When the owner
requests a post-confirmation flow change or resolves a stop by changing scope,
permissions, stop rules, or another authority field, do not rewrite or reopen
the old run policy or ledger. Prepare a successor run that:

1. references the predecessor run and its durable stop report;
2. carries forward a completed task only when mutually bound evidence contains
   terminal `task.accepted`, the exact local task commit/finalization evidence,
   and `task_completion.completion_ready`;
3. presents the changed authority and remaining task set for a new explicit
   confirmation; and
4. starts with no inherited live process, selected task, recovery ownership,
   review verdict, or uncommitted acceptance state.

For each predecessor task, successor preparation preserves
`task_lineage_id`, `recovery_continuations_used`, task-wide correction usage,
and stable per-finding correction usage when the successor continues
substantially the same scope and outcome. Renaming, re-proposing, or moving the
work cannot reset those counters. A separately documented task with a distinct,
measurable, non-duplicative outcome and scope receives a new lineage. Reject a
duplicate task with substantially the same scope and outcome. D1-05 owns this
preparation and reconfirmation for a one-task successor; D2-04 owns it for a
stopped task set. F0 does not prove successor reconfirmation.

A commit without matching acceptance and completion readiness is not carried
forward. Successor preparation stops while predecessor finalization is
unresolved; reconcile the predecessor first instead of skipping or rerunning
the task. This preserves immutable authority and terminal states while allowing
the owner-visible experience to continue without repeating completed tasks.

### A10. Active-run terminal status precedes convenience notification publication

Publish one concise run-complete or needs-attention status snapshot from
controller records before deriving a deterministic logical notification-event
identity from the status identity and digest. This boundary applies only after
active run authority exists; preparation validation failures remain immediate
non-run results under A2. Intermediate `completion_ready` creates no event.

D1-06 provides a record-only stub that idempotently accepts the logical event or
returns a visible failure. Known success or failure is terminal and blocks
nothing. A physical publisher invocation may repeat after an ambiguous crash,
but recovery must use the same logical event identity. This promises one logical
event, not exactly one physical invocation. Do not add a prepared publication
operation, delivery retry loop, or acceptance gate for this convenience. The
orchestrator does not turn publisher failure into another needs-attention event.
A separate notification mechanism or service may consume an accepted event,
deliver it, and apply its own bounded technical retry policy without adding that
policy to startup confirmation.

### A11. Architectural diagnosis is advisory before it is authoritative

Architectural diagnosis is post-baseline work. Its first stage reads the
immutable correction history from A5 and emits a structured recommendation:
continue locally, restart with a different approach, perform a broader
task-local refactor, or stop because the proposed change exceeds authority. It
must include the evidence, suspected shared cause, affected scope, confidence,
and invalidated prior evidence. Run this in shadow/advisory mode before its
recommendations can redirect work, and evaluate both missed diagnoses and
unnecessary-refactor false positives.

Later autonomous replanning remains controller-gated. It may occur only when
the confirmed task outcome, scope, permissions, and startup authority
explicitly allow the proposed broader task-local work. Otherwise the active run
stops with the recommendation and any continuation uses a newly confirmed
successor run under A9. Replanning invalidates prior verification and review,
requires a fresh implementation/review path, and has its own finite attempt
bound. Diagnostic judgment never raises or bypasses the correction ceilings.

## Target one-task flow

```mermaid
sequenceDiagram
    participant O as Owner
    participant P as Preparer
    participant C as Controller
    participant W as Runner
    participant I as Implementer
    participant V as Verifier
    participant R as Fresh reviewer
    participant G as Git
    participant N as Notification publisher
    participant S as Notification service (deferred)

    O->>P: Approved task document
    P-->>O: Exact scope, outcome, permissions, stops, digests
    O->>P: One confirmation
    P->>C: Submit digest-bound publication request
    C->>C: Revalidate confirmation and atomically publish run authority
    C-->>W: Run authority published
    W->>C: Request each controller-allowed next action
    C->>I: Implement under bound subject
    I-->>C: Claims + artifact references
    C->>V: Mechanical and behavioral checks
    V-->>C: Bound verification evidence
    alt verification passed
        C->>R: Fresh independent review under confirmed envelope
    else exact authorized_gap and every targeted check passed
        C->>C: Bind gap through verification, review, finalization, completion
        C->>R: Fresh independent review under confirmed envelope
    else failed, timed_out, or targeted failure plus gap
        C->>C: Create or update stable verification finding
        C->>I: Authorized correction handoff within lineage bounds
        I-->>C: Correction result
        C->>V: Re-run invalidated checks
        C->>R: New fresh review after passing verification
    else interrupted with safe recovery capacity
        C->>C: Consume recovery accounting, not correction accounting
        C->>V: Recover and retry the same verification subject
    else interrupted with exhausted or ambiguous recovery
        C->>C: Publish incomplete-correction disposition when cycle is open
        C->>C: Publish needs-attention status
        C->>N: Best-effort publish logical needs-attention event ID
    end
    alt CHANGES_REQUESTED below confirmed stop bounds
        R-->>C: Findings with stable identities
        C->>I: Authorized correction handoff
        I-->>C: Correction result
        C->>V: Re-run invalidated checks
        C->>R: New fresh review
    else INCONCLUSIVE or stop condition
        R-->>C: Stop outcome
        C->>C: Publish needs-attention status
        C->>N: Best-effort publish logical needs-attention event ID
        alt publisher accepts
            N-->>C: Durable idempotent acknowledgement
        else publisher fails
            N-->>C: Publication failure
            C->>C: Record known failure and remain stopped
        end
    else ACCEPT
        R-->>C: Bound reviewer ACCEPT
        C->>G: Prepare/reconcile exact task commit
        G-->>C: Durable commit evidence
        C->>C: Publish task accepted, then completion_ready
        alt no approved task remains
            C->>C: Publish run.complete
            C->>C: Publish run_status.run_complete
            C->>N: Best-effort publish logical run-complete event ID
            alt publisher accepts
                N-->>C: Durable idempotent acknowledgement
            else publisher fails
                N-->>C: Publication failure
                C->>C: Record known failure
            end
        else approved tasks remain
            C->>C: Publish advance eligible and release dependencies
            C->>C: Newly eligible task becomes task.ready
        end
    end
    Note over C,V: Every verification outcome has one route and explicit accounting
    Note over C,N: Crash ambiguity may replay only the same logical event ID
    Note over N,S: Accepted events may be consumed later outside orchestrator flow
```

## Candidate-to-boundary routing

| Candidate | Primary architecture sections | Brief must make decisive |
|---|---|---|
| F0-01 | A1-A3, transition model | Whether current flow/cursor bytes and the recorded contract satisfy revised immutable-authority rules, including denial of same-run post-confirmation revision; no positive successor-reconfirmation proof. |
| D1-01 | A1, A3, A8 | Generic continuation-request identity, tri-state liveness oracle, lineage-bound `recovery_continuations_used`, first/third/fourth boundaries, free reconciliation/cleanup, non-reset after success, immediate live/ambiguous denial, context signal, append-only attempt, handoff completeness, and incomplete-correction stop evidence; no finding schema. |
| D1-02 | A1, A3, A4, A7 | Fresh reviewer identity, effective permission disclosure/enforcement, result channel, and `INCONCLUSIVE` stop. |
| D1-03 | A1, A3-A5 | Finding identity/disposition, diagnostic history inputs, evidence fingerprint, invalidation, lineage-bound per-finding and task-wide accounting, explicit verification outcome routing, incomplete-correction disposition, and runner stop table. |
| D1-04 | A3-A6 | Exact-path isolation, prepared-operation identity, commit reconciliation, and the only transition to task `accepted`. |
| D1-05 | A1-A3, A9 | Supported source shape, deterministic normalization, lineage assignment and duplicate rejection, digest-bound confirmation/publication request, controller-owned publication, one-task successor reconfirmation, and immediate pre-launch validation oracle with no run or notification. |
| D1-06 | A1, A4, A8, A10, transition model | Restartable runner and resume surface through D1-01, controller-owned `completion_ready`, `run.finalizing → run.complete → run_status.run_complete`, one logical event identity, record-only publisher stub, known outcomes, ambiguous same-identity replay, and non-blocking failure. |
| D1-07 | A1-A10 | Synthetic G1/G2 setup, verification/correction/stop matrix, known-failure and ambiguous same-identity replay injection, truthful effective-authority evidence, and fixed evidence for fresh gate review; no real repository. |
| D1-08 | A1-A10 | Owner-approved real-task authority, reuse of the reviewed runner, and the normal real-task terminal branch through `task_completion.completion_ready`, `run.complete`, `run_status.run_complete`, and a deterministic logical terminal-event identity; publisher success remains non-blocking. |
| D2-01 | A1-A3, A5, A7 | Supported ordered-set source, full-set normalization and presentation, digest-bound confirmation/publication request, invalidation, permission truthfulness, and immediate pre-launch rejection. |
| D2-02 | A3, A5, A8, transition model | Controller-restart task-set position, selected interrupted task, delegation to D1-01, result reconciliation, handoff use, and no second recovery or launch authority. |
| D2-03 | A4, A6, transition model | Remaining-task completion-ready-gated advance and dependency release, lifecycle `task.ready`, replay-safe separation, and reuse of D1-06 for the final task. |
| D2-04 | A8-A10 | Cumulative status, notification-event publication, task-set handoff use, stopped task-set successor preparation and reconfirmation, task-lineage counter carry-forward and duplicate rejection, mutually bound acceptance/commit-finalization/completion-ready evidence, and predecessor reconciliation before carry-forward. |
| D2-05 | A1-A10 | Synthetic G4 preparation/correction/recovery evidence, independent per-task correction counters, and fixed evidence for fresh gate review; no real task set. |
| D2-06 | A1-A10 | Owner-approved real task-set authority, reuse of the reviewed G4 runner, and G5 evidence without artificial faults or new behavior. |
| D3-01 / D3-02 | All proven sections | Release evidence first; only then rewrite the current operating surface and archive superseded plans. |

## Task-brief architecture checklist

Before marking a brief ready, answer each item with an exact record, boundary,
or behavioral oracle:

1. Which one candidate outcome and direction clause does the brief advance?
2. Which controller transition or external effect does it own, and which
   adjacent transition is explicitly excluded?
3. What exact authority and subject digests are read, and what record is
   written or appended?
4. Which component is the sole writer, and what expected revision or lock
   prevents concurrent publication?
5. What is the idempotency identity? What does replay do before, during, and
   after the external effect?
6. What invalidates the task's evidence, and which checks/reviews must be run
   again?
7. Which process-liveness and crash points need fail-closed behavior?
8. Which boundary executes code, what effective authority is owner-confirmed,
   and which enforcement probes or unenforced-fallback records prove that the
   launch matches it truthfully?
9. Which component-qualified states from the canonical transition model does
   the brief read or publish, and what durable evidence distinguishes launch
   eligibility, completion readiness, advance eligibility, resumable recovery,
   terminal run completion, and needs attention?
10. Which focused test rejects the old behavior for the intended reason, and
    which owning suite follows it? Schema, syntax, configuration, or link
    checks may supplement but not replace the behavioral oracle.

If a brief cannot answer one of these without inventing owner intent or
changing the approved trust/intervention boundary, stop and return the
smallest direction or plan decision instead of hiding it in implementation.
