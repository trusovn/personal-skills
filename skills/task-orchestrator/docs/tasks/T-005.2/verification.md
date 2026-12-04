# Verification Design: T-005.2 — Validate deferral recording and publish completion

Completion must publish once for the exact accepted candidate and current required
evidence. A coordinator may record an approved bounded issue, but the stored record
must preserve that decision. Only an authorized tracker-only change outside
implementation and check inputs may preserve existing implementation evidence.
Recording failures, relevant drift and uncertain ownership must stop completion
without losing work, acceptance history or the shared correction count.

## Shared setup and evidence boundaries

Use a disposable Git task repository and an external controller run directory.
Prepare human-reviewed fixture brief, verification, scope, configured checks and
policy. Keep owner work present. Use the approved single-task sbx/YOLO assumptions
and frozen model policy. Scripted local actors supply observed session events,
responses and permitted edits; the controller, Git inspection, check execution,
storage and final gate remain real. Keep execution counters outside task inputs.

The accepted [T-005.1 result](../T-005.1/result.md) and
[contract](../T-005.1/controller-contract.md) supply separate acceptance,
dispositions and recovery. Current `test_actor_operations.py` coverage already
exercises acceptance identity, retained-proof tampering, real review-driven code
correction, mixed correction budgets and publication interruption. Git, storage
and fixture coverage has separate owners in the
[architecture map](../../../references/architecture-map.md). Reuse that evidence
where current and extend its setup for completion; do not copy the same matrices
into a second harness. Test names, placement and helpers remain implementation
choices under installed `testing-discipline`.

For V-01 and V-02, produce every owned stage through public operations. For
focused V-03–V-11 guards, upstream records may be controlled fixtures, explicitly
identified as states normally produced by those public stages. They prove only
the final gate's handling of that state. For the AC-05 recording/drift checks
V-03a/b/h, V-05a–i and V-09g, reuse a publicly produced V-02 prefix rather than
seed successful stages. Start each refusal with all other prerequisites valid.
V-01 and V-02 supply successful controls. Before each action,
snapshot task/owner bytes, HEAD, index, visible untracked inputs, ledger state,
version, count, findings/history and admitted records. An invalid request must
leave those values as supplied at the call boundary; diagnostics may be retained.
An actual operational failure may retain its blocker and intervention. Neither
case may publish completion or acquire new write authority.

Use the declared tracker and format, or `docs/known-issues.md` when none is
declared. In recording cases, declare its path in approved scope before admission
unless the case explicitly exercises revision. Provide an existing unrelated
issue/history entry to detect replacement or deletion. Compare the stored issue
with the approved disposition, not with a receipt's success label. The installed
[acceptance policy](../../../../../.agents/skills/task-implementation-flow/task-acceptance-review/SKILL.md#approved-deferrals-and-known-issues)
owns recording authority and required information; its rules do not create a
universal tracker schema. Use supported repository formats, not a format migration.

The implementer supplies execution evidence for V-01–V-12, with stable child-case
IDs, inputs, actions, observations and raw log/record references. Fresh independent
discovery corroborates the two composed journeys, stored-record validation,
tracker/drift interaction, gate revalidation, interruption and replay using its
own executions. It inspects the remaining finite rows and current sibling
regressions against submitted bytes. Independent corroboration is required;
scripted role separation inside the fixture does not replace that review.
Separate acceptance owns the decision. Maintainability and registry stages retain
their assigned gates. The implementer owns focused checks first, then the
orchestrator suite, architecture/contract checks and the aggregate for cross-cutting
implementation. Corrections return to the focused gate before broader checks.
Report baseline failures, skips and unrun checks separately.

This document designs evidence; it reports no implementation test result. Local
scripted roles prove controller wiring and observed local provenance, not real
sbx/provider/model behavior, reviewer tool isolation or semantic review quality.
T-006 owns the separately authorized live proof. No live or expensive check is
authorized here. Document/schema inspection is separate from behavioral proof.

## Test cases

### V-01 — A real correction loop completes once without a tracker or commit

**Situation:** No approved deferral exists and no tracker file is present. The
prepared fixture requires a small concrete behavior, such as
`calculate(2) == 4`, and includes a real executable check for it. Another task is
present to expose unintended advancement.

**Action and expected checkpoints:**

1. Initialize and run public preflight, implementation and candidate inspection.
   The scripted implementer writes defective code. The real required check fails;
   retained command output demonstrates the defect. Completion is blocked.
2. Reserve and execute an authorized correction that changes the code. Count
   increases once. Repeat inspection and checks; the same behavior now passes.
   Fresh independent collection executes its own rerun. Separate acceptance uses
   a distinct observed session and admits a current `accept`.
3. Invoke the public completion operation. ART-007 identifies that accepted
   candidate, decision and required evidence references, with no known issues and
   truthful local limitations. ART-002 reports completion. No tracker is required
   or created. HEAD is unchanged, no commit is made, and the other task is not
   released, selected or launched.
4. Reload and repeat the exact completion request. It returns the retained
   completion without another publication, count change, finding change or task
   advancement. Required history and owner work remain intact.

**Why test this:** A collection pass or an eligibility flag can otherwise be
mistaken for completion, and an always-refusing gate can pass negative tests.

**How to check:** Run the public local lifecycle with real actor processes,
commands, Git and files. Retain observed role sessions, failed/passed output,
execution counters and before/after identities. Read ART-007 and state after a
fresh load. Seeded success cannot establish any checkpoint in this journey.

### V-02 — An approved issue is recorded without changing acceptance

**Situation:** Use a second prepared public journey with an actual failure or a
supported finding, real code correction, repeated checks, fresh collection and
separate acceptance. A remaining bounded defect has concrete trigger, consequence
and evidence, compatible consumers, no required-behavior/proof waiver and no
unresolved material risk. Acceptance approves its unchanged `known_issue`
disposition. The tracker is in scope and is neither an implementation nor a
configured-check input.

**Action and expected checkpoints:**

1. Admit `accept` with the stable issue ID and complete disposition/provenance.
   Acceptance and discovery do not write the tracker. Completion before
   recording is blocked, while the admitted acceptance judgment remains `accept`.
2. The authorized coordinator records the approved issue in the task repository.
   No further human confirmation is required for this unchanged disposition.
   The actual stored record contains the stable project ID; task/review/finding
   provenance; trigger, consequence and evidence; impact and likelihood/exposure;
   affected boundary and consumers; rationale; follow-up owner/action; and
   reassessment conditions. Prior unrelated entries and history survive.
3. Repeat recording of the same approval, then reload. There is one logical
   issue with the same ID and acceptance provenance. History is retained, with
   no duplicate issue or invented approval.
4. Complete through the real gate. It validates the stored record separately,
   preserves eligible implementation evidence, and publishes once with that
   known issue and recording references. Acceptance bytes remain unchanged.
   No commit or next-task action occurs.

**Why test this:** A receipt alone can conceal a missing record; retry can also
duplicate issues or silently broaden the approval.

**How to check:** Use the same real boundaries as V-01. Compare the approved
disposition and source decision with tracker contents and publication references.
Retain pre/post evidence identities and execution counts to prove the permitted
exception did not require invented replacement evidence. The scripted decision
does not prove that a live reviewer would judge the defect correctly.

### V-03 — The stored record, not the recording claim, controls completion

**Situation:** An otherwise eligible accepted candidate has one approved issue.
For each row, reach recording validation with all other proof valid. Invoke
completion after the named condition.

| Case | Stored record or recording condition | Expected result |
|---|---|---|
| V-03a | Receipt claims success but the tracker or approved entry is absent | Block completion; retain `accept` and identify missing recording. |
| V-03b | Actual recording write fails | Block completion; retain the failure/next action and the approval; no partial record is treated as valid. |
| V-03c | Stored entry belongs to another task | Reject the provenance mismatch. |
| V-03d | Stored entry names another review/decision | Reject the approval mismatch. |
| V-03e | Stored entry names another finding | Reject the finding mismatch. |
| V-03f | Retry assigns a different stable ID or duplicates the approved issue | Reject recording as proof for this approval; do not replace retained ID/history. |
| V-03g | Stored record omits required disposition information | Block completion. Exercise each information group listed in V-02 step 2 independently; identify the missing group in evidence. |
| V-03h | Tracker content changes after a previously valid receipt | Revalidate actual bytes and decision binding; changed recording cannot pass on the old receipt. |
| V-03i | Recording replaces acceptance provenance or deletes prior history | Reject it as valid recording; preserve controller-admitted history. |
| V-03j | Entry broadens the approved effect, consumers or deferral rationale | Reject the changed disposition; the coordinator cannot grant broader acceptance. |

**Why test this:** A success flag or correct path does not prove the required
issue was recorded faithfully.

**How to check:** Exercise real tracker reads and stored bytes at the public
completion boundary. Use a controlled filesystem write failure for V-03b, not a
prewritten failed receipt. Retain the valid control from V-02 and compare approval,
state/version/count and task files before/after refusal. Restore fixture bytes
between independent rows; completion must not repair or rewrite acceptance.

### V-04 — Only the declared format and authorized recorder are used

**Situation:** Approved deferral recording is required. Exercise each row with a
valid current approval and otherwise passing prerequisites.

| Case | Input and action | Expected result |
|---|---|---|
| V-04a | No tracker is declared; record in the installed default | Validate `docs/known-issues.md`; do not require a JSON tracker. |
| V-04b | Repository declares a supported different path/format; record there | Validate the declared stored record and history; do not create a second default tracker or migrate its format. |
| V-04c | Coordinator proposes an undeclared or out-of-scope tracker path | Refuse the write/exception; do not widen scope or complete. |
| V-04d | Collector or acceptance actor proposes a tracker write or new deferral authority | It gains no recording/write authority; its assignment remains non-writing. A role claim cannot substitute for coordinator recording and validation. |
| V-04e | Recording claims to waive a required check or unresolved material risk | No waiver or completion authority is created; route the unresolved obligation to its owner. |

**Why test this:** Recording must follow existing repository authority without
becoming a tracker manager or a second acceptance path.

**How to check:** Use real repository-declaration inputs and actual tracker files
for V-04a–c. Inspect reviewer assignment/prompt boundaries and exercise the
controller's handling of unsupported claims for V-04d/e. This proves assigned
authority and gate decisions, not enforced edit isolation under YOLO.

### V-05 — Tracker changes preserve evidence only within the stated exception

**Situation:** Begin after current acceptance. The tracker path is approved and
the disposition is unchanged except in the explicit negative rows. Apply each
change, then request completion against the previously accepted candidate.

| Case | Change or input relationship | Expected result |
|---|---|---|
| V-05a | Only the authorized non-input tracker is first created | Separately validate recording and preserve otherwise current evidence; complete once as in V-02. |
| V-05b | Only an existing authorized non-input tracker is updated | The same bounded exception applies; prior entries/history remain. |
| V-05c | Tracker is an implementation input | Old affected evidence is not current; require fresh affected evidence before completion. |
| V-05d | Tracker is a configured-check input | Old affected check/review evidence is not current; recording alone cannot complete. |
| V-05e | Tracker plus an evaluated code file changes | Refuse completion on the old candidate; tracker handling does not hide code drift. |
| V-05f | Tracker plus configured-check/configuration bytes changes | Require current affected evidence; no completion on the former proof. |
| V-05g | Tracker plus another visible untracked input changes | Reject old-candidate completion. |
| V-05h | Tracker plus index state changes | Reject old-candidate completion, even if worktree code bytes still match. |
| V-05i | Tracker plus HEAD changes | Reject old-candidate completion, even if worktree bytes still match. |
| V-05j | Tracker plus frozen task-input/source-document bytes changes | Reject stale authority/evidence; use the authorized revision route if applicable. |
| V-05k | Tracker plus an out-of-scope task-tree path changes | Reject scope drift; do not absorb it into recording. |
| V-05l | Only tracker bytes change, but the approved disposition is altered | No tracker exception; reject changed recording under V-03j. |
| V-05m | Tracker plus an explicitly evaluated ignored input changes | Reject old-candidate completion. |
| V-05n | Only irrelevant ignored generated output changes | Preserve inherited exclusion behavior; otherwise valid completion remains possible. |

**Why test this:** A broad path exclusion could preserve stale proof for code,
Git state or a tracker that affects the product/check result.

**How to check:** Use actual Git/filesystem changes and real input/check
relationships. For V-05c/d, make the product or command consume the tracker, so
the relationship is exercised rather than merely labeled. For one such row,
produce fresh affected evidence, collection and acceptance through public stages,
then complete with valid recording; this controls for permanent refusal. The
focused rows isolate each dimension; the composed V-02 journey supplies the
positive interaction without a Cartesian product of all drift types.

### V-06 — A new tracker path requires the existing safe revision boundary

**Situation:** A deferral needs a tracker path absent from frozen approved scope.
The applicable input change therefore requires owner-approved revision.

| Case | Action | Expected result |
|---|---|---|
| V-06a | Apply the authorized revision at a safe, non-completed boundary | Change input identity/version; clear readiness and affected candidate/check/collection/acceptance eligibility; retain history and count. Require fresh preflight and affected evidence before completion. |
| V-06b | Attempt retroactive scope widening without approved revision | Refuse unchanged; old evidence cannot be relabeled current. |
| V-06c | Revise while an operation is active or unknown | Refuse unchanged; uncertainty does not permit a new writer. |
| V-06d | Revise with stale expected version | Refuse unchanged under inherited revision semantics. |

**Why test this:** Declaring the recording path must not become an authority or
freshness bypass.

**How to check:** Exercise public revision, status and preflight boundaries with
real frozen files and storage reload. Reuse accepted revision tests for their
existing guards; add the recording-path composition and fresh-proof continuation
for V-06a. The full product loop remains V-01/V-02-owned.

### V-07 — Completion rechecks all required evidence and observed provenance

**Situation:** Obtain an eligible candidate, then invalidate one condition before
calling completion. Do not refresh cached status as a substitute for the final
gate. Each row must reach the named guard with unrelated prerequisites valid.

| Case | Condition at the final gate | Expected result |
|---|---|---|
| V-07a | Required preflight evidence is absent or no longer current | No completion; expose the missing/current-readiness action. |
| V-07b | Required implementation terminal evidence is absent or invalid | No completion; an implementation success label is insufficient. |
| V-07c | Required check evidence is failed | No completion; retain failed product evidence and bounded recovery route. |
| V-07d | Required evidence is stale | No completion on the former candidate/authority. |
| V-07e | Required evidence is blocked | No completion; retain the blocker and precise owner action. |
| V-07f | Required evidence is inconclusive | No completion; unresolved proof remains unresolved. |
| V-07g | Required evidence is missing/not-run or a required stage is omitted | No completion; weaker profile/actor claims cannot remove the stage. |
| V-07h | Collection coverage/rerun is missing or failed | No completion; an ordinary implementer check is not independent collection. |
| V-07i | Collector provenance reuses a product producer or is invented | No completion; validate observed ownership/session records. |
| V-07j | Acceptance is absent or action is `correct`, `missing_evidence` or `blocker` | No completion. Exercise each non-accept action; retain its existing route. |
| V-07k | Acceptance session matches implementation, correction, collection or another prohibited prior session | No completion. Exercise each relationship using the observed record, not only actor claims. |
| V-07l | A required conditional review or its referenced proof is absent/stale | No completion; a claimed receipt cannot remove maintainability/registry duties. |
| V-07m | An unresolved finding, blocker or unfinished required duty remains | No completion; an `accept` label or known issue cannot erase it. |
| V-07n | Run/task/input/policy/flow/candidate identity differs from the current accepted binding | No completion. Vary each identity independently. |

**Why test this:** T-005.1 admission checks alone cannot protect evidence changed
between admission and the completion call.

**How to check:** Invoke the real public gate on controlled invalid upstream
states and compare authoritative snapshots. Where admission already rejects a
state, seed only that negative state and label its evidence limit. Exercise every
applicable required evidence family, not a status string placed on an irrelevant
row. Retain the per-family/status mapping. V-01/V-02 prove genuine successful
production; these rows prove completion cannot bypass inherited requirements.

### V-08 — Replacing retained proof cannot preserve cached eligibility

**Situation:** Current status was eligible. Required artifact paths and superficial
success labels still exist. Change or remove the underlying proof, then invoke
completion without new acceptance.

| Case | Proof changed independently | Expected result |
|---|---|---|
| V-08a | Candidate record or evaluated workspace identity | Refuse stale/mismatched candidate completion. |
| V-08b | Check result, execution record or stdout/stderr log | Refuse invalid retained check evidence. |
| V-08c | Collection report, collector rerun, rerun execution or rerun log | Refuse invalid independent evidence. |
| V-08d | Admitted decision or its referenced required proof | Refuse invalid acceptance; raw actor output cannot replace the admitted decision. |
| V-08e | Required conditional-stage receipt or its evidence bytes | Refuse invalid conditional proof. |
| V-08f | Referenced terminal/observed-role proof | Refuse unestablished terminality/provenance despite a complete result file. |

**Why test this:** Valid filenames, updated success summaries or cached eligibility
can otherwise conceal missing or substituted bytes.

**How to check:** Reuse retained-proof setup and change each named record/log
independently, including missing and replaced bytes. Also exercise a coherent
replacement of proof plus its local receipt/digest without a new admitted
acceptance: the old decision must not bind a new proof set. Read actual bytes
through the completion gate. This tests required validation, not tamper resistance
against an actor able to rewrite every controller-owned authority record.

### V-09 — Live, unknown and contending operations cannot publish completion

**Situation:** A previously accepted candidate exists. Use real process/lock
ownership where the case concerns execution; seeded state is sufficient only for
otherwise unreachable negative ownership combinations.

| Case | Action/starting ownership | Expected result |
|---|---|---|
| V-09a | Complete while a reserved or running actor owns the slot | Refuse completion; do not launch a successor or change count. |
| V-09b | Complete with unknown actor ownership, even with result bytes present | Stop with inspectable uncertainty and next action; no second writer. |
| V-09c | Complete while a required check/rerun is live | No completion while ownership remains active. |
| V-09d | Complete after check/rerun intent with unknown terminality | Preserve unresolved ownership; process absence alone cannot authorize completion or rerun. |
| V-09e | Two controller processes request the same completion concurrently | Existing command locking allows at most one publication; the other request refuses or reuses that exact completion. |
| V-09f | Submit stale-version, wrong-task or mismatched completion references | Refuse unchanged; no record for another candidate/decision is adopted. |
| V-09g | While the coordinator records the allowed tracker, another local process changes evaluated code before the final gate revalidates identity | Reject completion on old proof; recording does not hide concurrent relevant drift. Preserve the concurrent edit and approval history. |

**Why test this:** A completed-looking result or competing controller must not
create a second writer or publish before terminality is established.

**How to check:** Synchronize real local processes at the existing lock/check
boundaries with bounded waits. Inspect publication count, invocations, retained
ownership and state after reload. Exercise reserved/running and the three request
mismatches separately. For V-09g, synchronize actual file edits during recording;
do not substitute a pre-call stale label or claim prevention of arbitrary YOLO
writes after the final observation. This is bounded contention proof of sequential authority,
not a parallel scheduler or enforced reviewer isolation.

### V-10 — Interruption retains exact records or stops with a useful next action

**Situation:** The candidate and approval are current. For recording rows, an
approved issue needs coordinator recording. For publication rows, recording is
already valid if required. Interrupt the real coordinator process at meaningful
durable boundaries, then use a fresh controller process.

| Case | Interruption or retained state | Expected result after replacement |
|---|---|---|
| V-10a | Before a valid tracker entry exists | Preserve approval/work; block completion pending recording. No receipt can invent the missing entry. |
| V-10b | Stored tracker entry is complete, but recording validation/state persistence has not finished | Re-read the exact entry; reconcile once or stop with a precise validation action. Retry retains one ID/provenance/history. |
| V-10c | Before ART-007 publication, after eligibility inspection | No false completed state. Reconcile only with current exact proof, or stop with a precise next action. |
| V-10d | ART-007 is durable but completion state is not persisted | Reconcile that exact record once or stop with its location and next action; never publish another record or erase it. |
| V-10e | Completion state and ART-007 are durable, but response is lost | Exact retry/reload returns retained completion; no second publication or count/finding change. |
| V-10f | Retained publication/recording bytes are partial or conflict with expected candidate/decision | Stop with the conflicting record identified; do not overwrite it, fabricate success or accept a changed candidate. |
| V-10g | Candidate or required proof changes before interrupted completion is reconciled | Do not complete the changed candidate using the old decision. Retain any prior exact record/history and expose drift plus the required next action. |

**Why test this:** The record and state cannot be assumed to become durable
simultaneously. Blind retry can duplicate completion or hide intervening drift.

**How to check:** Use controlled process interruption around actual file
publication/state replacement and inspect disk from a new process. Retain before,
checkpoint and reload snapshots, including corrections, decisions, findings and
owner files. For conservative stops, retry/status must still expose the blocker
and retained exact record, without starting another actor. Exercise a subsequent
exact retry for V-10b/d/e. Do not require automatic recovery, power-loss durability
or a particular internal transaction design.

### V-11 — Exhaustion and missing authority remain durable blockers

**Situation:** Reuse current T-005.1 mixed correction/exhaustion evidence. Initial
implementation is cycle zero; check, review and authorized repair routes share
three correction cycles. Add completion attempts at the decisive boundaries.

| Case | Action/starting state | Expected result |
|---|---|---|
| V-11a | At count three, all required evidence and separate acceptance pass | Completion is permitted; exhaustion is not a required minimum or an unconditional ban on acceptance. |
| V-11b | At count three, a required failure remains; request a fourth correction or completion | Refuse both; preserve partial work, count/history and failure evidence. Persist exhaustion through the existing intervention path. |
| V-11c | Required authority or review capability is unresolved | No completion; persist the precise blocker, evidence and owner/capability action for active-chat relay. |
| V-11d | Reload after intervention, record chat acknowledgement, then retry | Blocker and history survive; acknowledgement alone creates no authority or completion. |

**Why test this:** Publication must not reset the budget, turn failure into a known
issue, or interpret a chat response as an authority grant.

**How to check:** Reuse the accepted shared-budget journey and verify its current
applicability; extend the real final gate, intervention and reload observations.
Check that sibling correction/collection/acceptance behavior still passes focused
regressions. An acknowledgement observation is local data; no external message
send or live provider is needed. These cases do not invent a new repetition rule.

### V-12 — T-006 receives the exact interface and truthful qualification limits

**Situation:** Completion, recording and interruption behavior has local execution
evidence. The successor consumes the consolidated
`../T-005/controller-contract.md` and directly affected current references.

| Case | Action | Expected result |
|---|---|---|
| V-12a | Execute the documented completion/recording commands or callables using V-01/V-02 inputs | Actual entry points, requests, responses and durable state/artifacts agree with the contract; no invented command or eligibility-only alias is presented as completion. |
| V-12b | Compare contract and current references with V-03–V-11 evidence | They describe accepted-decision/recording interfaces, eligibility, tracker exception, replay/interruption, status/next actions and required local proof accurately. |
| V-12c | Validate directly affected schemas with representative produced valid records and focused invalid controls | Declared formats accept actual valid outputs and reject the relevant invalid fields/references. Schema checks supplement, not replace, gate behavior. |
| V-12d | Review proof references and qualification statements | Local logs/results, inherited failures, skips and unrun checks are explicit. No live sbx/provider/model, semantic-review or first useful sbx proof is claimed. |

**Why test this:** T-006 cannot build instructions from future interfaces or infer
live qualification from scripted roles and green structural checks.

**How to check:** Run documented entry points against disposable inputs and
compare actual results/retained bytes. Inspect documentation separately from
behavioral proof; use an actual schema validator with valid/invalid instances
when schemas change. Independent discovery checks current reference consistency;
the registry-updater stage owns synchronization of implemented contracts. Full
coordinator instructions, active-install refresh and the sbx pilot remain outside
this task. No official plan is changed to record these results.

## Coverage summary

| Promise from the brief | AC / invariant | Required cases |
|---|---|---|
| [Faithful coordinator recording, stable IDs/provenance/history and failed-recording stop](brief.md#work-and-acceptance-criteria) | AC-01; P-04 | V-01, V-02, V-03a–j, V-04a–e, V-10a/b |
| [Only the approved non-input tracker exception preserves evidence](brief.md#work-and-acceptance-criteria) | AC-02; INV-001/003 | V-02, V-05a–n, V-06a–d |
| [Exact current scope, evidence, independent roles and separate acceptance at the final gate](brief.md#work-and-acceptance-criteria) | AC-03; INV-001–004/006/008 | V-01, V-02, V-03a–j, V-04c–e, V-05c–m, V-06a–d, V-07a–n, V-08a–f, V-09a–g, V-11b–d |
| [One completion, conservative interruption/reload and durable intervention](brief.md#work-and-acceptance-criteria) | AC-04; INV-002/005–008 | V-01, V-02, V-09a–g, V-10a–g, V-11a–d |
| [Unseeded public loop with/without an issue, correction, recording refusals and exhaustion](brief.md#work-and-acceptance-criteria) | AC-05; P-06; FLOW-001–003 | V-01, V-02, V-03a/b/h, V-05a–i, V-09g, V-11a–d; current T-005.1 shared correction evidence |
| [Actual consolidated interface and truthful local qualification handoff](brief.md#work-and-acceptance-criteria) | AC-06; P-06 | V-12a–d; V-01/V-02 execution references and V-03–V-11 refusal/lifecycle evidence |

## Source and revision

Source brief: skills/task-orchestrator/docs/tasks/T-005.2/brief.md

Source brief revision: 1; SHA-256 `5fc2591745b000f30401d2806c8d9ca846f91171b2b793e7dfcc54f3e53ee8b9`

Verification revision: 1

Authority: derived from the task brief and its cited normative sources, including
the accepted T-005.1 interface and current project-local acceptance policy.

Status: ready
