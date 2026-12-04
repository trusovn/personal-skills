# Task Review Discovery Report: T-005.2 — Validate deferral recording and publish completion

| Field | Value |
|---|---|
| Producing stage | task-review-discovery |
| Coverage completeness | partial — stale registry attestation and ownership of auxiliary staged changes |
| Discovery iteration | 04, fresh staged review |
| Created at | 2026-11-19T18:51:15+00:00 |
| Repository root | /Users/mtrusov/work/skill-sources/personal-skills |
| Durable report path | skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-04.md |
| Task brief | [brief.md](../brief.md), revision 1 |
| Verification design / context | [verification.md](../verification.md), revision 1; [preflight.md](../preflight.md), decision context; [parent contract](../../T-005/controller-contract.md) |
| Submission | [implementation](../implementation.md), [correction 01](../correction-01.md), [correction 02](../correction-02.md), [prior discovery](discovery-03.md), [prior acceptance](acceptance-01.md) |

This report publishes evidence for a separate acceptance decision and binds it to the pre-report reviewed bytes.

## 1. Discovery provenance

This session authored zero reviewed production bytes. Independent evidence authority applies. The project-local discovery workflow supplied by the user governed this review. HEAD 8a4bb7748bcf54dfe51bab36b4380b78df4becc8, index tree c7584ca089d837d0ec4085331291845976a1900f, binary staged diff SHA-256 4bd64c656017c03833c905b6bef5d9c7605c4309d3d87d87f62a99147fdcd936. All 42 staged paths separately match their worktree Git content hashes. The tracked working tree has no unstaged delta. Existing untracked Finder artifacts were untouched.

## 2. Findings and continuity

### F-04 [suggested P1] Rollback write failure leaves a completed receipt pointing to a removed record

| Field | Evidence |
|---|---|
| Current location | `skills/task-orchestrator/scripts/completion_workflow.py:266`; failure handler archives at line 272 |
| Trigger | Start from a current accepted candidate. Persist the completed ledger, change the candidate before the post-write proof recheck, and make the compensating ledger write fail with ENOSPC. |
| Consequence | The controller reports refusal and archives the publication. The durable ledger still marks the run completed and points to the now missing `completion.json`. A replacement controller's exact retry refuses and provides no retained path. The rollback I/O error replaces the original drift diagnostic. |
| Current evidence | D13 uses a real accepted journey and real initial publication/ledger persistence, edits the task file, injects only the compensating write error, inspects disk, then retries through a newly loaded controller. |
| Affected criteria | AC-03, AC-04, AC-05. V-10g, V-12b, DISC-ROLLBACK. |
| Broken invariant | A failed post-persistence validation must preserve coherent durable state and inspectable evidence. A recorded completion receipt must retain its matching publication. |
| Credible sibling surface | Any post-persistence validation failure, including retained-proof or tracker drift, combined with failed or uncertain ledger restoration. An exact retry and status inspection both depend on coherent durable receipt/publication state. |
| Corrective direction | Keep evidence and publication in place whenever a durable receipt might still reference them. Reconcile the durable ledger before destructive archival, and expose the original validation failure and any incomplete rollback through the recovery path. |

F-01 (prior P1) and F-02 (prior P2) original triggers pass D2, with D1 broader drift and representation controls and D5 default tracker coverage. F-03 (prior P1) passes D1 and D3 for refusal-lock contention and exact retry. F-04 exercises a distinct rollback failure branch at the same cleanup boundary. The implementer owns corrections, independent discovery owns corroboration, and separate acceptance owns disposition.

## 3. Completeness ledger

Cases, setups and submitted evidence below carry forward the finite ledger from discovery-03. D1–D9 denote fresh executions in this session. V-10g and V-12b include the newly exercised failure case.


All 77 verification scenarios plus five discovery/stage rows are preserved (82
unique IDs). Inventory was frozen before broad verification at
`/tmp/T-005.2-discovery-03-ledger.txt`; original pass labels were not reused as
current proof. Setup uses disposable Git repositories and external run directories,
real failing product checks, public correction/collection/acceptance operations,
and distinct scripted observed sessions. Negative cases restore their exact
baseline; guarded otherwise-unreachable states are fixture-only evidence.

D1 executes every completion selector in the submission's C01–C10D mapping,
including actual CLI and Draft 2020-12 validator valid/invalid cases. B11 is D6.
The selector mapping is reproduced after the ledger; D1 alone does not claim
coverage of conditional-stage producer duties. Every pass is finite-case evidence.

| Row ID | AC / invariant and explicit cases | Setup / oracle | Submitted evidence | Current independent probe | Result / reason |
|---|---|---|---|---|---|
| V-01 | AC-03/04/05; no deferral; expected: Correct real failure, publish/replay once; no tracker/commit/dependency release | Public failing/corrected journey | C01 | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-02 | AC-01/02/05; approved issue; expected: Validate actual recording; preserve acceptance/history; complete once | Independent public issue journey, LF tracker | C02 | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-03a | Receipt claims success but the tracker or approved entry is absent; expected: Block completion; retain `accept` and identify missing recording. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-03b | Actual recording write fails; expected: Block completion; retain the failure/next action and the approval; no partial record is treated as valid. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-03c | Stored entry belongs to another task; expected: Reject the provenance mismatch. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-03d | Stored entry names another review/decision; expected: Reject the approval mismatch. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-03e | Stored entry names another finding; expected: Reject the finding mismatch. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-03f | Retry assigns a different stable ID or duplicates the approved issue; expected: Reject recording as proof for this approval; do not replace retained ID/history. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-03g | Stored record omits required disposition information; expected: Block completion. Exercise each information group listed in V-02 step 2 independently; identify the missing group in evidence. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-03h | Tracker content changes after a previously valid receipt; expected: Revalidate actual bytes and decision binding; changed recording cannot pass on the old receipt. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-03i | Recording replaces acceptance provenance or deletes prior history; expected: Reject it as valid recording; preserve controller-admitted history. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-03j | Entry broadens the approved effect, consumers or deferral rationale; expected: Reject the changed disposition; the coordinator cannot grant broader acceptance. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-04a | No tracker is declared; record in the installed default; expected: Validate `docs/known-issues.md`; do not require a JSON tracker. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02, C05N: Default Markdown path; both existing and absent tracker controls. | D1 mapped completion selector(s), independently executed and traced on staged bytes; D5 undeclared default tracker journey | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-04b | Repository declares a supported different path/format; record there; expected: Validate the declared stored record and history; do not create a second default tracker or migrate its format. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C04: Declared nondefault Markdown path succeeds; unsupported format refuses without migration. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-04c | Coordinator proposes an undeclared or out-of-scope tracker path; expected: Refuse the write/exception; do not widen scope or complete. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C04, C06: Out-of-scope recording refuses; only explicit owner-bound revision can add scope. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-04d | Collector or acceptance actor proposes a tracker write or new deferral authority; expected: It gains no recording/write authority; its assignment remains non-writing. A role claim cannot substitute for coordinator recording and validation. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02; existing acceptance unsupported-claim cases: Actual stored reviewer prompts prohibit tracker writes, assignments deny writes; actor result schema admits no recording authority. Assignment boundary only, not enforced YOLO isolation. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-04e | Recording claims to waive a required check or unresolved material risk; expected: No waiver or completion authority is created; route the unresolved obligation to its owner. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D; existing acceptance disposition-policy matrix: Non-accept/unresolved duties refuse final gate; admission rejects required-check/material-risk waivers. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05a | Only the authorized non-input tracker is first created; expected: Separately validate recording and preserve otherwise current evidence; complete once as in V-02. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05N: Public accepted prefix, first tracker creation, CLI recording/retry/completion succeeds once. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05b | Only an existing authorized non-input tracker is updated; expected: The same bounded exception applies; prior entries/history remain. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Public accepted prefix, existing tracker updated additively with one stable ID and exact unrelated history. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05c | Tracker is an implementation input; expected: Old affected evidence is not current; require fresh affected evidence before completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05I: Actual product or configured command reads tracker. Old proof refuses; fresh public affected checks/collection/acceptance recover and complete. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05d | Tracker is a configured-check input; expected: Old affected check/review evidence is not current; recording alone cannot complete. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05I: Actual product or configured command reads tracker. Old proof refuses; fresh public affected checks/collection/acceptance recover and complete. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05e | Tracker plus an evaluated code file changes; expected: Refuse completion on the old candidate; tracker handling does not hide code drift. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05f | Tracker plus configured-check/configuration bytes changes; expected: Require current affected evidence; no completion on the former proof. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05g | Tracker plus another visible untracked input changes; expected: Reject old-candidate completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05h | Tracker plus index state changes; expected: Reject old-candidate completion, even if worktree code bytes still match. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05i | Tracker plus HEAD changes; expected: Reject old-candidate completion, even if worktree bytes still match. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05j | Tracker plus frozen task-input/source-document bytes changes; expected: Reject stale authority/evidence; use the authorized revision route if applicable. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05k | Tracker plus an out-of-scope task-tree path changes; expected: Reject scope drift; do not absorb it into recording. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05l | Only tracker bytes change, but the approved disposition is altered; expected: No tracker exception; reject changed recording under V-03j. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Changed approved field values and broadened disposition refuse stored-record validation. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05m | Tracker plus an explicitly evaluated ignored input changes; expected: Reject old-candidate completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-05n | Only irrelevant ignored generated output changes; expected: Preserve inherited exclusion behavior; otherwise valid completion remains possible. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Irrelevant ignored generated file permits exact completion. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-06a | Apply the authorized revision at a safe, non-completed boundary; expected: Change input identity/version; clear readiness and affected candidate/check/collection/acceptance eligibility; retain history and count. Require fresh preflight and affected evidence before completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C06: Real owner-bound revision adds tracker scope before implementation, invalidates readiness, then fresh public stages record and complete without resetting history/count. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-06b | Attempt retroactive scope widening without approved revision; expected: Refuse unchanged; old evidence cannot be relabeled current. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C04, C06: Direct out-of-scope path check refuses; no recording request can widen frozen scope; positive revision is explicit. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-06c | Revise while an operation is active or unknown; expected: Refuse unchanged; uncertainty does not permit a new writer. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09; inherited input-revision guards: Real live operation prevents revision; existing revision suite covers reserved/unknown ownership. | D1 mapped completion selector(s), independently executed and traced on staged bytes; D9 active/unknown/completed revision guard | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-06d | Revise with stale expected version; expected: Refuse unchanged under inherited revision semantics. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C06: Stale owner-bound revision refuses byte-for-byte unchanged. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07a | Required preflight evidence is absent or no longer current; expected: No completion; expose the missing/current-readiness action. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07b | Required implementation terminal evidence is absent or invalid; expected: No completion; an implementation success label is insufficient. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07c | Required check evidence is failed; expected: No completion; retain failed product evidence and bounded recovery route. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07d | Required evidence is stale; expected: No completion on the former candidate/authority. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07e | Required evidence is blocked; expected: No completion; retain the blocker and precise owner action. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07f | Required evidence is inconclusive; expected: No completion; unresolved proof remains unresolved. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07g | Required evidence is missing/not-run or a required stage is omitted; expected: No completion; weaker profile/actor claims cannot remove the stage. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07h | Collection coverage/rerun is missing or failed; expected: No completion; an ordinary implementer check is not independent collection. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07, C08; inherited collection coverage/rerun cases: Missing/failed collection evidence and missing/replaced actual rerun/execution/log refuse; existing admission coverage cases retain their evidence limit. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07i | Collector provenance reuses a product producer or is invented; expected: No completion; validate observed ownership/session records. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07C: Coherent changed observed collector receipt/ledger reuses producer session; final gate refuses. Invented observation also refuses. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07j | Acceptance is absent or action is `correct`, `missing_evidence` or `blocker`; expected: No completion. Exercise each non-accept action; retain its existing route. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D: Real separately admitted correct/missing_evidence/blocker decisions cannot complete. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07k | Acceptance session matches implementation, correction, collection or another prohibited prior session; expected: No completion. Exercise each relationship using the observed record, not only actor claims. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07S: Change acceptance observed terminal/ledger/decision coherently to each prior observed actor session; final gate refuses all relationships. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07l | A required conditional review or its referenced proof is absent/stale; expected: No completion; a claimed receipt cannot remove maintainability/registry duties. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07C: Both required conditional-stage receipts and underlying evidence individually missing/replaced refuse. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07m | An unresolved finding, blocker or unfinished required duty remains; expected: No completion; an `accept` label or known issue cannot erase it. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07S, C07D; inherited acceptance policy matrix: Unresolved finding/current-ledger mismatch and unfinished non-accept decisions refuse; missing proof is not a known issue. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-07n | Run/task/input/policy/flow/candidate identity differs from the current accepted binding; expected: No completion. Vary each identity independently. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07, C09: Individually vary run/input/policy/flow/candidate identities and wrong task/request references; no publication or state mutation. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-08a | Candidate record or evaluated workspace identity; expected: Refuse stale/mismatched candidate completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-08b | Check result, execution record or stdout/stderr log; expected: Refuse invalid retained check evidence. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-08c | Collection report, collector rerun, rerun execution or rerun log; expected: Refuse invalid independent evidence. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-08d | Admitted decision or its referenced required proof; expected: Refuse invalid acceptance; raw actor output cannot replace the admitted decision. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-08e | Required conditional-stage receipt or its evidence bytes; expected: Refuse invalid conditional proof. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-08f | Referenced terminal/observed-role proof; expected: Refuse unestablished terminality/provenance despite a complete result file. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-09a | Complete while a reserved or running actor owns the slot; expected: Refuse completion; do not launch a successor or change count. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09: Actual reserved/running actor plus controlled unknown actor state refuse despite result bytes; no successor or correction charge. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-09b | Complete with unknown actor ownership, even with result bytes present; expected: Stop with inspectable uncertainty and next action; no second writer. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09: Actual reserved/running actor plus controlled unknown actor state refuse despite result bytes; no successor or correction charge. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-09c | Complete while a required check/rerun is live; expected: No completion while ownership remains active. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09K: Real required check owns command lock while blocked by external synchronization; controlled unknown verifier with retained result refuses. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-09d | Complete after check/rerun intent with unknown terminality; expected: Preserve unresolved ownership; process absence alone cannot authorize completion or rerun. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09K: Real required check owns command lock while blocked by external synchronization; controlled unknown verifier with retained result refuses. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-09e | Two controller processes request the same completion concurrently; expected: Existing command locking allows at most one publication; the other request refuses or reuses that exact completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09C: Two synchronized controller processes publish at most one exact completion; losing request refuses or reuses it. | D1 mapped completion selector(s), independently executed and traced on staged bytes; D3 corrected archival/retry oracle | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-09f | Submit stale-version, wrong-task or mismatched completion references; expected: Refuse unchanged; no record for another candidate/decision is adopted. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09: Stale/boolean version, wrong task/candidate/decision requests preserve ledger and observed workspace. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-09g | While the coordinator records the allowed tracker, another local process changes evaluated code before the final gate revalidates identity; expected: Reject completion on old proof; recording does not hide concurrent relevant drift. Preserve the concurrent edit and approval history. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09C: Real second process changes code while recording is paused after tracker write; replacement final gate refuses and preserves edit/approval. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-10a | Before a valid tracker entry exists; expected: Preserve approval/work; block completion pending recording. No receipt can invent the missing entry. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real recording process before/after atomic tracker write; fresh coordinator rereads exact entry, retries without duplicate ID and completes only after recording. | D1 mapped completion selector(s), independently executed and traced on staged bytes; D4 real process interruption and next occurrence | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-10b | Stored tracker entry is complete, but recording validation/state persistence has not finished; expected: Re-read the exact entry; reconcile once or stop with a precise validation action. Retry retains one ID/provenance/history. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real recording process before/after atomic tracker write; fresh coordinator rereads exact entry, retries without duplicate ID and completes only after recording. | D1 mapped completion selector(s), independently executed and traced on staged bytes; D4 real process interruption and next occurrence | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-10c | Before ART-007 publication, after eligibility inspection; expected: No false completed state. Reconcile only with current exact proof, or stop with a precise next action. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real completion process before exclusive publication, after durable record, and after ledger replacement; exact reload/retry preserves bytes/version/count/history. | D1 mapped completion selector(s), independently executed and traced on staged bytes; D4 real process interruption and next occurrence | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-10d | ART-007 is durable but completion state is not persisted; expected: Reconcile that exact record once or stop with its location and next action; never publish another record or erase it. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real completion process before exclusive publication, after durable record, and after ledger replacement; exact reload/retry preserves bytes/version/count/history. | D1 mapped completion selector(s), independently executed and traced on staged bytes; D4 real process interruption and next occurrence; D3 corrected archival/retry oracle | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-10e | Completion state and ART-007 are durable, but response is lost; expected: Exact retry/reload returns retained completion; no second publication or count/finding change. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real completion process before exclusive publication, after durable record, and after ledger replacement; exact reload/retry preserves bytes/version/count/history. | D1 mapped completion selector(s), independently executed and traced on staged bytes; D4 real process interruption and next occurrence; D3 corrected archival/retry oracle | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-10f | Retained publication/recording bytes are partial or conflict with expected candidate/decision; expected: Stop with the conflicting record identified; do not overwrite it, fabricate success or accept a changed candidate. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10D, C02: Partial/conflicting publication/recording is retained; drift after durable publication refuses reconciliation; missing persisted publication is not recreated. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-10g | Candidate or required proof changes before interrupted completion is reconciled; expected: Do not complete the changed candidate using the old decision. Retain any prior exact record/history and expose drift plus the required next action. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10D, C02: Partial/conflicting publication/recording is retained; drift after durable publication refuses reconciliation; missing persisted publication is not recreated. | D1 mapped completion selector(s), independently executed and traced on staged bytes | fail — normal interruption/reconciliation probes pass; D13 demonstrates a published receipt can dangle when rollback fails after post-persistence drift |
| V-11a | At count three, all required evidence and separate acceptance pass; expected: Completion is permitted; exhaustion is not a required minimum or an unconditional ban on acceptance. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | B11: Accepted shared-budget public journey: clone exact accepted external run at count three completes; original later real failed check refuses fourth correction and completion. Clone is focused final-gate evidence, not a second independent review. | D6 mixed-budget/exhaustion public journey plus D1 nonaccept/blocker controls | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-11b | At count three, a required failure remains; request a fourth correction or completion; expected: Refuse both; preserve partial work, count/history and failure evidence. Persist exhaustion through the existing intervention path. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | B11: Accepted shared-budget public journey: clone exact accepted external run at count three completes; original later real failed check refuses fourth correction and completion. Clone is focused final-gate evidence, not a second independent review. | D6 mixed-budget/exhaustion public journey plus D1 nonaccept/blocker controls | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-11c | Required authority or review capability is unresolved; expected: No completion; persist the precise blocker, evidence and owner/capability action for active-chat relay. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D, B11: Admitted capability blocker and exhaustion retained through intervention/opened/response/reload; acknowledgement does not grant completion authority. | D6 mixed-budget/exhaustion public journey plus D1 nonaccept/blocker controls | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-11d | Reload after intervention, record chat acknowledgement, then retry; expected: Blocker and history survive; acknowledgement alone creates no authority or completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D, B11: Admitted capability blocker and exhaustion retained through intervention/opened/response/reload; acknowledgement does not grant completion authority. | D6 mixed-budget/exhaustion public journey plus D1 nonaccept/blocker controls | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-12a | Execute the documented completion/recording commands or callables using V-01/V-02 inputs; expected: Actual entry points, requests, responses and durable state/artifacts agree with the contract; no invented command or eligibility-only alias is presented as completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05N: Execute actual CLI recording/complete/replays; Draft 2020-12 validates produced completion and frozen manifest plus independent invalid controls and runtime invalid declarations. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-12b | Compare contract and current references with V-03–V-11 evidence; expected: They describe accepted-decision/recording interfaces, eligibility, tracker exception, replay/interruption, status/next actions and required local proof accurately. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | Contract/source self-check; C01/C02/C05N/C10: Consolidated commands match executable entry points and retained records. Local-only qualification, inherited failure and skips explicit; independent reference corroboration remains with discovery. | D1 mapped completion selector(s), independently executed and traced on staged bytes; D3 corrected archival/retry oracle; static current parent contract, CLI, schemas and operator guide trace | fail — D13 contradicts the described rollback and retained-record behavior under post-persistence rollback write failure |
| V-12c | Validate directly affected schemas with representative produced valid records and focused invalid controls; expected: Declared formats accept actual valid outputs and reject the relevant invalid fields/references. Schema checks supplement, not replace, gate behavior. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05N: Execute actual CLI recording/complete/replays; Draft 2020-12 validates produced completion and frozen manifest plus independent invalid controls and runtime invalid declarations. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-12d | Review proof references and qualification statements; expected: Local logs/results, inherited failures, skips and unrun checks are explicit. No live sbx/provider/model, semantic-review or first useful sbx proof is claimed. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | Contract/source self-check; C01/C02/C05N/C10: Consolidated commands match executable entry points and retained records. Local-only qualification, inherited failure and skips explicit; independent reference corroboration remains with discovery. | Static submission/corrections/parent-contract proof-limit trace; current D1–D9 and D14 evidence; full gate suppressed and live qualification outstanding | pass — current finite case and oracle corroborated; no untested-sibling claim |
| DISC-PUB | AC-02/03/04/05; publication-window drift; Drift before publication must not terminally complete old proof | Valid public issue journey; real process paused at publication; real code edit | correction-01.md F-01 repair and maintained regression | D1 test_completion_f01_live_drift_during_publication_and_persistence; D2 original F-01 reproduction | pass — current drift refuses and preserves noncompleted ledger |
| DISC-CRLF | AC-01/05/06; supported Markdown representation; Unchanged unrelated CRLF content survives additive recording | CRLF committed before initialization; public issue journey | correction-01.md F-02 repair and maintained regression | D1 test_completion_f02_tracker_representation_preserved; D2 original F-02 reproduction; D5 default path | pass — actual recording, completion and retained unrelated bytes |
| STAGE-MAINT | Required original-B/current-R comparison and native policy | Match retained source snapshots and policy to current staged runtime/test/schema scope | maintainability-04 with unaffected prior dispositions | D10 validates retained source hashes and original B against HEAD, reviewer-04 against index, and unaffected prior coverage; D7 reruns whole native architecture scope | pass for current implementation scope; correction will re-enter this stage |
| STAGE-REG | Designated updater binds delivered interfaces/references to current index | Compare current three index blobs with registry-01 and trace changed prose against runtime | registry-01 | D8 passes structurally; index matches; registry and architecture map differ from recorded bytes and assert rollback on failure, contradicted by D13 | blocked — refresh affected contracts and have designated updater bind current bytes after correction |
| DISC-ARCHIVE | AC-03/04/05; serial authority across failure cleanup and successful retry | D3: public accepted prefix, synchronize publication and archival, restore code before exact reconciliation; successful receipt must retain its publication | No submitted contention case covers refusal archival | D1 test_completion_f03_refusal_archival_serializes_exact_retry (both boundaries); D3 independent original reproduction with corrected contention oracle | pass — retry refused during cleanup, then completed/replayed with retained exact publication; prior fail F-03 corroborated repaired, no acceptance disposition |
| DISC-ROLLBACK | AC-03/04/05; coherent failure after ledger persistence | Current accepted public journey; mutate code immediately after the real ledger write; inject ENOSPC specifically on rollback; reload and exact retry | No submitted combined drift + rollback failure case found | D13 returned refused, left completed receipt pointing to missing completion.json, and new controller retry could not reconcile | fail — F-04 |
| G-NATIVE | Prior aggregate retrieval failure | Run the previously failing Markdown link test against staged-equivalent files | registry-01 recorded inherited failure on earlier inputs | D14 passes after staged removal of the dangling link | pass for the named check; aggregate remains unrun |
| SCOPE-AUX | Ownership of staged supporting changes | Compare current index, previous reviewed tree and brief exclusions | User requested staged review; T-005.2 brief excludes official-plan edits and does not include generic skill policy edits | D15 separates cleanup-plan link repair and maintainability-skill source edits from bounded implementation | blocked for broader staged ownership/qualification; coordinator or user owns those separate changes |

Current selector mapping (submitted location names; results independently owned by D1/D6):

| Evidence key | SELECTOR |
|---|---|
| C01 | `test_completion_v01_public_correction_gate_and_exact_replay` |
| C02 | `test_completion_v02_v03_stored_record_and_history_matrix` |
| C04 | `test_completion_v04_repository_tracker_and_unsupported_format` |
| C05 | `test_completion_v05_public_tracker_exception_drift_matrix` |
| C05I | `test_completion_v05_input_tracker_requires_fresh_affected_evidence` |
| C05N | `test_completion_v05a_new_tracker_and_v12_cli_schema` |
| C06 | `test_completion_v06_tracker_scope_revision_and_fresh_public_stages` |
| C07 | `test_completion_v07_required_evidence_status_and_identity_matrix` |
| C07C | `test_completion_v07_conditional_proof_and_provenance` |
| C07D | `test_completion_v07_nonaccept_and_unresolved_findings` |
| C07S | `test_completion_v07_separate_acceptance_sessions_and_findings` |
| C08 | `test_completion_v08_retained_proof_matrix` |
| C08R | `test_completion_v08_coherent_check_replacement_without_new_acceptance` |
| C09 | `test_completion_v09_reserved_live_unknown_and_request_guards` |
| C09C | `test_completion_v09_contention_and_concurrent_recording_drift` |
| C09K | `test_completion_v09_live_check_and_unknown_check_ownership` |
| C10 | `test_completion_v10_real_process_interruption_and_reconciliation` |
| C10D | `test_completion_v10_conflict_drift_and_missing_publication` |
| B11 | `test_acceptance_v09_mixed_budget_revision_and_eligibility_at_limit` |


## 4. Adversarial evidence

D1 covered coherent check log and digest replacement against the old acceptance, active/unknown operation ownership, type confusion, tracker exception with simultaneous drift, and actual public CLI replay. Its Draft 2020-12 validator executed on valid produced records and rejected malformed digest, traversal path, correction count 4, null known issues, empty recording and malformed tracker declarations. D2–D4 reran original process regressions and asserted group disappearance and pipe release. D13 deliberately injected an I/O failure at the storage boundary; all other decisive operations used the real local workflow. The fixture work stayed in disposable state.

## 5. Independent commands and results

Executed from the repository root with existing local tools. Python probes used `PYTHONDONTWRITEBYTECODE=1`. Raw logs are `/tmp/T-005.2-discovery-04-<ID>.log`.

| ID | Exact command | Current result |
|---|---|---|
| D1 | `.venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k completion -v` | 22 passed in 49.489s; no skips. |
| D2 | `.venv/bin/python /tmp/T-005.2-discovery-01-regressions.py Regressions` | 2 passed; prior original F-01 and F-02 triggers. |
| D3 | `.venv/bin/python /tmp/T-005.2-discovery-04-archive.py` | 1 passed; original F-03 source with the exact oracle transform in discovery-03 §5. |
| D4 | `.venv/bin/python /tmp/T-005.2-discovery-01-lifecycle.py` | Five boundaries passed; actual process groups absent and pipes released. |
| D5 | `.venv/bin/python /tmp/T-005.2-discovery-01-default.py` | Passed default tracker, evidence refresh and real completion. |
| D6 | `.venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k test_acceptance_v09_mixed_budget_revision_and_eligibility_at_limit -v` | 1 passed. |
| D7 | `python3 -m unittest discover -s tests -p test_architecture.py` | 5 passed; whole native CLEAN import policy. |
| D8 | `python3 tools/check_contracts.py --root .` | Passed, eight subsystems and 49 references; structural evidence. |
| D9 | `.venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_controller.py -k test_active_and_completed_tasks_refuse_revision -v` | 1 passed. |
| D11 | `git diff --cached --check` | Failed on 82 trailing-space lines, all in staged acceptance-01.md. Excluding that file passes. Historical report preserved. |
| D13 | `.venv/bin/python /tmp/T-005.2-discovery-04-rollback.py` | Reproduced F-04. Probe exits 0 when it observes the inconsistent state; this is a behavioral failure. Fixture cleanup ran in finally. |
| D14 | `.venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_retrieval_surface.py -k test_current_markdown_links_resolve -v` | 1 passed; inherited failure no longer reproduces on current bytes. |

D10 ran `.venv/bin/python /tmp/T-005.2-discovery-04-bind.py` to decode retained measurement source, verify embedded SHA-256, and compare each baseline with HEAD and each reviewer snapshot with the index. Original B inventories matched (39 orchestrator and 24 architecture assets). Reviewer-04's four corrected assets matched. Reviewer-01 had exactly four mismatches, covered by reviewer-04. The prior architecture reviewer snapshot matched. Maintainer report 04 covers original-B comparison, RA-01–RA-25 dispositions, and current whole native architecture evidence. Its runtime/test/schema and policy scope is unchanged from tree `a2b328ee487c51dd35087ecc677f0246d32c3014`. These checks admit its producer evidence without repeating the maintainability stage.

D15 used `git diff --cached --name-only a2b328ee487c51dd35087ecc677f0246d32c3014` and `git rev-parse :docs/contracts/task-orchestrator.json :docs/contracts/index.json :skills/task-orchestrator/references/architecture-map.md`. Compared with registry-01, the registry blob changed from `2e1e5b4eae2bee85e7ce636206a0ba1305d34b99` to `e78e7103a591abb786d1a3df621b0db317112a96`, the architecture map changed from `2ea583b20c47da4081e707b1abca7834a88049d5` to `c34daa9ec684935e90b77a3ca13e8bea9c4766f5` and index `ca5463cae8f2efbbed05eb80adefea8d08e0271e` matched. Blob-to-blob diffs show prose tightening around attempted archival and error reporting. The edited prose still promises rollback, which D13 falsifies under a failed compensating write.

## 6. Aggregate-gate record

| Field | Current evidence |
|---|---|
| Exact command | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python tools/verify.py` |
| Status | not run |
| Owner / stage | This fresh independent discovery |
| Reason | Decisive targeted behavioral failure D13. D14 was a focused retest of the prior independent Markdown-link failure. |
| Current evidence | D14 passes on staged-equivalent bytes; fresh aggregate evidence remains outstanding. |

## 7. Scope and exact identities

The T-005.2 bounded scope includes runtime, schemas, significant tests, parent handoff, directly affected references and registry. Previous review artifacts are continuation evidence. The separate cleanup-plan edit removes the dangling link and is outside the brief's allowed plan scope. The maintainability source skill and measurement guidance edits are also outside this bounded runtime task. The canonical installer was inspected and already selects that skill directory. No installer change or active installation refresh was performed. The staged prior acceptance report has 82 trailing whitespace lines (D11). These three staged areas are visible without conflating them with the functional finding.

Full staged path record from `git diff --cached --name-status`:

```text
M	README.md
M	docs/contracts/index.json
M	docs/contracts/task-orchestrator.json
M	skills/task-implementation-flow/task-maintainability-review/SKILL.md
M	skills/task-implementation-flow/task-maintainability-review/references/measurement-review.md
M	skills/task-orchestrator/SKILL.md
A	skills/task-orchestrator/assets/completion.schema.json
M	skills/task-orchestrator/assets/task-manifest.schema.json
M	skills/task-orchestrator/docs/code-organization-cleanup-plan.md
A	skills/task-orchestrator/docs/tasks/T-005.2/correction-01.md
A	skills/task-orchestrator/docs/tasks/T-005.2/correction-02.md
A	skills/task-orchestrator/docs/tasks/T-005.2/implementation.md
A	skills/task-orchestrator/docs/tasks/T-005.2/preflight.md
A	skills/task-orchestrator/docs/tasks/T-005.2/reviews/acceptance-01.md
A	skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-01.md
A	skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-02.md
A	skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-03.md
A	skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-01.md
A	skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-02.md
A	skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-03.md
A	skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-04.md
A	skills/task-orchestrator/docs/tasks/T-005.2/reviews/registry-01.md
A	skills/task-orchestrator/docs/tasks/T-005.2/verification.md
A	skills/task-orchestrator/docs/tasks/T-005/controller-contract.md
M	skills/task-orchestrator/references/architecture-map.md
M	skills/task-orchestrator/references/index.md
M	skills/task-orchestrator/references/operator-guide.md
M	skills/task-orchestrator/scripts/acceptance_workflow.py
M	skills/task-orchestrator/scripts/actor_lifecycle.py
M	skills/task-orchestrator/scripts/candidate_checks.py
A	skills/task-orchestrator/scripts/completion_workflow.py
M	skills/task-orchestrator/scripts/controller.py
M	skills/task-orchestrator/scripts/input_revision.py
A	skills/task-orchestrator/scripts/issue_recording.py
M	skills/task-orchestrator/scripts/ledger.py
M	skills/task-orchestrator/scripts/operation_scheduling.py
M	skills/task-orchestrator/scripts/review_collection.py
M	skills/task-orchestrator/scripts/run_authority.py
M	skills/task-orchestrator/scripts/task_manifest.py
M	skills/task-orchestrator/tests/test_actor_operations.py
M	skills/task-orchestrator/tests/test_controller_state.py
M	tests/test_architecture.py
```

Exact pre-report status:

```text
M  README.md
M  docs/contracts/index.json
M  docs/contracts/task-orchestrator.json
M  skills/task-implementation-flow/task-maintainability-review/SKILL.md
M  skills/task-implementation-flow/task-maintainability-review/references/measurement-review.md
M  skills/task-orchestrator/SKILL.md
A  skills/task-orchestrator/assets/completion.schema.json
M  skills/task-orchestrator/assets/task-manifest.schema.json
M  skills/task-orchestrator/docs/code-organization-cleanup-plan.md
A  skills/task-orchestrator/docs/tasks/T-005.2/correction-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/correction-02.md
A  skills/task-orchestrator/docs/tasks/T-005.2/implementation.md
A  skills/task-orchestrator/docs/tasks/T-005.2/preflight.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/acceptance-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-02.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-03.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-02.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-03.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-04.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/registry-01.md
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

Exact post-report status:

```text
M  README.md
M  docs/contracts/index.json
M  docs/contracts/task-orchestrator.json
M  skills/task-implementation-flow/task-maintainability-review/SKILL.md
M  skills/task-implementation-flow/task-maintainability-review/references/measurement-review.md
M  skills/task-orchestrator/SKILL.md
A  skills/task-orchestrator/assets/completion.schema.json
M  skills/task-orchestrator/assets/task-manifest.schema.json
M  skills/task-orchestrator/docs/code-organization-cleanup-plan.md
A  skills/task-orchestrator/docs/tasks/T-005.2/correction-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/correction-02.md
A  skills/task-orchestrator/docs/tasks/T-005.2/implementation.md
A  skills/task-orchestrator/docs/tasks/T-005.2/preflight.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/acceptance-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-02.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-03.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-02.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-03.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-04.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/registry-01.md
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
?? skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-04.md
```

## 8. Outstanding work and residual risk

- Registry attestation remains blocked on correction and designated synchronization. The current index and working-tree bytes agree, while the updater's recorded prose blobs predate the current ones.
- The coordinator or user owns confirmation and disposition of the separated cleanup-plan and maintainability-skill edits. The prior report's whitespace is a staged hygiene issue; the historical artifact was preserved.
- Local scripted behavior does not qualify live sbx, provider/model identity, edit isolation or semantic judgment. Success under power loss was outside the brief.

## 9. Coverage and next route

Partial. The implementation owner has a reproducible failure to correct. Then rerun affected native architecture and maintainability duties, designated registry reconciliation, fresh discovery including reviewer regressions and the applicable aggregate gate, and separate acceptance. The coordinator owns auxiliary staged scope.

## 10. Discovery continuation

- Iteration / identity: 04, HEAD 8a4bb7748bcf54dfe51bab36b4380b78df4becc8, index tree c7584ca089d837d0ec4085331291845976a1900f, binary staged diff SHA-256 4bd64c656017c03833c905b6bef5d9c7605c4309d3d87d87f62a99147fdcd936.
- Rows: V-01=pass, V-02=pass, V-03a=pass, V-03b=pass, V-03c=pass, V-03d=pass, V-03e=pass, V-03f=pass, V-03g=pass, V-03h=pass, V-03i=pass, V-03j=pass, V-04a=pass, V-04b=pass, V-04c=pass, V-04d=pass, V-04e=pass, V-05a=pass, V-05b=pass, V-05c=pass, V-05d=pass, V-05e=pass, V-05f=pass, V-05g=pass, V-05h=pass, V-05i=pass, V-05j=pass, V-05k=pass, V-05l=pass, V-05m=pass, V-05n=pass, V-06a=pass, V-06b=pass, V-06c=pass, V-06d=pass, V-07a=pass, V-07b=pass, V-07c=pass, V-07d=pass, V-07e=pass, V-07f=pass, V-07g=pass, V-07h=pass, V-07i=pass, V-07j=pass, V-07k=pass, V-07l=pass, V-07m=pass, V-07n=pass, V-08a=pass, V-08b=pass, V-08c=pass, V-08d=pass, V-08e=pass, V-08f=pass, V-09a=pass, V-09b=pass, V-09c=pass, V-09d=pass, V-09e=pass, V-09f=pass, V-09g=pass, V-10a=pass, V-10b=pass, V-10c=pass, V-10d=pass, V-10e=pass, V-10f=pass, V-10g=fail, V-11a=pass, V-11b=pass, V-11c=pass, V-11d=pass, V-12a=pass, V-12b=fail, V-12c=pass, V-12d=pass, DISC-PUB=pass, DISC-CRLF=pass, STAGE-MAINT=pass, STAGE-REG=blocked, DISC-ARCHIVE=pass, DISC-ROLLBACK=fail, G-NATIVE=pass, SCOPE-AUX=blocked.
- Finding continuity: F-01 and F-02 prior triggers pass D2 and siblings D1/D5. F-03 prior triggers pass D1/D3, including the two archival boundaries. F-04 fails D13. V-12b changes from prior blocked/behaviorally corroborated to fail under rollback I/O error. STAGE-MAINT current baseline/scope corroborated. STAGE-REG remains blocked for stale attestation and affected prose. G-NATIVE focused check now passes. SCOPE-AUX remains open.
- Owners: implementation correction, affected maintainability reviewer and registry updater, fresh independent discovery evidence, separate acceptance disposition. Coordinator or user owns auxiliary scope.
- Preparation: brief r1, verification r1, preflight decision context, T-005.1 prerequisite and T-005 parent contract, submission and correction 01/02, prior reviews and original measurement comparisons.
- Reviewer regressions: D2–D5 and D13, exact commands and sources above; maintained F-01–F-03 scenarios in D1.
- Aggregate: not run, discovery-owned, decisive D13 failure. Previous failure was independently retested only at its focused boundary.
- Next: implementation owner corrects F-04, then affected architecture/maintainability, designated registry update, fresh discovery and separate acceptance.
