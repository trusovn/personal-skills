# Task Review Discovery Report: T-005.2 — completion correction 02

| Field | Value |
|---|---|
| Producing stage | Independent `task-review-discovery`, project-local installed skill |
| Coverage completeness | **partial** — STAGE-MAINT and STAGE-REG remain blocked; aggregate fails on inherited documentation target |
| Iteration | 03, correction-02 discovery |
| Created | 2026-11-19T15:12:42.893956+00:00 |
| Repository | `/Users/mtrusov/work/skill-sources/personal-skills` |
| Report | `skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-03.md` |
| Authority | `skills/task-orchestrator/docs/tasks/T-005.2/brief.md`, revision 1, AC-01–AC-06 |
| Verification/context | `skills/task-orchestrator/docs/tasks/T-005.2/verification.md`, revision 1; `skills/task-orchestrator/docs/tasks/T-005.2/preflight.md`, recorded decision context; `../T-005/controller-contract.md` |
| Submission | `implementation.md`, `correction-01.md`, `correction-02.md`; prior discovery-01/02 and maintainability-01 |

Evidence only: no acceptance verdict, approved deferral or advancement. Applies
only to the reviewed bytes below; this report does not review or authenticate itself.

## 1. Provenance and identity

This session authored no reviewed production bytes. Independent evidence authority:
yes. The named project-local installation was read before review; source skill
instructions were not substituted. No subagents were launched.

HEAD `8a4bb7748bcf54dfe51bab36b4380b78df4becc8`. SHA-256 of `git diff --cached --binary`:
`fa300e3cd7fe7f8ac9d66481e553ede9fc6899870608bc50f1f053e485a8bee8`. All 33 staged paths have separately verified matching
index and working-tree Git blobs. No unstaged tracked changes. Thus local probes
execute the staged implementation. User scope is the entire staged diff. Existing
untracked `.DS_Store` files are unrelated user artifacts and remain untouched.

The task is the bounded T-005.2 implementation and its two corrections. Runtime,
schemas, significant tests, parent contract and current references match its scope;
README, root architecture allow-list and contract registry are supporting changes.
Prior reports/submission narratives are claims and continuation context, not
production bytes or authenticated evidence. The source installer was inspected:
`task-orchestrator` is not profile-selected and no shared profile dependency changes.
No installation was refreshed.

## 2. Findings and continuity

No new findings. No previously demonstrated production defect was reproduced on
current bytes within the finite probes below. This is not an acceptance decision.

| Finding | Prior status | Current independent evidence | Owners / sibling surface |
|---|---|---|---|
| F-01, prior suggested P1 | Publication-window drift confirmed in discovery-01; original trigger passed discovery-02 | D1 maintained four-boundary/eight-drift matrix; D2 unchanged original reviewer reproduction both pass. Refused publication is archived and ledger remains uncompleted. | Correction: implementer; evidence: this discovery, fresh discovery after edits; decision: separate acceptance. Siblings: before/after publication and before/after ledger persistence; code, check, task source, evaluated ignored file, tracker, retained proof, index, HEAD drift. |
| F-02, prior suggested P2 | CRLF tracker rejection confirmed discovery-01; original trigger passed discovery-02 | D1 maintained CRLF/mixed/lone-CR controls and D2 unchanged original reproduction pass; recording/retry/completion retain unrelated prefix. D5 undeclared default path also passes. | Same separate correction/evidence/decision owners. Siblings: default and nondefault Markdown paths, existing managed entry/history. No format migration qualification. |
| F-03, prior suggested P1 | Cleanup/reconciliation race confirmed discovery-02 | D1 two-boundary archival/contention regression passes. D3 independently reuses original reproduction with corrected contention oracle: retry refuses while A owns cleanup; after A archives, fresh retry completes and exact replay preserves ledger/publication. | Same separate owners. Siblings: refusal after publication and after state persistence/rollback, exact retries and replacement coordinators. Current `complete_task` retains RunCommandLock through ExitStack refusal cleanup. |

These are bounded corroborations of repairs; only separate acceptance may dispose
of prior findings. No finding ID or prior failed row is silently dropped.

## 3. Completeness ledger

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
| V-10g | Candidate or required proof changes before interrupted completion is reconciled; expected: Do not complete the changed candidate using the old decision. Retain any prior exact record/history and expose drift plus the required next action. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10D, C02: Partial/conflicting publication/recording is retained; drift after durable publication refuses reconciliation; missing persisted publication is not recreated. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-11a | At count three, all required evidence and separate acceptance pass; expected: Completion is permitted; exhaustion is not a required minimum or an unconditional ban on acceptance. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | B11: Accepted shared-budget public journey: clone exact accepted external run at count three completes; original later real failed check refuses fourth correction and completion. Clone is focused final-gate evidence, not a second independent review. | D6 mixed-budget/exhaustion public journey plus D1 nonaccept/blocker controls | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-11b | At count three, a required failure remains; request a fourth correction or completion; expected: Refuse both; preserve partial work, count/history and failure evidence. Persist exhaustion through the existing intervention path. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | B11: Accepted shared-budget public journey: clone exact accepted external run at count three completes; original later real failed check refuses fourth correction and completion. Clone is focused final-gate evidence, not a second independent review. | D6 mixed-budget/exhaustion public journey plus D1 nonaccept/blocker controls | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-11c | Required authority or review capability is unresolved; expected: No completion; persist the precise blocker, evidence and owner/capability action for active-chat relay. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D, B11: Admitted capability blocker and exhaustion retained through intervention/opened/response/reload; acknowledgement does not grant completion authority. | D6 mixed-budget/exhaustion public journey plus D1 nonaccept/blocker controls | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-11d | Reload after intervention, record chat acknowledgement, then retry; expected: Blocker and history survive; acknowledgement alone creates no authority or completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D, B11: Admitted capability blocker and exhaustion retained through intervention/opened/response/reload; acknowledgement does not grant completion authority. | D6 mixed-budget/exhaustion public journey plus D1 nonaccept/blocker controls | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-12a | Execute the documented completion/recording commands or callables using V-01/V-02 inputs; expected: Actual entry points, requests, responses and durable state/artifacts agree with the contract; no invented command or eligibility-only alias is presented as completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05N: Execute actual CLI recording/complete/replays; Draft 2020-12 validates produced completion and frozen manifest plus independent invalid controls and runtime invalid declarations. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-12b | Compare contract and current references with V-03–V-11 evidence; expected: They describe accepted-decision/recording interfaces, eligibility, tracker exception, replay/interruption, status/next actions and required local proof accurately. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | Contract/source self-check; C01/C02/C05N/C10: Consolidated commands match executable entry points and retained records. Local-only qualification, inherited failure and skips explicit; independent reference corroboration remains with discovery. | D1 mapped completion selector(s), independently executed and traced on staged bytes; D3 corrected archival/retry oracle; static current parent contract, CLI, schemas and operator guide trace | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-12c | Validate directly affected schemas with representative produced valid records and focused invalid controls; expected: Declared formats accept actual valid outputs and reject the relevant invalid fields/references. Schema checks supplement, not replace, gate behavior. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05N: Execute actual CLI recording/complete/replays; Draft 2020-12 validates produced completion and frozen manifest plus independent invalid controls and runtime invalid declarations. | D1 mapped completion selector(s), independently executed and traced on staged bytes | pass — current finite case and oracle corroborated; no untested-sibling claim |
| V-12d | Review proof references and qualification statements; expected: Local logs/results, inherited failures, skips and unrun checks are explicit. No live sbx/provider/model, semantic-review or first useful sbx proof is claimed. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | Contract/source self-check; C01/C02/C05N/C10: Consolidated commands match executable entry points and retained records. Local-only qualification, inherited failure and skips explicit; independent reference corroboration remains with discovery. | Static submission/corrections/parent-contract proof-limit trace; current D1–D9 and D12 evidence; inherited failure/skips explicit | pass — current finite case and oracle corroborated; no untested-sibling claim |
| DISC-PUB | AC-02/03/04/05; publication-window drift; Drift before publication must not terminally complete old proof | Valid public issue journey; real process paused at publication; real code edit | correction-01.md F-01 repair and maintained regression | D1 test_completion_f01_live_drift_during_publication_and_persistence; D2 original F-01 reproduction | pass — current drift refuses and preserves noncompleted ledger |
| DISC-CRLF | AC-01/05/06; supported Markdown representation; Unchanged unrelated CRLF content survives additive recording | CRLF committed before initialization; public issue journey | correction-01.md F-02 repair and maintained regression | D1 test_completion_f02_tracker_representation_preserved; D2 original F-02 reproduction; D5 default path | pass — actual recording, completion and retained unrelated bytes |
| STAGE-MAINT | Required conditional maintainability duty; Current reviewer-owned B/R comparison, rationales and native scope | Retained original baselines/comparisons and numbered report | maintainability-01.md; correction says fresh review remains outstanding | D10 source/index comparison and D7 native policy; prior reviewer R differs in four corrected Python assets; architecture-map prose also predates corrections | blocked — fresh reviewer-owned original-B/current-R comparison and affected rationale/native coverage absent; owner: maintainability reviewer |
| STAGE-REG | Required delivered-contract synchronization; Designated updater reconciles current delivered interfaces and supplies stage evidence | Durable completion/status/tracker contracts changed | staged registry/index/README references; correction says updater remains outstanding | D8 structure passes; current package and correction-02 retain designated updater duty; no updater producer/stage submission found | blocked — structural registry bytes cannot replace designated-stage synchronization; owner: registry updater after maintainability |
| DISC-ARCHIVE | AC-03/04/05; serial authority across failure cleanup and successful retry | D3: public accepted prefix, synchronize publication and archival, restore code before exact reconciliation; successful receipt must retain its publication | No submitted contention case covers refusal archival | D1 test_completion_f03_refusal_archival_serializes_exact_retry (both boundaries); D3 independent original reproduction with corrected contention oracle | pass — retry refused during cleanup, then completed/replayed with retained exact publication; prior fail F-03 corroborated repaired, no acceptance disposition |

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

- D1 exercises tracker plus code/config/task-source/untracked/evaluated-ignored/
  out-of-scope/index/HEAD drift, input tracker refresh, stale and boolean version
  requests, per-family evidence status refusal, missing/replaced underlying proof,
  conditional receipts and role/session collisions.
- D1 coherently replaces check log, execution and local digests; the old admitted
  acceptance cannot authorize that changed proof set. This is consistency and
  old-decision binding, not immutable storage against coordinated authority rewrite.
- D1/D3 cover concurrent completion and both refusal-cleanup windows. D3 observes
  actual lock contention, archival, fresh completion and exact replay; no successful
  upstream stage or decisive validation is mocked.
- D4 executes five real interruption boundaries and the next real occurrence.
  Every boundary confirms actor/controller process-group disappearance and pipe
  release. D2/D3 independently confirm child group and pipe cleanup. D1's archival
  and drift process cases assert group/pipe cleanup. Final process inspection is
  recorded below; no discovery fixture survives.
- D1 executes `Draft202012Validator` against produced completion and manifest
  records, with accepted valid instances and rejected bad digest, traversal path,
  correction_count=4, null known_issues, empty recording and mistyped tracker
  declaration controls. This is executable boundary evidence, not schema inspection.

## 5. Exact commands, current results and raw logs

All commands use the repository root and existing local dependencies. No network,
provider, real sbx, installation, privileged or destructive repository probe ran.
Logs are authoritative raw local evidence and remain at the exact /tmp paths.
Commands redirect stdout and stderr to the named log; no log was discarded.

| ID | Exact command (before redirection) | Raw log | Current evidence / limits |
|---|---|---|---|
| D1 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k completion -v` | `/tmp/T-005.2-discovery-03-targeted.log` | PASS: 22 tests, 51.159s, no skips; includes actual public journeys, new F-03 regression and executable schema controls |
| D2 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python /tmp/T-005.2-discovery-01-regressions.py Regressions` | `/tmp/T-005.2-discovery-03-prior-regressions.log` | PASS: two unchanged original reviewer regressions, 1.526s |
| D3 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python - <<'PY' [exact body below]` | `/tmp/T-005.2-discovery-03-archive-race.log` | PASS: one independent archival contention/retry reproduction, 0.837s; original successful-B intermediate oracle intentionally changed to contention refusal |
| D4 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python /tmp/T-005.2-discovery-01-lifecycle.py` | `/tmp/T-005.2-discovery-03-lifecycle.log` | PASS: five interruption/reconciliation/replay boundaries; actor/controller groups absent and pipes released |
| D5 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python /tmp/T-005.2-discovery-01-default.py` | `/tmp/T-005.2-discovery-03-default.log` | PASS: undeclared default tracker, conservative input refresh, actual public checks/collection/acceptance/completion |
| D6 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k test_acceptance_v09_mixed_budget_revision_and_eligibility_at_limit -v` | `/tmp/T-005.2-discovery-03-budget.log` | PASS: one test, 1.653s; accepted clone at count three is focused gate evidence, real later failure refuses completion/fourth correction |
| D7 | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p test_architecture.py` | `/tmp/T-005.2-discovery-03-architecture.log` | PASS: five tests, 0.147s; whole-repository CLEAN declared import policy, no debt baseline; not maintainability substitute |
| D8 | `python3 tools/check_contracts.py --root .` | `/tmp/T-005.2-discovery-03-contracts.log` | PASS: eight subsystems / 49 plan refs; structure only |
| D9 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_controller.py -k test_active_and_completed_tasks_refuse_revision -v` | `/tmp/T-005.2-discovery-03-revision.log` | PASS: one test, 0.051s |
| D12 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python tools/verify.py` | `/tmp/T-005.2-discovery-03-aggregate.log` | FAILED: seven checks / one failed; detailed current outcome below |

D2/D4/D5 original source is retained at its command path and reproduced in
prior durable discovery reports; those reports are continuation references,
not current result authority. D3 exact stdin body:

```python
from pathlib import Path
source=Path('/tmp/T-005.2-discovery-02-archive-race.py').read_text()
source=source.replace("self.assertEqual('completed',second['status'],second)","self.assertEqual('refused',second['status'],second)")
source=source.replace("print('RETRY:',tests.load_controller().complete_task(run,request),flush=True)","result=tests.load_controller().complete_task(run,request); self.assertEqual('completed',result['status'],result); durable=((run/'ledger.json').read_bytes(),(run/'completion.json').read_bytes()); self.assertEqual(result,tests.load_controller().complete_task(run,request)); self.assertEqual(durable,((run/'ledger.json').read_bytes(),(run/'completion.json').read_bytes())); print('RETRY: completed; exact replay preserves ledger/publication',flush=True)")
exec(compile(source,'/tmp/T-005.2-discovery-02-archive-race.py [corrected contention oracle]','exec'))
```

D10 used the exact retained-source/base64/SHA/index comparison command reproduced
in discovery-02 section 5 (the four stems remain baseline-01,
architecture-baseline-01, reviewer-01 and reviewer-architecture-01).
Independent current output: both original B inventories match HEAD, every retained
source decodes to its recorded digest; all four reports are complete, full_profile
true, errors empty. Reviewer R mismatches current index at acceptance_workflow.py,
completion_workflow.py, issue_recording.py and test_actor_operations.py. Supplemental
architecture R has no source mismatch. Prior architecture-map prose also differs.
RA-01–RA-22 were consumed as prior scoped dispositions, not refreshed review.
Producer correction comparisons do not satisfy reviewer-owned current comparison.
No general maintainability review or new metrics was performed by discovery.

D11 `git diff --cached --check`: passed, whitespace only. HEAD inspection with
`git show HEAD:skills/task-orchestrator/docs/code-organization-cleanup-plan.md`
shows the same missing task-map link; `git cat-file -e
HEAD:skills/task-orchestrator/docs/code-organization-cleanup-task-map.json`
returns 128, confirming the target is already absent in HEAD. This establishes
inheritance, not permission to waive the failed gate.

## 6. Aggregate-gate record

| Field | Current evidence |
|---|---|
| Exact command | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python tools/verify.py` |
| Status | **failed**, seven checks / one failed |
| Owner / stage | This independent correction discovery |
| Justification | All selected targeted adversarial probes finished clean before launch; 80 runnable rows corroborated, two stage-evidence rows have concrete non-gate blockers. No decisive current targeted failure suppressed this gate. |
| Ledger handling | Initial persistence of the reconciliation hit a six-versus-seven-column parser assertion; corrected immediately without adding or omitting any of the 82 frozen rows. The already-completed targeted evidence and blocker inventory were unchanged. No gate was copied from a previous producer. |
| Current result | Aggregate log summary and failure excerpt below |

```text
Ran 3 tests in 0.099s
OK
Ran 13 tests in 0.656s
OK
Ran 4 tests in 0.001s
OK
Ran 321 tests in 110.391s
FAILED (failures=1, skipped=20)
Ran 312 tests in 21.314s
OK (skipped=32)
contract registry OK: 8 subsystem(s), 49 indexed plan ref(s)
FAILED: /Users/mtrusov/work/skill-sources/personal-skills/.venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p 'test_*.py' -v
Verification: 7 checks, 1 failed
```

Current failure detail:

```text
FAIL: test_current_markdown_links_resolve (test_retrieval_surface.RetrievalSurfaceTest.test_current_markdown_links_resolve)
```

Current aggregate: 653 tests across five suites, 600 passed, 52 skipped, one failure.
Orchestrator: 321 tests, one inherited failure and 20 macOS containment skips; root:
312 tests, 32 optional analyzer skips. Other suites ran 3, 13 and 4 tests successfully.
Installed profile drift check matched all 112 compared paths.

The failed retrieval test is inherited and outside authorized official-plan edits.
Documentation/foundation owner owes that correction under its own scope; native
verification owner must rerun the aggregate afterward. Containment/analyzer skips
are unqualified behavior, not passes. No live/provider/sbx or first-useful-sbx
claim is made. Discovery's aggregate does not waive conditional-stage native duties.

## 7. Scope, exact status and identities

Correction-02 recorded two unstaged Python corrections over an older index.
At this invocation those corrections and narratives have been staged: recorded
old index identity is historical, not silently treated as current. All index blobs
were independently compared with worktree bytes, and current correction-02 source
SHA-256 values match its final declared corrected values. The initial index and
all reviewed working files are preserved throughout discovery.

Exact pre-report `git status --short --untracked-files=all`:

```text
M  README.md
M  docs/contracts/index.json
M  docs/contracts/task-orchestrator.json
M  skills/task-orchestrator/SKILL.md
A  skills/task-orchestrator/assets/completion.schema.json
M  skills/task-orchestrator/assets/task-manifest.schema.json
A  skills/task-orchestrator/docs/tasks/T-005.2/correction-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/correction-02.md
A  skills/task-orchestrator/docs/tasks/T-005.2/implementation.md
A  skills/task-orchestrator/docs/tasks/T-005.2/preflight.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-02.md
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

| Staged path | Index blob | Worktree blob | SHA-256 |
|---|---|---|---|
| `README.md` | `9627d7033a8b6c0aa81d7fb787124a8a900ff03d` | `9627d7033a8b6c0aa81d7fb787124a8a900ff03d` | `f0d801d51a802318fc80914bc04454016dd4c6d7ead1e96d91cfe03167315a29` |
| `docs/contracts/index.json` | `ca5463cae8f2efbbed05eb80adefea8d08e0271e` | `ca5463cae8f2efbbed05eb80adefea8d08e0271e` | `50962bfe745bcf9c954c865da43541591a9fd87c013e8245e776b86ed9f3ebe8` |
| `docs/contracts/task-orchestrator.json` | `bf7aa31a99eace439ac4d22092251055e9aebe4e` | `bf7aa31a99eace439ac4d22092251055e9aebe4e` | `1a51d37d3db51bf016a59bce7dfcb0dd8db94611ac2bee44eae5fac19241f092` |
| `skills/task-orchestrator/SKILL.md` | `03d96b9635fb08d061b670f0a115ddbbd534a9e3` | `03d96b9635fb08d061b670f0a115ddbbd534a9e3` | `60149a503482172a2973bc9e8860411ed2b91c0250bc48d6edeb39ed7be2d510` |
| `skills/task-orchestrator/assets/completion.schema.json` | `0debb3d9c181b5fbf1d8a25e5b45e34b67efb744` | `0debb3d9c181b5fbf1d8a25e5b45e34b67efb744` | `8e253f0e579536e37360362933f1a318087ffa321a1d963938e36e5ff6649245` |
| `skills/task-orchestrator/assets/task-manifest.schema.json` | `f797a15d6b0e11c2d863e9842ed98e858240ff93` | `f797a15d6b0e11c2d863e9842ed98e858240ff93` | `786ad785e6c9750b7f74cedc8374df0cf795721b74d402a5f0284833fdc3661d` |
| `skills/task-orchestrator/docs/tasks/T-005.2/correction-01.md` | `96b7414864743b1f19859263c37db63081427ee7` | `96b7414864743b1f19859263c37db63081427ee7` | `131b5fcb18b1a0bb001ce1167f7b6031a67ee3ae897c69a4206de5e9a6f0521d` |
| `skills/task-orchestrator/docs/tasks/T-005.2/correction-02.md` | `4a6fd2d5c5cdb7b24bb5a9c08b971fee657c75f7` | `4a6fd2d5c5cdb7b24bb5a9c08b971fee657c75f7` | `f195112606804887e5c1cf130e0c89bd5b3da452b62f174e9ac2ac53fb4e0410` |
| `skills/task-orchestrator/docs/tasks/T-005.2/implementation.md` | `b7b81fa07106ed654671f212b691250ac0d14d44` | `b7b81fa07106ed654671f212b691250ac0d14d44` | `e2e59d68535dbf7384e2cd6fc9efe428e249f29bf44cf02408120f7d54cc9481` |
| `skills/task-orchestrator/docs/tasks/T-005.2/preflight.md` | `f047929acf9bc103baecf774a2ff84a17281718e` | `f047929acf9bc103baecf774a2ff84a17281718e` | `20dfbc6b9e014e27daa8d51a22c42de24406e50fb244ea578edc802a4410fed5` |
| `skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-01.md` | `4bbdc0ae9a1de3091ea1c8255832ea06a57abf0c` | `4bbdc0ae9a1de3091ea1c8255832ea06a57abf0c` | `493c160a1d7951f0a0a7c318d4e6ed27ec5c8e9481c797e95ab986a93acb320a` |
| `skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-02.md` | `230db26851bfa7b76998c00df04d0852ce39b8ab` | `230db26851bfa7b76998c00df04d0852ce39b8ab` | `5b915384f93e32decc6b07eaa4794ca1b658fe5d1587f1e03d4ced0aa757784b` |
| `skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-01.md` | `e6b8c65a0623e100414bafe6f9b8c34fa56c876d` | `e6b8c65a0623e100414bafe6f9b8c34fa56c876d` | `6ccf757941a7114da571de892beded56a028406c1b5bbd119634478e68f5cc4e` |
| `skills/task-orchestrator/docs/tasks/T-005.2/verification.md` | `dd062b1cd7025272f2064869fe67fffc8ff29b5c` | `dd062b1cd7025272f2064869fe67fffc8ff29b5c` | `f43c3a2920469c9ead6f88c5bc7e2a11ba9a0da363a7d16ad96c3f24273ece50` |
| `skills/task-orchestrator/docs/tasks/T-005/controller-contract.md` | `ff90ccd492af77ff1606b522b49ec102d7013314` | `ff90ccd492af77ff1606b522b49ec102d7013314` | `67b0c7a50ddc17f1df62a91df88ed19a3aa4d21fef57aa6f6ba48ae532550447` |
| `skills/task-orchestrator/references/architecture-map.md` | `f0249cbe6605f0f887830121844d1e45bbeb63c6` | `f0249cbe6605f0f887830121844d1e45bbeb63c6` | `7477d455b00c70717dcd3f914e6c8a81ebe4b017212083178ad919b962e1077f` |
| `skills/task-orchestrator/references/index.md` | `7d047f40427a1fd6098bf85674fe240b8b4e7e39` | `7d047f40427a1fd6098bf85674fe240b8b4e7e39` | `98041d6b5d64012706e03c337afa76f2547b4260e3ca2925805d5035ee0e9a75` |
| `skills/task-orchestrator/references/operator-guide.md` | `ceeb88db82cec65da2ccaee75a329818116067ce` | `ceeb88db82cec65da2ccaee75a329818116067ce` | `dde009a938f44d2f1f13374a4dc37ca8d51883271216087f35ab812d411925eb` |
| `skills/task-orchestrator/scripts/acceptance_workflow.py` | `985a4f74f098a522cce8cf2bd088584e79cac81b` | `985a4f74f098a522cce8cf2bd088584e79cac81b` | `1cceff257482a66550eaa5d1fc2b9f03d021417fa5c5e19c6844617d668c90e4` |
| `skills/task-orchestrator/scripts/actor_lifecycle.py` | `2c90b8168721439bdaff4eef65a025e09a2e6665` | `2c90b8168721439bdaff4eef65a025e09a2e6665` | `ce5feebcee45acb84531f2c94ef59471873f142e9fb462cfa60a97720ce49c4f` |
| `skills/task-orchestrator/scripts/candidate_checks.py` | `ca10ce6a26247a150d4df809d002c34161167310` | `ca10ce6a26247a150d4df809d002c34161167310` | `65e05a8580312dd0ce99df91bfe8814de094a14697ccc10cad15060c01fa2dc0` |
| `skills/task-orchestrator/scripts/completion_workflow.py` | `080a04ad31a69530785711b0b9e6777c4f37f17a` | `080a04ad31a69530785711b0b9e6777c4f37f17a` | `55d2a6b820a95678562ce54dabdb7245b92d615e22d8ad3aa5203cb230f74bdc` |
| `skills/task-orchestrator/scripts/controller.py` | `2adcd5e0a19de306dfd03568316711a0a13570a3` | `2adcd5e0a19de306dfd03568316711a0a13570a3` | `c2f98b9a6999598ee91345c8deb8d057e07033a8247851eb7e4f88807c74f6be` |
| `skills/task-orchestrator/scripts/input_revision.py` | `bc57253b7aa22edaf65b29279c75127a7201bae5` | `bc57253b7aa22edaf65b29279c75127a7201bae5` | `1b04919f336bc712841680df41b2aa51aa4dfed69516a1b986d3bc77901b5b31` |
| `skills/task-orchestrator/scripts/issue_recording.py` | `55942d2e67ca021fd7ad94b9ee4dd9edbcb6862b` | `55942d2e67ca021fd7ad94b9ee4dd9edbcb6862b` | `b8169567d100cd7c2851a74cd942e38debf10b02ed0bb6cbb7d869b8933b1232` |
| `skills/task-orchestrator/scripts/ledger.py` | `b0877ad9a370b770e78c2e9d653d4ca26583040c` | `b0877ad9a370b770e78c2e9d653d4ca26583040c` | `d5c1ee1e357b76827c9ff813df462bd1733435acfca893cd7b886c94f592bc63` |
| `skills/task-orchestrator/scripts/operation_scheduling.py` | `4ff620b6d90b0bf37502fb7f7737326318b5dce4` | `4ff620b6d90b0bf37502fb7f7737326318b5dce4` | `cb95b56077f0162fb433b1c66e0718fd4b3819168ee84560db725bd64ec7b8fd` |
| `skills/task-orchestrator/scripts/review_collection.py` | `cfca07e7ed3020428f39652a54d9362570160ac6` | `cfca07e7ed3020428f39652a54d9362570160ac6` | `163a6ddd903f42e3b547d450dd820c1275f40838f3feebeec3584887c5db6bdf` |
| `skills/task-orchestrator/scripts/run_authority.py` | `6061d6bcf9a48522d87fbb7cdcb2ae666d2d10dc` | `6061d6bcf9a48522d87fbb7cdcb2ae666d2d10dc` | `840bb5c925d9a2555d146e944487433e8f173bd43b2c4caef6abbd15dacf3154` |
| `skills/task-orchestrator/scripts/task_manifest.py` | `a70c867d5a9f0c6f8a7ec501d7c8ef96d18c7ea7` | `a70c867d5a9f0c6f8a7ec501d7c8ef96d18c7ea7` | `8232e50eada5d8107f699d4fe887fc195019ea9e118e1896ecfd03f87bfd69b8` |
| `skills/task-orchestrator/tests/test_actor_operations.py` | `f75bd1b87d5ed52ac54bb473733a64b8aae6d3e3` | `f75bd1b87d5ed52ac54bb473733a64b8aae6d3e3` | `73591c03f7671b2acd51cffe115228de52ae86ad17a0f828468e407f0f1a9791` |
| `skills/task-orchestrator/tests/test_controller_state.py` | `13f7f698eedf1845bc8de95162d113e3f79f45aa` | `13f7f698eedf1845bc8de95162d113e3f79f45aa` | `a7186afe00164367c29a5041b89cc2f176831e9d926d4e5e95b1ea387164dde7` |
| `tests/test_architecture.py` | `dfd9aef3ed93878f2d5f72240a821e8055e0c068` | `dfd9aef3ed93878f2d5f72240a821e8055e0c068` | `3341fd63f76b95925b9fbe7f890fe0b6ea191aef5f6eba864c8a175bd3584c26` |

Exact post-report status (checked after the single write):

```text
M  README.md
M  docs/contracts/index.json
M  docs/contracts/task-orchestrator.json
M  skills/task-orchestrator/SKILL.md
A  skills/task-orchestrator/assets/completion.schema.json
M  skills/task-orchestrator/assets/task-manifest.schema.json
A  skills/task-orchestrator/docs/tasks/T-005.2/correction-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/correction-02.md
A  skills/task-orchestrator/docs/tasks/T-005.2/implementation.md
A  skills/task-orchestrator/docs/tasks/T-005.2/preflight.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-01.md
A  skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-02.md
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
?? skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-03.md
```

Only the new discovery-03 entry may differ. No production/test/schema/plan,
existing report, user artifact, tracker, registry or index was changed. Probe
sources/logs and frozen inventories are outside the repository. This report
applies to the pre-write bytes, excluding itself.

## 8. Outstanding work and residual risk

| Row / duty | Reason | Owner / next action |
|---|---|---|
| STAGE-MAINT | Prior numbered maintainability report and reviewer comparison predate corrections to production and significant tests/harness; four measured source mismatches remain | Fresh maintainability reviewer compares current corrected scope against original B; preserve RA-01–RA-22 and update affected rationale/native proof |
| STAGE-REG | Staged registry/index pass structure, but no designated updater producer/stage submission exists; correction-02 explicitly retains duty | Designated registry updater after maintainability reconciles delivered durable interfaces and affected reference authorities |
| Inherited native failure | Missing cleanup task-map target fails current aggregate and was absent in HEAD | Documentation/foundation correction owner under separate scope; native verification owner reruns gate; separate acceptance owns disposition |
| Qualification limits | Scripted local roles do not prove semantic judgment, provider/model identity, enforced edit isolation, real sbx, power-loss recovery or live usability | T-006 / separately authorized live proof owner; no new discovery row invented |

No runnable verification scenario remains unchecked. Two conditional rows remain
blocked, so the report is explicitly partial. This call neither executes nor
launches any subsequent stage.

## 9. Route and continuation

First outstanding stage is fresh affected maintainability review, then designated
registry synchronization, fresh discovery for corrected/current stage evidence,
and separate acceptance. Native documentation failure remains its owner's duty
and cannot be erased by this route.

Hand the next consumers brief r1, verification r1, preflight/context, accepted
T-005.1 result/contract, parent T-005 contract, current scoped diff, this report,
both prior discovery reports, prior maintainability report, all correction
submissions, original B/comparisons, every blocked row and exact reviewer
regression commands/sources/logs. Installed named skills remain distinct from
editable source, and current report evidence is local scripted qualification only.

Discovery continuation:
- Iteration / current byte identity: 03; HEAD 8a4bb7748bcf54dfe51bab36b4380b78df4becc8; staged binary diff SHA-256 fa300e3cd7fe7f8ac9d66481e553ede9fc6899870608bc50f1f053e485a8bee8; 33 staged index/worktree matches.
- Coverage rows: V-01 = pass (current finite probe/static trace); V-02 = pass (current finite probe/static trace); V-03a = pass (current finite probe/static trace); V-03b = pass (current finite probe/static trace); V-03c = pass (current finite probe/static trace); V-03d = pass (current finite probe/static trace); V-03e = pass (current finite probe/static trace); V-03f = pass (current finite probe/static trace); V-03g = pass (current finite probe/static trace); V-03h = pass (current finite probe/static trace); V-03i = pass (current finite probe/static trace); V-03j = pass (current finite probe/static trace); V-04a = pass (current finite probe/static trace); V-04b = pass (current finite probe/static trace); V-04c = pass (current finite probe/static trace); V-04d = pass (current finite probe/static trace); V-04e = pass (current finite probe/static trace); V-05a = pass (current finite probe/static trace); V-05b = pass (current finite probe/static trace); V-05c = pass (current finite probe/static trace); V-05d = pass (current finite probe/static trace); V-05e = pass (current finite probe/static trace); V-05f = pass (current finite probe/static trace); V-05g = pass (current finite probe/static trace); V-05h = pass (current finite probe/static trace); V-05i = pass (current finite probe/static trace); V-05j = pass (current finite probe/static trace); V-05k = pass (current finite probe/static trace); V-05l = pass (current finite probe/static trace); V-05m = pass (current finite probe/static trace); V-05n = pass (current finite probe/static trace); V-06a = pass (current finite probe/static trace); V-06b = pass (current finite probe/static trace); V-06c = pass (current finite probe/static trace); V-06d = pass (current finite probe/static trace); V-07a = pass (current finite probe/static trace); V-07b = pass (current finite probe/static trace); V-07c = pass (current finite probe/static trace); V-07d = pass (current finite probe/static trace); V-07e = pass (current finite probe/static trace); V-07f = pass (current finite probe/static trace); V-07g = pass (current finite probe/static trace); V-07h = pass (current finite probe/static trace); V-07i = pass (current finite probe/static trace); V-07j = pass (current finite probe/static trace); V-07k = pass (current finite probe/static trace); V-07l = pass (current finite probe/static trace); V-07m = pass (current finite probe/static trace); V-07n = pass (current finite probe/static trace); V-08a = pass (current finite probe/static trace); V-08b = pass (current finite probe/static trace); V-08c = pass (current finite probe/static trace); V-08d = pass (current finite probe/static trace); V-08e = pass (current finite probe/static trace); V-08f = pass (current finite probe/static trace); V-09a = pass (current finite probe/static trace); V-09b = pass (current finite probe/static trace); V-09c = pass (current finite probe/static trace); V-09d = pass (current finite probe/static trace); V-09e = pass (current finite probe/static trace); V-09f = pass (current finite probe/static trace); V-09g = pass (current finite probe/static trace); V-10a = pass (current finite probe/static trace); V-10b = pass (current finite probe/static trace); V-10c = pass (current finite probe/static trace); V-10d = pass (current finite probe/static trace); V-10e = pass (current finite probe/static trace); V-10f = pass (current finite probe/static trace); V-10g = pass (current finite probe/static trace); V-11a = pass (current finite probe/static trace); V-11b = pass (current finite probe/static trace); V-11c = pass (current finite probe/static trace); V-11d = pass (current finite probe/static trace); V-12a = pass (current finite probe/static trace); V-12b = pass (current finite probe/static trace); V-12c = pass (current finite probe/static trace); V-12d = pass (current finite probe/static trace); DISC-PUB = pass (current finite probe/static trace); DISC-CRLF = pass (current finite probe/static trace); STAGE-MAINT = blocked (current conditional producer proof missing); STAGE-REG = blocked (current conditional producer proof missing); DISC-ARCHIVE = pass (current finite probe/static trace).
- Finding IDs: F-01 prior P1, F-02 prior P2, F-03 prior P1; current triggers pass, no acceptance disposition; no new finding.
- Finding/scenario continuity: V-09e/V-10d/V-10e/V-12b/DISC-ARCHIVE previously failed F-03, now current D1/D3 pass. DISC-PUB/DISC-CRLF retain current D1/D2 pass. STAGE-MAINT/STAGE-REG remain blocked with reasons above. Correction owner=implementer; evidence owners=this discovery for tested bytes, fresh maintainability reviewer and designated registry updater for stage gaps, native owner for inherited failure; decision owner=separate acceptance. Influenced siblings are explicit in section 2.
- Preparation/context: T-005.2 brief r1, verification r1, preflight.md recorded decision context; accepted T-005.1 result/contract; parent T-005/controller-contract.md; implementation and correction-01/02; prior numbered reports and original B/reviewer comparisons.
- Reviewer regressions: D2 unchanged original publication/CRLF script; D3 original archive-race source plus exact contention-oracle transform above; D4 lifecycle and D5 default sources; exact commands/logs in section 5; D1 maintained F-03 two-boundary test. No repository regression path added.
- Aggregate gate: current independent correction-discovery D12 FAILED, `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python tools/verify.py`; inherited missing documentation target; current targeted probes clean; skips unqualified.
- Next: fresh affected task-maintainability-review against original B, then designated task-contract-registry-updater, fresh task-review-discovery, separate task-acceptance-review; retain inherited native failure with its owner.
