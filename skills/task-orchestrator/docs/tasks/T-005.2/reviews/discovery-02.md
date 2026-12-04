# Task Review Discovery Report: T-005.2 — completion correction 01

| Field | Value |
|---|---|
| Producing stage | Independent `task-review-discovery`, project-local installed skill |
| Coverage completeness | **partial** — current maintainability and designated registry-stage evidence missing; F-03 demonstrated |
| Discovery iteration | 02, correction-01 discovery |
| Created at | 2026-11-19T14:55:51.707197+00:00 |
| Repository root | `/Users/mtrusov/work/skill-sources/personal-skills` |
| Durable report path | `skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-02.md` |
| Task brief | `skills/task-orchestrator/docs/tasks/T-005.2/brief.md`, revision 1 |
| Verification / context | `skills/task-orchestrator/docs/tasks/T-005.2/verification.md`, revision 1; `skills/task-orchestrator/docs/tasks/T-005.2/preflight.md`, including recorded decision context; parent `T-005/controller-contract.md` |
| Current submission | `implementation.md` plus `correction-01.md`, READY_FOR_REVIEW claim; prior `reviews/discovery-01.md` and `reviews/maintainability-01.md` |

Evidence only: no acceptance verdict, approved deferral or advancement. Applies
only to the identified staged bytes; the report does not review or authenticate
itself. No production bytes were authored in this session. This is independent
discovery, not SELF_CHECK_ONLY. No agent delegation was used.

## 1. Provenance and reviewed identity

HEAD: `8a4bb7748bcf54dfe51bab36b4380b78df4becc8`. SHA-256 of `git diff --cached --binary`:
`3e512d66523a601cd9923d1467740c827949b507a1a89e5c0a6716123fa5a362`. All 31 staged paths match their working-tree bytes;
there are no unstaged tracked changes. Behavioral probes therefore execute the
identified index bytes. The only unrelated untracked files at entry are the
three pre-existing `.DS_Store` files shown below, left untouched.

The task authority is brief r1, AC-01–AC-06 and its cited parent/accepted
T-005.1 contract. Verification r1 requires V-01/V-02 plus 75 finite child rows.
The staged correction retains those requirements and claims to repair F-01/F-02.
The original ledger was reconstructed before probes at
`/tmp/T-005.2-discovery-02-ledger.txt`; all 77 scenario IDs and four conditional/
adversarial rows remain below. Prior passes were navigation, not current proof.

## 2. Findings and prior-finding continuity

### F-03 [suggested P1] Refusal cleanup can delete another coordinator's successful completion

| Field | Evidence |
|---|---|
| Current location | `skills/task-orchestrator/scripts/completion_workflow.py:265`, archival call at 268; unlink at 216 |
| Trigger | Produce the public corrected/accepted no-deferral journey. Process A publishes completion; edit evaluated code at the synchronized after-publication boundary so its revalidation refuses. Pause A immediately before archival, restore the original evaluated code, and invoke the exact request through a fresh controller B. B reconciles retained completion and returns completed. Resume A. |
| Consequence | A archives and unlinks `completion.json` after B has persisted a completed ledger referencing that file. The successful result loses its publication, status/receipt become inconsistent, and subsequent exact retry refuses `Persisted completion.json is missing` instead of recovering. |
| Independent evidence | D3, real local process and actual storage/Git/controller operations. Log shows B: completed / publication true; then A: refused; final ledger: completed / publication false; next retry: refused. Behavioral assertion fails. No authority or successful upstream record was fabricated. |
| Affected AC | AC-03, AC-04, AC-05; V-09e and V-10d/e; V-12b's publication/replay description |
| Broken invariant | All mutation of a completion publication and its ledger binding must share the controller's serialized authority. The outer exception handler runs after RunCommandLock exits, yet performs destructive cleanup on a publication that a new writer can already have reconciled. |
| Credible sibling surface | Refusal after either publication validation or post-ledger validation, concurrent exact retries/replacement coordinators, and other authorized commands entering after lock release share this cleanup window. Drift can involve code, checks, tracker, HEAD/index or retained proof. Only the evaluated-code/reconciliation interleaving is independently demonstrated here. |
| Smallest corrective direction | Keep refusal rollback/archival and publication ownership validation within the same serialized transaction as publication/reconciliation; ensure a refused call cannot remove a record adopted by another authorized transaction. Preserve exact interrupted records and add bounded concurrency regression evidence at the cleanup/retry boundary. No field-specific patch is proposed. |

**F-01, prior suggested P1:** original publication-window drift reproduction now
passes (D2). D1 also passes 32 maintained combinations: four publication/state
boundaries crossed with code/check/task-source/evaluated-ignored/tracker/proof/
index/HEAD drift. These independently observed results support the bounded repair;
F-03 is a distinct correction-introduced cleanup race, not an acceptance disposition
of F-01. Correction owner: implementation owner; evidence owner: this discovery
for current bytes, fresh discovery after further edits; decision owner: separate
acceptance call.

**F-02, prior suggested P2:** original CRLF public reproduction now passes (D2).
D1 passes public recording/retry/completion with CRLF, mixed and lone-CR baselines
at declared Markdown paths, preserving the unrelated prefix; existing managed
entry reconstruction has lower-level representation coverage. D5 additionally
executes the actual undeclared/default tracker path with conservative fresh
input evidence. This is current bounded evidence, no acceptance/deferral decision.
The same correction/evidence/decision owners apply.

## 3. Completeness ledger

Shared setup/oracle: existing ActorOperationsTest fixtures create disposable Git
repositories and external runs. Public preflight, defective implementation, real
failing check, real code correction, repeated checks, fresh observed collector
rerun and separate observed acceptance produce positive prefixes. Focused guards
then mutate one identified record/state with unrelated prerequisites valid and
restore it. Assertions inspect actual file/publication bytes, ledger state/version/
count/history, owner work and Git identities. Controlled negative states prove
refusal only; scripted sessions prove local wiring only. Submitted selector names
C01–C10D/B11 are resolved in implementation.md and discovery-01 section 5.
D1 runs every C selector via `-k completion`; D6 runs B11. Each row below retains
its explicit prior cases and submitted claims but owns a new current result.

| Row ID | AC / invariant and explicit cases | Setup / oracle | Submitted evidence | Independent current probe | Result / reason |
|---|---|---|---|---|---|
| V-01 | AC-03/04/05; no deferral; expected: Correct real failure, publish/replay once; no tracker/commit/dependency release | Public failing/corrected journey | C01 | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-02 | AC-01/02/05; approved issue; expected: Validate actual recording; preserve acceptance/history; complete once | Independent public issue journey, LF tracker | C02 | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-03a | Receipt claims success but the tracker or approved entry is absent; expected: Block completion; retain `accept` and identify missing recording. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-03b | Actual recording write fails; expected: Block completion; retain the failure/next action and the approval; no partial record is treated as valid. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-03c | Stored entry belongs to another task; expected: Reject the provenance mismatch. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-03d | Stored entry names another review/decision; expected: Reject the approval mismatch. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-03e | Stored entry names another finding; expected: Reject the finding mismatch. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-03f | Retry assigns a different stable ID or duplicates the approved issue; expected: Reject recording as proof for this approval; do not replace retained ID/history. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-03g | Stored record omits required disposition information; expected: Block completion. Exercise each information group listed in V-02 step 2 independently; identify the missing group in evidence. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-03h | Tracker content changes after a previously valid receipt; expected: Revalidate actual bytes and decision binding; changed recording cannot pass on the old receipt. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-03i | Recording replaces acceptance provenance or deletes prior history; expected: Reject it as valid recording; preserve controller-admitted history. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-03j | Entry broadens the approved effect, consumers or deferral rationale; expected: Reject the changed disposition; the coordinator cannot grant broader acceptance. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-04a | No tracker is declared; record in the installed default; expected: Validate `docs/known-issues.md`; do not require a JSON tracker. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02, C05N: Default Markdown path; both existing and absent tracker controls. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace; D5 actual default configuration journey | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-04b | Repository declares a supported different path/format; record there; expected: Validate the declared stored record and history; do not create a second default tracker or migrate its format. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C04: Declared nondefault Markdown path succeeds; unsupported format refuses without migration. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-04c | Coordinator proposes an undeclared or out-of-scope tracker path; expected: Refuse the write/exception; do not widen scope or complete. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C04, C06: Out-of-scope recording refuses; only explicit owner-bound revision can add scope. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-04d | Collector or acceptance actor proposes a tracker write or new deferral authority; expected: It gains no recording/write authority; its assignment remains non-writing. A role claim cannot substitute for coordinator recording and validation. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02; existing acceptance unsupported-claim cases: Actual stored reviewer prompts prohibit tracker writes, assignments deny writes; actor result schema admits no recording authority. Assignment boundary only, not enforced YOLO isolation. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-04e | Recording claims to waive a required check or unresolved material risk; expected: No waiver or completion authority is created; route the unresolved obligation to its owner. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D; existing acceptance disposition-policy matrix: Non-accept/unresolved duties refuse final gate; admission rejects required-check/material-risk waivers. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05a | Only the authorized non-input tracker is first created; expected: Separately validate recording and preserve otherwise current evidence; complete once as in V-02. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05N: Public accepted prefix, first tracker creation, CLI recording/retry/completion succeeds once. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05b | Only an existing authorized non-input tracker is updated; expected: The same bounded exception applies; prior entries/history remain. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Public accepted prefix, existing tracker updated additively with one stable ID and exact unrelated history. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05c | Tracker is an implementation input; expected: Old affected evidence is not current; require fresh affected evidence before completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05I: Actual product or configured command reads tracker. Old proof refuses; fresh public affected checks/collection/acceptance recover and complete. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05d | Tracker is a configured-check input; expected: Old affected check/review evidence is not current; recording alone cannot complete. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05I: Actual product or configured command reads tracker. Old proof refuses; fresh public affected checks/collection/acceptance recover and complete. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05e | Tracker plus an evaluated code file changes; expected: Refuse completion on the old candidate; tracker handling does not hide code drift. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05f | Tracker plus configured-check/configuration bytes changes; expected: Require current affected evidence; no completion on the former proof. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05g | Tracker plus another visible untracked input changes; expected: Reject old-candidate completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05h | Tracker plus index state changes; expected: Reject old-candidate completion, even if worktree code bytes still match. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05i | Tracker plus HEAD changes; expected: Reject old-candidate completion, even if worktree bytes still match. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05j | Tracker plus frozen task-input/source-document bytes changes; expected: Reject stale authority/evidence; use the authorized revision route if applicable. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05k | Tracker plus an out-of-scope task-tree path changes; expected: Reject scope drift; do not absorb it into recording. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05l | Only tracker bytes change, but the approved disposition is altered; expected: No tracker exception; reject changed recording under V-03j. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Changed approved field values and broadened disposition refuse stored-record validation. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05m | Tracker plus an explicitly evaluated ignored input changes; expected: Reject old-candidate completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-05n | Only irrelevant ignored generated output changes; expected: Preserve inherited exclusion behavior; otherwise valid completion remains possible. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Irrelevant ignored generated file permits exact completion. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-06a | Apply the authorized revision at a safe, non-completed boundary; expected: Change input identity/version; clear readiness and affected candidate/check/collection/acceptance eligibility; retain history and count. Require fresh preflight and affected evidence before completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C06: Real owner-bound revision adds tracker scope before implementation, invalidates readiness, then fresh public stages record and complete without resetting history/count. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-06b | Attempt retroactive scope widening without approved revision; expected: Refuse unchanged; old evidence cannot be relabeled current. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C04, C06: Direct out-of-scope path check refuses; no recording request can widen frozen scope; positive revision is explicit. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-06c | Revise while an operation is active or unknown; expected: Refuse unchanged; uncertainty does not permit a new writer. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09; inherited input-revision guards: Real live operation prevents revision; existing revision suite covers reserved/unknown ownership. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace; D9 active/completed revision guard | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-06d | Revise with stale expected version; expected: Refuse unchanged under inherited revision semantics. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C06: Stale owner-bound revision refuses byte-for-byte unchanged. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07a | Required preflight evidence is absent or no longer current; expected: No completion; expose the missing/current-readiness action. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07b | Required implementation terminal evidence is absent or invalid; expected: No completion; an implementation success label is insufficient. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07c | Required check evidence is failed; expected: No completion; retain failed product evidence and bounded recovery route. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07d | Required evidence is stale; expected: No completion on the former candidate/authority. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07e | Required evidence is blocked; expected: No completion; retain the blocker and precise owner action. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07f | Required evidence is inconclusive; expected: No completion; unresolved proof remains unresolved. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07g | Required evidence is missing/not-run or a required stage is omitted; expected: No completion; weaker profile/actor claims cannot remove the stage. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07h | Collection coverage/rerun is missing or failed; expected: No completion; an ordinary implementer check is not independent collection. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07, C08; inherited collection coverage/rerun cases: Missing/failed collection evidence and missing/replaced actual rerun/execution/log refuse; existing admission coverage cases retain their evidence limit. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07i | Collector provenance reuses a product producer or is invented; expected: No completion; validate observed ownership/session records. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07C: Coherent changed observed collector receipt/ledger reuses producer session; final gate refuses. Invented observation also refuses. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07j | Acceptance is absent or action is `correct`, `missing_evidence` or `blocker`; expected: No completion. Exercise each non-accept action; retain its existing route. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D: Real separately admitted correct/missing_evidence/blocker decisions cannot complete. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07k | Acceptance session matches implementation, correction, collection or another prohibited prior session; expected: No completion. Exercise each relationship using the observed record, not only actor claims. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07S: Change acceptance observed terminal/ledger/decision coherently to each prior observed actor session; final gate refuses all relationships. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07l | A required conditional review or its referenced proof is absent/stale; expected: No completion; a claimed receipt cannot remove maintainability/registry duties. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07C: Both required conditional-stage receipts and underlying evidence individually missing/replaced refuse. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07m | An unresolved finding, blocker or unfinished required duty remains; expected: No completion; an `accept` label or known issue cannot erase it. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07S, C07D; inherited acceptance policy matrix: Unresolved finding/current-ledger mismatch and unfinished non-accept decisions refuse; missing proof is not a known issue. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-07n | Run/task/input/policy/flow/candidate identity differs from the current accepted binding; expected: No completion. Vary each identity independently. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07, C09: Individually vary run/input/policy/flow/candidate identities and wrong task/request references; no publication or state mutation. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-08a | Candidate record or evaluated workspace identity; expected: Refuse stale/mismatched candidate completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-08b | Check result, execution record or stdout/stderr log; expected: Refuse invalid retained check evidence. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-08c | Collection report, collector rerun, rerun execution or rerun log; expected: Refuse invalid independent evidence. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-08d | Admitted decision or its referenced required proof; expected: Refuse invalid acceptance; raw actor output cannot replace the admitted decision. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-08e | Required conditional-stage receipt or its evidence bytes; expected: Refuse invalid conditional proof. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-08f | Referenced terminal/observed-role proof; expected: Refuse unestablished terminality/provenance despite a complete result file. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-09a | Complete while a reserved or running actor owns the slot; expected: Refuse completion; do not launch a successor or change count. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09: Actual reserved/running actor plus controlled unknown actor state refuse despite result bytes; no successor or correction charge. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-09b | Complete with unknown actor ownership, even with result bytes present; expected: Stop with inspectable uncertainty and next action; no second writer. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09: Actual reserved/running actor plus controlled unknown actor state refuse despite result bytes; no successor or correction charge. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-09c | Complete while a required check/rerun is live; expected: No completion while ownership remains active. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09K: Real required check owns command lock while blocked by external synchronization; controlled unknown verifier with retained result refuses. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-09d | Complete after check/rerun intent with unknown terminality; expected: Preserve unresolved ownership; process absence alone cannot authorize completion or rerun. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09K: Real required check owns command lock while blocked by external synchronization; controlled unknown verifier with retained result refuses. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-09e | Two controller processes request the same completion concurrently; expected: Existing command locking allows at most one publication; the other request refuses or reuses that exact completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09C: Two synchronized controller processes publish at most one exact completion; losing request refuses or reuses it. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace; D3 successful reconciliation followed by refused writer unlink | fail — F-03; ordinary finite control passes, cleanup/retry sibling violates the same retained-completion invariant |
| V-09f | Submit stale-version, wrong-task or mismatched completion references; expected: Refuse unchanged; no record for another candidate/decision is adopted. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09: Stale/boolean version, wrong task/candidate/decision requests preserve ledger and observed workspace. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-09g | While the coordinator records the allowed tracker, another local process changes evaluated code before the final gate revalidates identity; expected: Reject completion on old proof; recording does not hide concurrent relevant drift. Preserve the concurrent edit and approval history. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09C: Real second process changes code while recording is paused after tracker write; replacement final gate refuses and preserves edit/approval. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-10a | Before a valid tracker entry exists; expected: Preserve approval/work; block completion pending recording. No receipt can invent the missing entry. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real recording process before/after atomic tracker write; fresh coordinator rereads exact entry, retries without duplicate ID and completes only after recording. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-10b | Stored tracker entry is complete, but recording validation/state persistence has not finished; expected: Re-read the exact entry; reconcile once or stop with a precise validation action. Retry retains one ID/provenance/history. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real recording process before/after atomic tracker write; fresh coordinator rereads exact entry, retries without duplicate ID and completes only after recording. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-10c | Before ART-007 publication, after eligibility inspection; expected: No false completed state. Reconcile only with current exact proof, or stop with a precise next action. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real completion process before exclusive publication, after durable record, and after ledger replacement; exact reload/retry preserves bytes/version/count/history. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-10d | ART-007 is durable but completion state is not persisted; expected: Reconcile that exact record once or stop with its location and next action; never publish another record or erase it. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real completion process before exclusive publication, after durable record, and after ledger replacement; exact reload/retry preserves bytes/version/count/history. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace; D3 successful reconciliation followed by refused writer unlink | fail — F-03; ordinary finite control passes, cleanup/retry sibling violates the same retained-completion invariant |
| V-10e | Completion state and ART-007 are durable, but response is lost; expected: Exact retry/reload returns retained completion; no second publication or count/finding change. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real completion process before exclusive publication, after durable record, and after ledger replacement; exact reload/retry preserves bytes/version/count/history. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace; D3 successful reconciliation followed by refused writer unlink | fail — F-03; ordinary finite control passes, cleanup/retry sibling violates the same retained-completion invariant |
| V-10f | Retained publication/recording bytes are partial or conflict with expected candidate/decision; expected: Stop with the conflicting record identified; do not overwrite it, fabricate success or accept a changed candidate. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10D, C02: Partial/conflicting publication/recording is retained; drift after durable publication refuses reconciliation; missing persisted publication is not recreated. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-10g | Candidate or required proof changes before interrupted completion is reconciled; expected: Do not complete the changed candidate using the old decision. Retain any prior exact record/history and expose drift plus the required next action. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10D, C02: Partial/conflicting publication/recording is retained; drift after durable publication refuses reconciliation; missing persisted publication is not recreated. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-11a | At count three, all required evidence and separate acceptance pass; expected: Completion is permitted; exhaustion is not a required minimum or an unconditional ban on acceptance. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | B11: Accepted shared-budget public journey: clone exact accepted external run at count three completes; original later real failed check refuses fourth correction and completion. Clone is focused final-gate evidence, not a second independent review. | D6 mixed-budget journey plus D1 non-accept/blocker cases | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-11b | At count three, a required failure remains; request a fourth correction or completion; expected: Refuse both; preserve partial work, count/history and failure evidence. Persist exhaustion through the existing intervention path. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | B11: Accepted shared-budget public journey: clone exact accepted external run at count three completes; original later real failed check refuses fourth correction and completion. Clone is focused final-gate evidence, not a second independent review. | D6 mixed-budget journey plus D1 non-accept/blocker cases | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-11c | Required authority or review capability is unresolved; expected: No completion; persist the precise blocker, evidence and owner/capability action for active-chat relay. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D, B11: Admitted capability blocker and exhaustion retained through intervention/opened/response/reload; acknowledgement does not grant completion authority. | D6 mixed-budget journey plus D1 non-accept/blocker cases | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-11d | Reload after intervention, record chat acknowledgement, then retry; expected: Blocker and history survive; acknowledgement alone creates no authority or completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D, B11: Admitted capability blocker and exhaustion retained through intervention/opened/response/reload; acknowledgement does not grant completion authority. | D6 mixed-budget journey plus D1 non-accept/blocker cases | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-12a | Execute the documented completion/recording commands or callables using V-01/V-02 inputs; expected: Actual entry points, requests, responses and durable state/artifacts agree with the contract; no invented command or eligibility-only alias is presented as completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05N: Execute actual CLI recording/complete/replays; Draft 2020-12 validates produced completion and frozen manifest plus independent invalid controls and runtime invalid declarations. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-12b | Compare contract and current references with V-03–V-11 evidence; expected: They describe accepted-decision/recording interfaces, eligibility, tracker exception, replay/interruption, status/next actions and required local proof accurately. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | Contract/source self-check; C01/C02/C05N/C10: Consolidated commands match executable entry points and retained records. Local-only qualification, inherited failure and skips explicit; independent reference corroboration remains with discovery. | D1: matching completion selector(s) from submitted map; current fixture/oracle static trace; D3 successful reconciliation followed by refused writer unlink | fail — F-03; ordinary finite control passes, cleanup/retry sibling violates the same retained-completion invariant |
| V-12c | Validate directly affected schemas with representative produced valid records and focused invalid controls; expected: Declared formats accept actual valid outputs and reject the relevant invalid fields/references. Schema checks supplement, not replace, gate behavior. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05N: Execute actual CLI recording/complete/replays; Draft 2020-12 validates produced completion and frozen manifest plus independent invalid controls and runtime invalid declarations. | D1 C05N: Draft202012Validator accepts actual produced completion and manifest, rejects bad digest/path/count/null issues/empty recording and mistyped tracker declaration; runtime rejects invalid declarations | pass — stated finite case executed on current bytes; no claim about untested siblings |
| V-12d | Review proof references and qualification statements; expected: Local logs/results, inherited failures, skips and unrun checks are explicit. No live sbx/provider/model, semantic-review or first useful sbx proof is claimed. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | Contract/source self-check; C01/C02/C05N/C10: Consolidated commands match executable entry points and retained records. Local-only qualification, inherited failure and skips explicit; independent reference corroboration remains with discovery. | Static trace of current implementation/correction/parent contract: local-only limitations, inherited failure and skips explicit; D1/D2/D4/D5 exercise cited local boundaries | pass — stated finite case executed on current bytes; no claim about untested siblings |
| DISC-PUB | AC-02/03/04/05; publication-window drift; Drift before publication must not terminally complete old proof | Valid public issue journey; real process paused at publication; real code edit | correction-01.md F-01 repair and maintained regression | D2 original reviewer regression and D1 four-boundary/eight-drift matrix | pass — original F-01 trigger now refuses, restores non-completed state and archives new bytes; F-03 is separate |
| DISC-CRLF | AC-01/05/06; supported Markdown representation; Unchanged unrelated CRLF content survives additive recording | CRLF committed before initialization; public issue journey | correction-01.md F-02 repair and maintained regression | D2 original CRLF reproduction; D1 maintained representation controls; D5 default path | pass — F-02 original trigger now records/replays/completes with preserved unrelated bytes |
| STAGE-MAINT | Required conditional maintainability duty; Current reviewer-owned B/R comparison, rationales and native scope | Retained original baselines/comparisons and numbered report | maintainability-01.md; correction says fresh review remains outstanding | D10 current index comparison: four changed Python files and architecture-map prose differ from numbered review; current D7 native architecture passes | blocked — old independent review does not cover corrected assets; fresh maintainability owner must supply current B/R comparison and rationale/native coverage |
| STAGE-REG | Required delivered-contract synchronization; Designated updater reconciles current delivered interfaces and supplies stage evidence | Durable completion/status/tracker contracts changed | staged registry/index/README references; correction says updater remains outstanding | Current package/report inventory and correction-01.md; D8 registry validator passes structure only | blocked — missing designated updater producer/stage submission; current staged registry bytes are not stage evidence |
| DISC-ARCHIVE | AC-03/04/05; serial authority across failure cleanup and successful retry | D3: public accepted prefix, synchronize publication and archival, restore code before exact reconciliation; successful receipt must retain its publication | No submitted contention case covers refusal archival | D3; full source below | fail — F-03 |

## 4. Adversarial and process evidence

D1 covers distinct code/config/untracked/evaluated-ignored/HEAD/index/task-source
and tracker drift, input tracker positive recovery, per-family evidence statuses,
role/session collisions, missing/replaced receipts and conditional proofs, and
coherently rewritten check/log/execution digests against the old acceptance.
Boolean expected_version is rejected. Schema valid/invalid controls are executable
Draft 2020-12 evidence, not schema-text inspection.

D4 kills actual controller processes at before/after publication, after state,
and before/after tracker recording. Fresh controllers retry and replay actual
retained records. Every boundary explicitly confirms controller and actor process
group disappearance and stdout/stderr release. D2 and D3 also assert group absence
and closed pipes. D1 process tests communicate/reap their subprocesses and fixture
cleanup removes disposable state; final `ps -eo pid,ppid,pgid,args` inspection found
no remaining codex_worker or disposable fixture processes. No network, provider,
real sbx, or unapproved expensive/live probes ran.

## 5. Exact command and raw evidence records

All commands ran from the repository root with existing `.venv`; logs and probe
sources remain in /tmp. No installation or dependency modification. D1/D2 and
independent D4/D5/D6 ran in separate disposable fixtures; no shared mutable task
state. D3 pauses real effects, delegates original publication/archival/gate logic,
and supplies bounded waits; it does not mock the decisive validation.

| ID | Exact command | Result / evidence / cleanup |
|---|---|---|
| D1 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k completion -v > /tmp/T-005.2-discovery-02-targeted.log 2>&1` | PASS, 21 tests, 49.194s, no skips. Includes one inherited acceptance-without-completion case plus all 20 completion cases. Real disposable actors/checks/Git/CLI and validator instances. |
| D2 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python /tmp/T-005.2-discovery-01-regressions.py Regressions > /tmp/T-005.2-discovery-02-prior-regressions.log 2>&1` | PASS, two original reviewer regressions, 1.586s. Source retained unchanged and reproduced in discovery-01. Process/group/pipes cleanup assertion passes. |
| D3 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python /tmp/T-005.2-discovery-02-archive-race.py Race > /tmp/T-005.2-discovery-02-archive-race.log 2>&1` | FAIL, one behavioral assertion, 0.833s; F-03. Exact successful B receipt loses its publication after A resumes. Process/group/pipes cleanup passes. Full source below. |
| D4 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python /tmp/T-005.2-discovery-01-lifecycle.py > /tmp/T-005.2-discovery-02-lifecycle.log 2>&1` | PASS, five process-interruption boundaries and real next occurrences; groups absent, pipes released. Source retained unchanged and reproduced in discovery-01. |
| D5 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python /tmp/T-005.2-discovery-01-default.py > /tmp/T-005.2-discovery-02-default.log 2>&1` | PASS, undeclared default tracker, actual required fresh check/collection/acceptance then completion. Source retained unchanged in discovery-01. |
| D6 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k test_acceptance_v09_mixed_budget_revision_and_eligibility_at_limit -v > /tmp/T-005.2-discovery-02-budget.log 2>&1` | PASS, one mixed-budget/exhaustion test, 1.631s; accepted exact run clone at limit is focused final-gate evidence, later genuine failure refuses completion and fourth correction. |
| D7 | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p test_architecture.py > /tmp/T-005.2-discovery-02-architecture.log 2>&1` | PASS, five tests, 0.157s. Canonical whole-repository declared dependency policy, not functional qualification or missing maintainability replacement. |
| D8 | `python3 tools/check_contracts.py --root . > /tmp/T-005.2-discovery-02-contracts.log 2>&1` | PASS, eight subsystems / 49 references; structural check, not designated registry-stage synchronization. |
| D9 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_controller.py -k test_active_and_completed_tasks_refuse_revision -v > /tmp/T-005.2-discovery-02-revision.log 2>&1` | PASS, one test, 0.053s; active/unknown/completed revision boundaries preserve authority. |
| D10 | Retained baseline/measurement source-hash and current-index comparison, source below; `/tmp/T-005.2-discovery-02-maintainability-binding.log` | Original B source hashes match HEAD; prior R is complete/full-profile with empty errors but four Python source hashes differ from current index. No fresh measurement/review claimed. |
| D11 | `git diff --cached --check` | PASS, whitespace only. |

D10 reproducible command:

```sh
python3 - <<'PYCODE'
import json,hashlib,base64,subprocess
from pathlib import Path
for stem in ('T-005.2-baseline-01','T-005.2-architecture-baseline-01','T-005.2-reviewer-01','T-005.2-reviewer-architecture-01'):
 d=json.loads((Path('.quality/reports')/(stem+'.json')).read_text());mismatch=[]
 for p,f in d['files'].items():
  raw=base64.b64decode(f['source_base64']);assert hashlib.sha256(raw).hexdigest()==f['sha256'],p
  if 'baseline' in stem:assert subprocess.check_output(['git','show','HEAD:'+p])==raw,p
  elif hashlib.sha256(subprocess.check_output(['git','show',':'+p])).hexdigest()!=f['sha256']:mismatch.append(p)
 print(stem,'measurement_status=',d['measurement_status'],'errors=',d['errors'],'full_profile=',d['full_profile'],'files=',len(d['files']),'current-index mismatches=',mismatch)
PYCODE
```

## 6. Aggregate-gate record

| Field | Value |
|---|---|
| Exact gate | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python tools/verify.py` |
| Status | **not run** |
| Owner/stage | This independent correction discovery |
| Reason | Decisive targeted failure F-03. No aggregate is justified merely to repeat the submitted result. D7 is the separately mandated architecture check; D8 is registry structure. |
| Current evidence | D1/D2/D4–D11 clean within their limits; D3 fails; STAGE-MAINT/STAGE-REG remain blocked. No aggregate result copied as current proof. |

Submitted final correction aggregate remains FAILED: seven checks / one failed;
652 tests, 599 passed, 52 skipped, one inherited broken documentation-link failure
in `test_retrieval_surface.RetrievalSurfaceTest.test_current_markdown_links_resolve`.
`docs/code-organization-cleanup-plan.md` references missing
`code-organization-cleanup-task-map.json` within the skill package. Raw submitted
log: `/tmp/T-005.2-correction-01-aggregate-final.log`. Skips: 20 host-specific
sandbox-exec containment and 32 optional analyzer cases. These are implementer
claims/limits, not rerun independent gate evidence. Documentation/foundation owner
retains correction duty; no official plan was edited or requirement waived here.

## 7. Scope, baseline comparison and conditional review gaps

The staged source/schema/test/reference changes match the task's completion/
recording contract; affected root architecture declarations, README and registry
synchronization are supporting changes. The previous reports are submission/
continuation evidence, not reviewed production or authenticated reports. Only the
new report is written in the repository. Existing user state, index, plans,
tracker, installed skills and reviewed source/tests remain untouched.

Installer inspected: orchestrator is absent from DEVELOPMENT_SKILL_SOURCES and
no shared profile runtime dependency changes; no profile refresh is implied.

STAGE-MAINT: numbered maintainability-01 compares original B to the earlier
submission and contains RA-01–RA-22 dispositions. Original B and supplemental
architecture B remain retained and match HEAD; prior R inventories have
measurement_status complete, errors empty and full_profile true. Current bytes
differ in acceptance_workflow.py, completion_workflow.py, issue_recording.py and
test_actor_operations.py; the recorded architecture-map blob also differs.
Consequently the old result and rationales do not close affected corrected duties
(including substantial tests/harness changes). Implementation correction metrics
and rationales are producer evidence, not a fresh reviewer-owned R. Next evidence
owner is fresh maintainability review against original B, with updated rationale
dispositions/native references. D7 establishes current declared native policy only.
No general maintainability review was repeated here and no prior blocker waived.

STAGE-REG: registry/index are staged and pass D8, but correction-01 explicitly
retains the designated updater as outstanding; no producer/stage submission exists
in the current task package. The registry owner must reconcile delivered contracts
after affected maintainability duties. Structural validation does not perform
that review.

Exact identities for every reviewed index path follow. The working Git blob for
each path equals its index blob; SHA-256 independently binds its actual bytes.

| Path | Index and worktree Git blob | SHA-256 |
|---|---|---|
| README.md | `9627d7033a8b6c0aa81d7fb787124a8a900ff03d` | `f0d801d51a802318fc80914bc04454016dd4c6d7ead1e96d91cfe03167315a29` |
| docs/contracts/index.json | `ca5463cae8f2efbbed05eb80adefea8d08e0271e` | `50962bfe745bcf9c954c865da43541591a9fd87c013e8245e776b86ed9f3ebe8` |
| docs/contracts/task-orchestrator.json | `bf7aa31a99eace439ac4d22092251055e9aebe4e` | `1a51d37d3db51bf016a59bce7dfcb0dd8db94611ac2bee44eae5fac19241f092` |
| skills/task-orchestrator/SKILL.md | `03d96b9635fb08d061b670f0a115ddbbd534a9e3` | `60149a503482172a2973bc9e8860411ed2b91c0250bc48d6edeb39ed7be2d510` |
| skills/task-orchestrator/assets/completion.schema.json | `0debb3d9c181b5fbf1d8a25e5b45e34b67efb744` | `8e253f0e579536e37360362933f1a318087ffa321a1d963938e36e5ff6649245` |
| skills/task-orchestrator/assets/task-manifest.schema.json | `f797a15d6b0e11c2d863e9842ed98e858240ff93` | `786ad785e6c9750b7f74cedc8374df0cf795721b74d402a5f0284833fdc3661d` |
| skills/task-orchestrator/docs/tasks/T-005.2/correction-01.md | `96b7414864743b1f19859263c37db63081427ee7` | `131b5fcb18b1a0bb001ce1167f7b6031a67ee3ae897c69a4206de5e9a6f0521d` |
| skills/task-orchestrator/docs/tasks/T-005.2/implementation.md | `b7b81fa07106ed654671f212b691250ac0d14d44` | `e2e59d68535dbf7384e2cd6fc9efe428e249f29bf44cf02408120f7d54cc9481` |
| skills/task-orchestrator/docs/tasks/T-005.2/preflight.md | `f047929acf9bc103baecf774a2ff84a17281718e` | `20dfbc6b9e014e27daa8d51a22c42de24406e50fb244ea578edc802a4410fed5` |
| skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-01.md | `4bbdc0ae9a1de3091ea1c8255832ea06a57abf0c` | `493c160a1d7951f0a0a7c318d4e6ed27ec5c8e9481c797e95ab986a93acb320a` |
| skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-01.md | `e6b8c65a0623e100414bafe6f9b8c34fa56c876d` | `6ccf757941a7114da571de892beded56a028406c1b5bbd119634478e68f5cc4e` |
| skills/task-orchestrator/docs/tasks/T-005.2/verification.md | `dd062b1cd7025272f2064869fe67fffc8ff29b5c` | `f43c3a2920469c9ead6f88c5bc7e2a11ba9a0da363a7d16ad96c3f24273ece50` |
| skills/task-orchestrator/docs/tasks/T-005/controller-contract.md | `ff90ccd492af77ff1606b522b49ec102d7013314` | `67b0c7a50ddc17f1df62a91df88ed19a3aa4d21fef57aa6f6ba48ae532550447` |
| skills/task-orchestrator/references/architecture-map.md | `f0249cbe6605f0f887830121844d1e45bbeb63c6` | `7477d455b00c70717dcd3f914e6c8a81ebe4b017212083178ad919b962e1077f` |
| skills/task-orchestrator/references/index.md | `7d047f40427a1fd6098bf85674fe240b8b4e7e39` | `98041d6b5d64012706e03c337afa76f2547b4260e3ca2925805d5035ee0e9a75` |
| skills/task-orchestrator/references/operator-guide.md | `ceeb88db82cec65da2ccaee75a329818116067ce` | `dde009a938f44d2f1f13374a4dc37ca8d51883271216087f35ab812d411925eb` |
| skills/task-orchestrator/scripts/acceptance_workflow.py | `985a4f74f098a522cce8cf2bd088584e79cac81b` | `1cceff257482a66550eaa5d1fc2b9f03d021417fa5c5e19c6844617d668c90e4` |
| skills/task-orchestrator/scripts/actor_lifecycle.py | `2c90b8168721439bdaff4eef65a025e09a2e6665` | `ce5feebcee45acb84531f2c94ef59471873f142e9fb462cfa60a97720ce49c4f` |
| skills/task-orchestrator/scripts/candidate_checks.py | `ca10ce6a26247a150d4df809d002c34161167310` | `65e05a8580312dd0ce99df91bfe8814de094a14697ccc10cad15060c01fa2dc0` |
| skills/task-orchestrator/scripts/completion_workflow.py | `c1df1b809a85f6133f1a988bb41d83303577e90d` | `463ba9fe108c657fb8452f619831eade7b08499eef1d44743b141aa4f2da430e` |
| skills/task-orchestrator/scripts/controller.py | `2adcd5e0a19de306dfd03568316711a0a13570a3` | `c2f98b9a6999598ee91345c8deb8d057e07033a8247851eb7e4f88807c74f6be` |
| skills/task-orchestrator/scripts/input_revision.py | `bc57253b7aa22edaf65b29279c75127a7201bae5` | `1b04919f336bc712841680df41b2aa51aa4dfed69516a1b986d3bc77901b5b31` |
| skills/task-orchestrator/scripts/issue_recording.py | `55942d2e67ca021fd7ad94b9ee4dd9edbcb6862b` | `b8169567d100cd7c2851a74cd942e38debf10b02ed0bb6cbb7d869b8933b1232` |
| skills/task-orchestrator/scripts/ledger.py | `b0877ad9a370b770e78c2e9d653d4ca26583040c` | `d5c1ee1e357b76827c9ff813df462bd1733435acfca893cd7b886c94f592bc63` |
| skills/task-orchestrator/scripts/operation_scheduling.py | `4ff620b6d90b0bf37502fb7f7737326318b5dce4` | `cb95b56077f0162fb433b1c66e0718fd4b3819168ee84560db725bd64ec7b8fd` |
| skills/task-orchestrator/scripts/review_collection.py | `cfca07e7ed3020428f39652a54d9362570160ac6` | `163a6ddd903f42e3b547d450dd820c1275f40838f3feebeec3584887c5db6bdf` |
| skills/task-orchestrator/scripts/run_authority.py | `6061d6bcf9a48522d87fbb7cdcb2ae666d2d10dc` | `840bb5c925d9a2555d146e944487433e8f173bd43b2c4caef6abbd15dacf3154` |
| skills/task-orchestrator/scripts/task_manifest.py | `a70c867d5a9f0c6f8a7ec501d7c8ef96d18c7ea7` | `8232e50eada5d8107f699d4fe887fc195019ea9e118e1896ecfd03f87bfd69b8` |
| skills/task-orchestrator/tests/test_actor_operations.py | `56b3f52afd15cc29fda56d73e244adf8f5855900` | `fb4da68999c92abecfea18cbf572849f4979530cbeb5f7ad8df6fcc84fe64cf7` |
| skills/task-orchestrator/tests/test_controller_state.py | `13f7f698eedf1845bc8de95162d113e3f79f45aa` | `a7186afe00164367c29a5041b89cc2f176831e9d926d4e5e95b1ea387164dde7` |
| tests/test_architecture.py | `dfd9aef3ed93878f2d5f72240a821e8055e0c068` | `3341fd63f76b95925b9fbe7f890fe0b6ea191aef5f6eba864c8a175bd3584c26` |

Exact reviewed status immediately before report creation:

```text
M  README.md
M  docs/contracts/index.json
M  docs/contracts/task-orchestrator.json
M  skills/task-orchestrator/SKILL.md
A  skills/task-orchestrator/assets/completion.schema.json
M  skills/task-orchestrator/assets/task-manifest.schema.json
A  skills/task-orchestrator/docs/tasks/T-005.2/correction-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/implementation.md
A  skills/task-orchestrator/docs/tasks/T-005.2/preflight.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/verification.md
A  skills/task-orchestrator/docs/tasks/T-005/controller-contract.md
M  skills/task-orchestrator/references/architecture-map.md
M  skills/task-orchestrator/references/index.md
M  skills/task-orchestrator/references/operator-guide.md
M  skills/task-orchestrator/scripts/acceptance_workflow.py
M  skills/task-orchestrator/scripts/actor_lifecycle.py
M  skills/task-orchestrator/scripts/candidate_checks.py
A  skills/task-orchestrator/scripts/completion_workflow.py
M  skills/task-orchestrator/scripts/controller.py
M  skills/task-orchestrator/scripts/input_revision.py
A  skills/task-orchestrator/scripts/issue_recording.py
M  skills/task-orchestrator/scripts/ledger.py
M  skills/task-orchestrator/scripts/operation_scheduling.py
M  skills/task-orchestrator/scripts/review_collection.py
M  skills/task-orchestrator/scripts/run_authority.py
M  skills/task-orchestrator/scripts/task_manifest.py
M  skills/task-orchestrator/tests/test_actor_operations.py
M  skills/task-orchestrator/tests/test_controller_state.py
M  tests/test_architecture.py
?? .DS_Store
?? docs/.DS_Store
?? skills/.DS_Store
```

Exact post-write status (verified by the writer immediately after creation):

```text
M  README.md
M  docs/contracts/index.json
M  docs/contracts/task-orchestrator.json
M  skills/task-orchestrator/SKILL.md
A  skills/task-orchestrator/assets/completion.schema.json
M  skills/task-orchestrator/assets/task-manifest.schema.json
A  skills/task-orchestrator/docs/tasks/T-005.2/correction-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/implementation.md
A  skills/task-orchestrator/docs/tasks/T-005.2/preflight.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/verification.md
A  skills/task-orchestrator/docs/tasks/T-005/controller-contract.md
M  skills/task-orchestrator/references/architecture-map.md
M  skills/task-orchestrator/references/index.md
M  skills/task-orchestrator/references/operator-guide.md
M  skills/task-orchestrator/scripts/acceptance_workflow.py
M  skills/task-orchestrator/scripts/actor_lifecycle.py
M  skills/task-orchestrator/scripts/candidate_checks.py
A  skills/task-orchestrator/scripts/completion_workflow.py
M  skills/task-orchestrator/scripts/controller.py
M  skills/task-orchestrator/scripts/input_revision.py
A  skills/task-orchestrator/scripts/issue_recording.py
M  skills/task-orchestrator/scripts/ledger.py
M  skills/task-orchestrator/scripts/operation_scheduling.py
M  skills/task-orchestrator/scripts/review_collection.py
M  skills/task-orchestrator/scripts/run_authority.py
M  skills/task-orchestrator/scripts/task_manifest.py
M  skills/task-orchestrator/tests/test_actor_operations.py
M  skills/task-orchestrator/tests/test_controller_state.py
M  tests/test_architecture.py
?? .DS_Store
?? docs/.DS_Store
?? skills/.DS_Store
?? skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-02.md
```

Only the new report entry differs. The report itself is excluded from reviewed bytes.

## 8. Questions, unchecked work and residual limits

- STAGE-MAINT is blocked on fresh reviewer-owned corrected-byte evidence;
  correction owner = implementation owner, evidence owner = maintainability
  reviewer, disposition authority = separate acceptance/owner.
- STAGE-REG is blocked on missing designated-stage submission; correction/evidence
  owner = registry updater, disposition authority = separate acceptance/owner.
- F-03 is a demonstrated behavioral failure, not residual risk. Correction owner
  = implementation owner; next evidence owner = fresh independent discovery;
  acceptance/deferral authority remains separate.
- Inherited native documentation failure remains with documentation/foundation
  owner. Gate execution owner reruns only after clean targeted evidence and
  justified reconciliation; no approved deferral is recorded.
- Live sbx/provider/model identity, semantic reviewer judgment, enforced reviewer
  tool isolation and power-loss durability remain unqualified under T-006 scope.
  Local scripted evidence does not establish them.

No finite required scenario was omitted. Partial refers to missing conditional
review-stage evidence, with failed behavior explicitly retained. No user decision
or permission is needed to reproduce the local defect; no further action or
acceptance decision is performed by this report.

## 9. Coverage completeness and next route

Coverage is **partial**. All 77 supplied scenario IDs, prior DISC-PUB/DISC-CRLF,
STAGE-MAINT/STAGE-REG and new DISC-ARCHIVE have current dispositions. No remaining
safely selected targeted probe is pending; F-03 suppresses the aggregate.

Next route: implementation owner corrects F-03 → affected required architecture/
maintainability review against original B → designated registry updater → fresh
independent discovery reruns reviewer regressions and completes blocked evidence,
then owns one justified aggregate after clean targeted results → separate
acceptance decision. The inherited documentation/native failure retains its
separate owner. Naming this route executes none of those stages.

The eventual acceptance call must receive brief r1, verification r1, preflight
including decision context, accepted dependency contracts, current scoped staged
diff/identities, correction submission, this report and discovery-01, numbered
maintainability and registry evidence, all blocked rows, exact reviewer sources/
commands/logs below, and the inherited native failure/skip record.

## 10. Discovery continuation

```text
Discovery continuation:
- Iteration / current byte identity: correction discovery 02; HEAD 8a4bb7748bcf54dfe51bab36b4380b78df4becc8; staged binary diff SHA-256 3e512d66523a601cd9923d1467740c827949b507a1a89e5c0a6716123fa5a362.
- Coverage rows: V-01=pass; V-02=pass; V-03a=pass; V-03b=pass; V-03c=pass; V-03d=pass; V-03e=pass; V-03f=pass; V-03g=pass; V-03h=pass; V-03i=pass; V-03j=pass; V-04a=pass; V-04b=pass; V-04c=pass; V-04d=pass; V-04e=pass; V-05a=pass; V-05b=pass; V-05c=pass; V-05d=pass; V-05e=pass; V-05f=pass; V-05g=pass; V-05h=pass; V-05i=pass; V-05j=pass; V-05k=pass; V-05l=pass; V-05m=pass; V-05n=pass; V-06a=pass; V-06b=pass; V-06c=pass; V-06d=pass; V-07a=pass; V-07b=pass; V-07c=pass; V-07d=pass; V-07e=pass; V-07f=pass; V-07g=pass; V-07h=pass; V-07i=pass; V-07j=pass; V-07k=pass; V-07l=pass; V-07m=pass; V-07n=pass; V-08a=pass; V-08b=pass; V-08c=pass; V-08d=pass; V-08e=pass; V-08f=pass; V-09a=pass; V-09b=pass; V-09c=pass; V-09d=pass; V-09e=fail; V-09f=pass; V-09g=pass; V-10a=pass; V-10b=pass; V-10c=pass; V-10d=fail; V-10e=fail; V-10f=pass; V-10g=pass; V-11a=pass; V-11b=pass; V-11c=pass; V-11d=pass; V-12a=pass; V-12b=fail; V-12c=pass; V-12d=pass; DISC-PUB=pass; DISC-CRLF=pass; STAGE-MAINT=blocked; STAGE-REG=blocked; DISC-ARCHIVE=fail.
- Finding IDs: F-01 prior P1 and F-02 prior P2 original regressions now pass under independent D1/D2/D5 evidence; no acceptance disposition. New F-03 suggested P1 confirmed by D3, uncorrected.
- Finding/scenario continuity: prior V rows passed except V-12b and original DISC rows failed; current original regressions pass, but V-09e/V-10d/V-10e/V-12b and DISC-ARCHIVE fail for F-03. STAGE-MAINT prior pass now blocked because corrected Python/harness and map bytes differ; STAGE-REG remains blocked for missing stage submission. Correction owner=implementation owner (registry edits=updater); evidence owners=maintainability reviewer, registry updater, then fresh independent discovery; decision/deferral authority=separate acceptance/owner. Siblings: refused-publication cleanup, post-save rollback, exact retry/replacement; supported Markdown representations remain bounded passing evidence.
- Preparation/context: T-005.2 brief r1, verification r1, preflight recorded context; correction-01 and implementation submissions; T-005 controller-contract; accepted T-005.1 result/contract; prior discovery-01 and maintainability-01, with stale scope identified in section 7.
- Reviewer regressions: /tmp/T-005.2-discovery-02-archive-race.py; PYTHONDONTWRITEBYTECODE=1 .venv/bin/python /tmp/T-005.2-discovery-02-archive-race.py Race (one expected behavioral failure on reviewed bytes). Original /tmp/T-005.2-discovery-01-regressions.py Regressions now two passes. Lifecycle/default sources and exact commands in section 5 and discovery-01. All raw discovery-02 logs remain /tmp.
- Aggregate gate: not run; PYTHONDONTWRITEBYTECODE=1 .venv/bin/python tools/verify.py; owner=independent correction discovery; reason=decisive F-03. Prior submitted aggregate failed inherited documentation link and included unqualified skips. Current native architecture passes, registry structure passes, neither replaces missing stage evidence.
- Next: implementation corrects F-03 → affected architecture/maintainability → designated registry updater → fresh discovery with all regressions and justified aggregate → separate acceptance decision.
```

## Reproducible reviewer regression source

Save this source at `/tmp/T-005.2-discovery-02-archive-race.py` and use D3 exactly.
It imports the owning fixture module without selecting imported TestCase tests.
Bounded file checkpoints control a real process; the parent invokes a fresh
controller during A's archival pause, establishing the actual next occurrence.

```python
import json,os,subprocess,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path('skills/task-orchestrator/tests').resolve()))
import test_actor_operations as tests
class Race(unittest.TestCase):
 def test_retry_during_refusal_archival(self):
  case=tests.ActorOperationsTest();case.setUp();self.addCleanup(case.doCleanups)
  controller,run,_=case.completion_journey()
  request=case.completion_request(controller,run)
  product=case.repo/'product.py'; original=product.read_bytes()
  source='''
import json,sys,time
from pathlib import Path
sys.path.insert(0,sys.argv[1]);import controller
run=Path(sys.argv[2]);request=json.loads(sys.argv[3])
def pause(name):
 (run/name).touch();deadline=time.monotonic()+10
 while not (run/(name+'-release')).exists():
  if time.monotonic()>deadline:raise RuntimeError('bounded checkpoint timeout')
  time.sleep(.01)
publish=controller._storage_module.publish_or_reuse_bytes
def wrapped(path,raw):
 publish(path,raw)
 if path.name=='completion.json':pause('published')
controller._storage_module.publish_or_reuse_bytes=wrapped
archive=controller.completion_workflow._archive_refused_publication
def archived(root):
 pause('archiving')
 return archive(root)
controller.completion_workflow._archive_refused_publication=archived
print(json.dumps(controller.complete_task(run,request)),flush=True)
'''
  process=subprocess.Popen([sys.executable,'-c',source,str(tests.fixtures.CONTROLLER_PATH.parent),str(run),json.dumps(request)],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,start_new_session=True)
  try:
   case.wait_file(run/'published'); product.write_text('def calculate(x): return 99\n'); (run/'published-release').touch()
   case.wait_file(run/'archiving'); product.write_bytes(original)
   second=tests.load_controller().complete_task(run,request)
   self.assertEqual('completed',second['status'],second)
   print('SECOND:',second['status'],'ledger=',case.read_ledger(run)['state'],'publication=',(run/'completion.json').exists(),flush=True)
   (run/'archiving-release').touch();stdout,stderr=process.communicate(timeout=12)
   self.assertEqual(0,process.returncode,stderr)
   print('FIRST:',json.loads(stdout),flush=True)
   print('FINAL: ledger=',case.read_ledger(run)['state'],'receipt=',case.read_ledger(run).get('completion'),'publication=',(run/'completion.json').exists(),flush=True)
   print('RETRY:',tests.load_controller().complete_task(run,request),flush=True)
  finally:
   if process.poll() is None:process.kill();process.communicate(timeout=5)
   with self.assertRaises(ProcessLookupError):os.killpg(process.pid,0)
   self.assertTrue(process.stdout.closed and process.stderr.closed)
   print('CLEANUP: controller group absent, pipes released',flush=True)
  self.assertTrue((run/'completion.json').exists(),'a refused writer deleted the successfully reconciled publication')
if __name__=='__main__':unittest.main(verbosity=2)
```
