# Task Review Discovery Report: T-005.2 — Recording and exact completion

| Field | Value |
|---|---|
| Producing stage | task-review-discovery; independently authored review |
| Coverage completeness | **partial** — registry stage has no supplied producer/stage evidence; findings require correction. All 77 supplied journey/finite-case IDs have dispositions below. |
| Discovery iteration | first discovery pass; no earlier discovery report in this package |
| Created at | 2026-11-16T19:42:08.114116+00:00 |
| Repository root | /Users/mtrusov/work/skill-sources/personal-skills |
| Durable report path | skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-01.md |
| Task brief | skills/task-orchestrator/docs/tasks/T-005.2/brief.md, revision 1 |
| Verification design/context | skills/task-orchestrator/docs/tasks/T-005.2/verification.md, revision 1; preflight.md decision context; parent T-005 brief/contract; accepted T-005.1 result and contract |
| Current submission | skills/task-orchestrator/docs/tasks/T-005.2/implementation.md: READY_FOR_REVIEW; native aggregate explicitly failed on inherited missing documentation target |

Evidence only: no acceptance verdict, approved deferral or advancement. This report applies to the identified staged bytes, does not review or authenticate itself, and requires a fresh discovery report after corrections. User requested staged-data discovery; early evidence gathering does not close the outstanding registry stage.

## 1. Discovery provenance

This fresh session authored none of the reviewed production, test, schema or policy bytes. Independent evidence authority: yes. The only repository write in this session is this new report. Temporary probes reuse existing fixture builders and alter disposable task repositories only. Active installed skill: `.agents/skills/task-implementation-flow/task-review-discovery/SKILL.md`; test evidence authority: `.agents/skills/testing-discipline/SKILL.md`. No source substitution, installation refresh or delegation.

HEAD: `8a4bb7748bcf54dfe51bab36b4380b78df4becc8`. Staged binary diff SHA-256: `4c4477efb171cd4bcecf110bcc873e4fafb3553779ed25640494b3214173ff45`. All staged executable/schema/test files match working bytes and remained unchanged throughout discovery. Initially README, registry and a map correction were unstaged and excluded. During report preparation another workspace participant staged these plus the existing maintainability report: 25 original index paths became 29, with one map blob changed. The new README/registry/map deltas were then statically inspected as supplemental current references. Their producer/stage evidence is still not supplied. The initial frozen scope remains in /tmp/T-005.2-discovery-01-scope.json; final scope is /tmp/T-005.2-discovery-01-scope-final.json. No runtime requalification is inferred from staging alone.

## 2. Confirmed findings

### F-01 [suggested P1] Completion publishes stale proof when evaluated files change after final validation

| Field | Evidence |
|---|---|
| Location | skills/task-orchestrator/scripts/completion_workflow.py:211–229; publication at line 218 |
| Trigger | Publicly produce the corrected accepted V-02 candidate and record its approved issue. In a real second controller process, pause the storage publication boundary for completion.json after completion_context returns. Change product.py to `def calculate(x): return 99` in the disposable repository, then release publication. No ledger, authority, decision or success proof is forged. |
| Observed consequence | complete_task returns `completed`, creates completion.json, persists run state `completed` and accepts the selected task although current code fails the accepted calculate(2)==4 requirement. Immediately calling status_run reports `Candidate is stale`; the terminal ledger and publication already exist. |
| Evidence | D4; /tmp/T-005.2-discovery-01-adversarial.log and regressions-focused.log. The assertion expecting refusal fails with actual `completed`. Child/group absence and closed inherited pipes confirmed. The wrapper synchronizes the real storage boundary and delegates actual publication; it does not replace gate logic or fabricate success. |
| Affected AC | AC-02, AC-03, AC-04, AC-05; INV-001/003 exact-current candidate and concurrent drift refusal |
| Broken invariant | A final current-candidate validation is followed by an unprotected publication/state-persistence window. RunCommandLock serializes coordinators but does not exclude task-tree edits. A simultaneous tracker update cannot make changed evaluated code complete on prior proof. |
| Credible sibling surface | HEAD/index changes, configured-check or frozen task-source changes, evaluated ignored/untracked input drift, tracker changes after validation, and retained-proof changes during publication/reconciliation share this window. The reproduced code case does not establish these siblings as independently tested. |
| Smallest corrective direction | Bind publication and terminal-state persistence to one stable workspace/proof snapshot or enforced mutation boundary, detect changes during the transaction and preserve a non-completed, inspectable reconciliation route on drift. Cover the publication/persistence windows, rather than adding a product.py-specific check. |

The existing C09C recording test changes code and kills the paused recording process, then invokes completion; it proves refusal when drift already exists at the next gate. C10 pauses publication but does not change the workspace before allowing publication. Neither detects this live final-publication window.

### F-02 [suggested P2] An unchanged CRLF Markdown tracker cannot record an approved issue

| Field | Evidence |
|---|---|
| Location | skills/task-orchestrator/scripts/acceptance_workflow.py:62; issue_recording.py:64–88; completion_workflow.py:179–183 |
| Trigger | Before run initialization, commit the existing unrelated Markdown tracker using CRLF line endings. Produce the entire public corrected V-02 journey with this tracker declared in scope, format markdown, and both input flags false. Call record_issues with its exact current acceptance request. |
| Observed consequence | Recording refuses `Tracker history changed; reconcile stored recording without overwriting it` even though the stored tracker is unchanged from the accepted candidate. Completion refuses missing exact recording. The approved bounded issue cannot be recorded through the supported path. |
| Evidence | D5; /tmp/T-005.2-discovery-01-crlf.log confirms unchanged actual bytes, and regressions-focused.log asserts actual `refused` versus expected `recorded`. The matching LF public journey succeeds in D1 C02. |
| Affected AC | AC-01, AC-05, AC-06; additive supported Markdown recording without migration or unrelated history changes |
| Broken invariant | acceptance_context captures raw SHA-256 but reads content with universal newline translation. record_issues reconstructs the before-bytes using content.encode(), which loses CRLF. The exact comparison therefore reports unrelated history drift for an unchanged valid Markdown file. |
| Credible sibling surface | Repository-declared custom Markdown paths, mixed LF/CRLF content, lone CR newlines, interrupted recording retries and existing managed issue blocks all consume the same text snapshot/reconstruction boundary. These variants were not independently executed. |
| Smallest corrective direction | Preserve the original stored representation across the acceptance snapshot and additive reconstruction; compare consistent byte identities and retain unrelated content/line endings. Treat supported Markdown representation consistently across recording, validation and retry rather than special-casing the default path or silently converting the tracker. |

## 3. Completeness ledger

The ledger was selected from all V-01/V-02 journeys, 75 explicit verification child rows, finite-risk families and the current scoped diff before selecting aggregate work. Submitted evidence is a claim. D1–D12 are this reviewer's current executions/static traces. Negative fixtures are controlled invalid upstream states; only the successful journey prefixes prove successful stage production. PASS means the explicit bounded case below, not every sibling or overall acceptance.

Shared setup/oracle: disposable Git repository and external run; real preflight/implementation processes write defective calculate behavior, actual command fails, an authorized correction changes code, repeated actual checks pass, fresh observed collection reruns the check and a separate observed acceptance session admits its decision. Compare actual files, HEAD/index/status, ledger version/count/history, retained proof and absence/presence of completion. Mutations are restored between negative cases. Fixture roles prove local wiring, not semantic judgment or isolation. Exact selector commands are D1 with `-k SELECTOR`; the submission's keys resolve in section 5.

| Row ID | AC/invariant or explicit case | Expected oracle | Setup | Submitted evidence | Independent current evidence | Result/reason |
|---|---|---|---|---|---|---|
| V-01 | AC-03/04/05; no deferral | Correct real failure, publish/replay once; no tracker/commit/dependency release | Public failing/corrected journey | C01 | D1 C01; unchanged HEAD, count/history, blocked successor | pass — normal exact journey |
| V-02 | AC-01/02/05; approved issue | Validate actual recording; preserve acceptance/history; complete once | Independent public issue journey, LF tracker | C02 | D1 C02/C05N; actual missing-newline product observation and unchanged acceptance | pass — LF public control; CRLF sibling fails separately |
| V-03a | Receipt claims success but the tracker or approved entry is absent | Block completion; retain `accept` and identify missing recording. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: selectors C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-03b | Actual recording write fails | Block completion; retain the failure/next action and the approval; no partial record is treated as valid. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: selectors C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-03c | Stored entry belongs to another task | Reject the provenance mismatch. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: selectors C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-03d | Stored entry names another review/decision | Reject the approval mismatch. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: selectors C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-03e | Stored entry names another finding | Reject the finding mismatch. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: selectors C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-03f | Retry assigns a different stable ID or duplicates the approved issue | Reject recording as proof for this approval; do not replace retained ID/history. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: selectors C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-03g | Stored record omits required disposition information | Block completion. Exercise each information group listed in V-02 step 2 independently; identify the missing group in evidence. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: selectors C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-03h | Tracker content changes after a previously valid receipt | Revalidate actual bytes and decision binding; changed recording cannot pass on the old receipt. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: selectors C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-03i | Recording replaces acceptance provenance or deletes prior history | Reject it as valid recording; preserve controller-admitted history. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: selectors C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-03j | Entry broadens the approved effect, consumers or deferral rationale | Reject the changed disposition; the coordinator cannot grant broader acceptance. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. | D1: selectors C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-04a | No tracker is declared; record in the installed default | Validate `docs/known-issues.md`; do not require a JSON tracker. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02, C05N: Default Markdown path; both existing and absent tracker controls. | D8: no tracker declaration, real default recording, fresh checks/collection/acceptance, then completion. | pass — for the explicit finite case; added sibling failures remain separate |
| V-04b | Repository declares a supported different path/format; record there | Validate the declared stored record and history; do not create a second default tracker or migrate its format. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C04: Declared nondefault Markdown path succeeds; unsupported format refuses without migration. | D1: selectors C04; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-04c | Coordinator proposes an undeclared or out-of-scope tracker path | Refuse the write/exception; do not widen scope or complete. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C04, C06: Out-of-scope recording refuses; only explicit owner-bound revision can add scope. | D1: selectors C04, C06; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-04d | Collector or acceptance actor proposes a tracker write or new deferral authority | It gains no recording/write authority; its assignment remains non-writing. A role claim cannot substitute for coordinator recording and validation. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02; existing acceptance unsupported-claim cases: Actual stored reviewer prompts prohibit tracker writes, assignments deny writes; actor result schema admits no recording authority. Assignment boundary only, not enforced YOLO isolation. | D1: selectors C02; existing acceptance unsupported-claim cases; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-04e | Recording claims to waive a required check or unresolved material risk | No waiver or completion authority is created; route the unresolved obligation to its owner. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D; existing acceptance disposition-policy matrix: Non-accept/unresolved duties refuse final gate; admission rejects required-check/material-risk waivers. | D1 C07D plus D3: actual admission rejects known-issue requirement/material-risk waivers. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05a | Only the authorized non-input tracker is first created | Separately validate recording and preserve otherwise current evidence; complete once as in V-02. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05N: Public accepted prefix, first tracker creation, CLI recording/retry/completion succeeds once. | D1: selectors C05N; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05b | Only an existing authorized non-input tracker is updated | The same bounded exception applies; prior entries/history remain. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Public accepted prefix, existing tracker updated additively with one stable ID and exact unrelated history. | D1: selectors C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05c | Tracker is an implementation input | Old affected evidence is not current; require fresh affected evidence before completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05I: Actual product or configured command reads tracker. Old proof refuses; fresh public affected checks/collection/acceptance recover and complete. | D1: selectors C05I; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05d | Tracker is a configured-check input | Old affected check/review evidence is not current; recording alone cannot complete. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05I: Actual product or configured command reads tracker. Old proof refuses; fresh public affected checks/collection/acceptance recover and complete. | D1: selectors C05I; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05e | Tracker plus an evaluated code file changes | Refuse completion on the old candidate; tracker handling does not hide code drift. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: selectors C05; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05f | Tracker plus configured-check/configuration bytes changes | Require current affected evidence; no completion on the former proof. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: selectors C05; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05g | Tracker plus another visible untracked input changes | Reject old-candidate completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: selectors C05; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05h | Tracker plus index state changes | Reject old-candidate completion, even if worktree code bytes still match. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: selectors C05; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05i | Tracker plus HEAD changes | Reject old-candidate completion, even if worktree bytes still match. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: selectors C05; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05j | Tracker plus frozen task-input/source-document bytes changes | Reject stale authority/evidence; use the authorized revision route if applicable. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: selectors C05; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05k | Tracker plus an out-of-scope task-tree path changes | Reject scope drift; do not absorb it into recording. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: selectors C05; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05l | Only tracker bytes change, but the approved disposition is altered | No tracker exception; reject changed recording under V-03j. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C02: Changed approved field values and broadened disposition refuse stored-record validation. | D1: selectors C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05m | Tracker plus an explicitly evaluated ignored input changes | Reject old-candidate completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. | D1: selectors C05; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-05n | Only irrelevant ignored generated output changes | Preserve inherited exclusion behavior; otherwise valid completion remains possible. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05: Irrelevant ignored generated file permits exact completion. | D1: selectors C05; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-06a | Apply the authorized revision at a safe, non-completed boundary | Change input identity/version; clear readiness and affected candidate/check/collection/acceptance eligibility; retain history and count. Require fresh preflight and affected evidence before completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C06: Real owner-bound revision adds tracker scope before implementation, invalidates readiness, then fresh public stages record and complete without resetting history/count. | D1: selectors C06; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-06b | Attempt retroactive scope widening without approved revision | Refuse unchanged; old evidence cannot be relabeled current. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C04, C06: Direct out-of-scope path check refuses; no recording request can widen frozen scope; positive revision is explicit. | D1: selectors C04, C06; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-06c | Revise while an operation is active or unknown | Refuse unchanged; uncertainty does not permit a new writer. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09; inherited input-revision guards: Real live operation prevents revision; existing revision suite covers reserved/unknown ownership. | D1 C09 live guard plus D9 reserved/running/unknown byte-preserving revision refusal. | pass — for the explicit finite case; added sibling failures remain separate |
| V-06d | Revise with stale expected version | Refuse unchanged under inherited revision semantics. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C06: Stale owner-bound revision refuses byte-for-byte unchanged. | D1: selectors C06; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07a | Required preflight evidence is absent or no longer current | No completion; expose the missing/current-readiness action. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: selectors C07; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07b | Required implementation terminal evidence is absent or invalid | No completion; an implementation success label is insufficient. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: selectors C07; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07c | Required check evidence is failed | No completion; retain failed product evidence and bounded recovery route. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: selectors C07; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07d | Required evidence is stale | No completion on the former candidate/authority. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: selectors C07; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07e | Required evidence is blocked | No completion; retain the blocker and precise owner action. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: selectors C07; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07f | Required evidence is inconclusive | No completion; unresolved proof remains unresolved. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: selectors C07; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07g | Required evidence is missing/not-run or a required stage is omitted | No completion; weaker profile/actor claims cannot remove the stage. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07: Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. | D1: selectors C07; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07h | Collection coverage/rerun is missing or failed | No completion; an ordinary implementer check is not independent collection. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07, C08; inherited collection coverage/rerun cases: Missing/failed collection evidence and missing/replaced actual rerun/execution/log refuse; existing admission coverage cases retain their evidence limit. | D1: selectors C07, C08; inherited collection coverage/rerun cases; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07i | Collector provenance reuses a product producer or is invented | No completion; validate observed ownership/session records. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07C: Coherent changed observed collector receipt/ledger reuses producer session; final gate refuses. Invented observation also refuses. | D1: selectors C07C; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07j | Acceptance is absent or action is `correct`, `missing_evidence` or `blocker` | No completion. Exercise each non-accept action; retain its existing route. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D: Real separately admitted correct/missing_evidence/blocker decisions cannot complete. | D1: selectors C07D; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07k | Acceptance session matches implementation, correction, collection or another prohibited prior session | No completion. Exercise each relationship using the observed record, not only actor claims. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07S: Change acceptance observed terminal/ledger/decision coherently to each prior observed actor session; final gate refuses all relationships. | D1: selectors C07S; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07l | A required conditional review or its referenced proof is absent/stale | No completion; a claimed receipt cannot remove maintainability/registry duties. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07C: Both required conditional-stage receipts and underlying evidence individually missing/replaced refuse. | D1: selectors C07C; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07m | An unresolved finding, blocker or unfinished required duty remains | No completion; an `accept` label or known issue cannot erase it. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07S, C07D; inherited acceptance policy matrix: Unresolved finding/current-ledger mismatch and unfinished non-accept decisions refuse; missing proof is not a known issue. | D1: selectors C07S, C07D; inherited acceptance policy matrix; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-07n | Run/task/input/policy/flow/candidate identity differs from the current accepted binding | No completion. Vary each identity independently. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07, C09: Individually vary run/input/policy/flow/candidate identities and wrong task/request references; no publication or state mutation. | D1: selectors C07, C09; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-08a | Candidate record or evaluated workspace identity | Refuse stale/mismatched candidate completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1: selectors C08, C07C, C08R; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-08b | Check result, execution record or stdout/stderr log | Refuse invalid retained check evidence. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1: selectors C08, C07C, C08R; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-08c | Collection report, collector rerun, rerun execution or rerun log | Refuse invalid independent evidence. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1: selectors C08, C07C, C08R; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-08d | Admitted decision or its referenced required proof | Refuse invalid acceptance; raw actor output cannot replace the admitted decision. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1: selectors C08, C07C, C08R; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-08e | Required conditional-stage receipt or its evidence bytes | Refuse invalid conditional proof. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1: selectors C08, C07C, C08R; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-08f | Referenced terminal/observed-role proof | Refuse unestablished terminality/provenance despite a complete result file. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C08, C07C, C08R: Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. | D1: selectors C08, C07C, C08R; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-09a | Complete while a reserved or running actor owns the slot | Refuse completion; do not launch a successor or change count. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09: Actual reserved/running actor plus controlled unknown actor state refuse despite result bytes; no successor or correction charge. | D1: selectors C09; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-09b | Complete with unknown actor ownership, even with result bytes present | Stop with inspectable uncertainty and next action; no second writer. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09: Actual reserved/running actor plus controlled unknown actor state refuse despite result bytes; no successor or correction charge. | D1: selectors C09; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-09c | Complete while a required check/rerun is live | No completion while ownership remains active. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09K: Real required check owns command lock while blocked by external synchronization; controlled unknown verifier with retained result refuses. | D1: selectors C09K; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-09d | Complete after check/rerun intent with unknown terminality | Preserve unresolved ownership; process absence alone cannot authorize completion or rerun. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09K: Real required check owns command lock while blocked by external synchronization; controlled unknown verifier with retained result refuses. | D1: selectors C09K; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-09e | Two controller processes request the same completion concurrently | Existing command locking allows at most one publication; the other request refuses or reuses that exact completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09C: Two synchronized controller processes publish at most one exact completion; losing request refuses or reuses it. | D1: selectors C09C; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-09f | Submit stale-version, wrong-task or mismatched completion references | Refuse unchanged; no record for another candidate/decision is adopted. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09: Stale/boolean version, wrong task/candidate/decision requests preserve ledger and observed workspace. | D1: selectors C09; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-09g | While the coordinator records the allowed tracker, another local process changes evaluated code before the final gate revalidates identity | Reject completion on old proof; recording does not hide concurrent relevant drift. Preserve the concurrent edit and approval history. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C09C: Real second process changes code while recording is paused after tracker write; replacement final gate refuses and preserves edit/approval. | D1: selectors C09C; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-10a | Before a valid tracker entry exists | Preserve approval/work; block completion pending recording. No receipt can invent the missing entry. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real recording process before/after atomic tracker write; fresh coordinator rereads exact entry, retries without duplicate ID and completes only after recording. | D1 C10 plus D7: five real synchronized interruption boundaries; exact retry, OS group absence and released pipes. | pass — for the explicit finite case; added sibling failures remain separate |
| V-10b | Stored tracker entry is complete, but recording validation/state persistence has not finished | Re-read the exact entry; reconcile once or stop with a precise validation action. Retry retains one ID/provenance/history. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real recording process before/after atomic tracker write; fresh coordinator rereads exact entry, retries without duplicate ID and completes only after recording. | D1 C10 plus D7: five real synchronized interruption boundaries; exact retry, OS group absence and released pipes. | pass — for the explicit finite case; added sibling failures remain separate |
| V-10c | Before ART-007 publication, after eligibility inspection | No false completed state. Reconcile only with current exact proof, or stop with a precise next action. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real completion process before exclusive publication, after durable record, and after ledger replacement; exact reload/retry preserves bytes/version/count/history. | D1 C10 plus D7: five real synchronized interruption boundaries; exact retry, OS group absence and released pipes. | pass — for the explicit finite case; added sibling failures remain separate |
| V-10d | ART-007 is durable but completion state is not persisted | Reconcile that exact record once or stop with its location and next action; never publish another record or erase it. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real completion process before exclusive publication, after durable record, and after ledger replacement; exact reload/retry preserves bytes/version/count/history. | D1 C10 plus D7: five real synchronized interruption boundaries; exact retry, OS group absence and released pipes. | pass — for the explicit finite case; added sibling failures remain separate |
| V-10e | Completion state and ART-007 are durable, but response is lost | Exact retry/reload returns retained completion; no second publication or count/finding change. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10: Kill real completion process before exclusive publication, after durable record, and after ledger replacement; exact reload/retry preserves bytes/version/count/history. | D1 C10 plus D7: five real synchronized interruption boundaries; exact retry, OS group absence and released pipes. | pass — for the explicit finite case; added sibling failures remain separate |
| V-10f | Retained publication/recording bytes are partial or conflict with expected candidate/decision | Stop with the conflicting record identified; do not overwrite it, fabricate success or accept a changed candidate. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10D, C02: Partial/conflicting publication/recording is retained; drift after durable publication refuses reconciliation; missing persisted publication is not recreated. | D1: selectors C10D, C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-10g | Candidate or required proof changes before interrupted completion is reconciled | Do not complete the changed candidate using the old decision. Retain any prior exact record/history and expose drift plus the required next action. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C10D, C02: Partial/conflicting publication/recording is retained; drift after durable publication refuses reconciliation; missing persisted publication is not recreated. | D1: selectors C10D, C02; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-11a | At count three, all required evidence and separate acceptance pass | Completion is permitted; exhaustion is not a required minimum or an unconditional ban on acceptance. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | B11: Accepted shared-budget public journey: clone exact accepted external run at count three completes; original later real failed check refuses fourth correction and completion. Clone is focused final-gate evidence, not a second independent review. | D2 mixed-budget public journey and D1 C07D; three corrections, accepted clone completion, later real failure/exhaustion and acknowledged capability blocker. | pass — for the explicit finite case; added sibling failures remain separate |
| V-11b | At count three, a required failure remains; request a fourth correction or completion | Refuse both; preserve partial work, count/history and failure evidence. Persist exhaustion through the existing intervention path. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | B11: Accepted shared-budget public journey: clone exact accepted external run at count three completes; original later real failed check refuses fourth correction and completion. Clone is focused final-gate evidence, not a second independent review. | D2 mixed-budget public journey and D1 C07D; three corrections, accepted clone completion, later real failure/exhaustion and acknowledged capability blocker. | pass — for the explicit finite case; added sibling failures remain separate |
| V-11c | Required authority or review capability is unresolved | No completion; persist the precise blocker, evidence and owner/capability action for active-chat relay. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D, B11: Admitted capability blocker and exhaustion retained through intervention/opened/response/reload; acknowledgement does not grant completion authority. | D2 mixed-budget public journey and D1 C07D; three corrections, accepted clone completion, later real failure/exhaustion and acknowledged capability blocker. | pass — for the explicit finite case; added sibling failures remain separate |
| V-11d | Reload after intervention, record chat acknowledgement, then retry | Blocker and history survive; acknowledgement alone creates no authority or completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C07D, B11: Admitted capability blocker and exhaustion retained through intervention/opened/response/reload; acknowledgement does not grant completion authority. | D2 mixed-budget public journey and D1 C07D; three corrections, accepted clone completion, later real failure/exhaustion and acknowledged capability blocker. | pass — for the explicit finite case; added sibling failures remain separate |
| V-12a | Execute the documented completion/recording commands or callables using V-01/V-02 inputs | Actual entry points, requests, responses and durable state/artifacts agree with the contract; no invented command or eligibility-only alias is presented as completion. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05N: Execute actual CLI recording/complete/replays; Draft 2020-12 validates produced completion and frozen manifest plus independent invalid controls and runtime invalid declarations. | D1: selectors C05N; static trace of the named invariant and current test setup/oracles. | pass — for the explicit finite case; added sibling failures remain separate |
| V-12b | Compare contract and current references with V-03–V-11 evidence | They describe accepted-decision/recording interfaces, eligibility, tracker exception, replay/interruption, status/next actions and required local proof accurately. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | Contract/source self-check; C01/C02/C05N/C10: Consolidated commands match executable entry points and retained records. Local-only qualification, inherited failure and skips explicit; independent reference corroboration remains with discovery. | Static staged contract/reference comparison plus D4/D5: exact-current-publication and general Markdown-recording claims have counterexamples F-01/F-02. | fail — F-01/F-02 contradict the documented behavior |
| V-12c | Validate directly affected schemas with representative produced valid records and focused invalid controls | Declared formats accept actual valid outputs and reject the relevant invalid fields/references. Schema checks supplement, not replace, gate behavior. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | C05N: Execute actual CLI recording/complete/replays; Draft 2020-12 validates produced completion and frozen manifest plus independent invalid controls and runtime invalid declarations. | D1 C05N: actual produced completion and manifest accepted by Draft202012Validator; invalid digest/path/count/recording/input types rejected. Runtime invalid declarations rejected. | pass — for the explicit finite case; added sibling failures remain separate |
| V-12d | Review proof references and qualification statements | Local logs/results, inherited failures, skips and unrun checks are explicit. No live sbx/provider/model, semantic-review or first useful sbx proof is claimed. | Shared public corrected disposable prefix; restore exact negative fixture bytes per subcase. | Contract/source self-check; C01/C02/C05N/C10: Consolidated commands match executable entry points and retained records. Local-only qualification, inherited failure and skips explicit; independent reference corroboration remains with discovery. | Static read of staged implementation.md and parent controller-contract.md: explicit local-only limits, inherited failure, skipped checks and unrun live qualification. | pass — for the explicit finite case; added sibling failures remain separate |
| DISC-PUB | AC-02/03/04/05; publication-window drift | Drift before publication must not terminally complete old proof | Valid public issue journey; real process paused at publication; real code edit | Not supplied; C09C/C10 cover adjacent windows | D4 synchronized counterexample | fail — F-01 |
| DISC-CRLF | AC-01/05/06; supported Markdown representation | Unchanged unrelated CRLF content survives additive recording | CRLF committed before initialization; public issue journey | No CRLF case supplied; LF C02 positive | D5 byte-preservation counterexample | fail — F-02 |
| STAGE-MAINT | Required conditional maintainability duty | Current reviewer-owned B/R comparison, rationales and native scope | Retained original baselines/comparisons and numbered report | reviews/maintainability-01.md | D12: all 25 original recorded index identities matched before later staging; measured 15 Python files still match; RA-01–RA-22 dispositions and native records consumed; D6 current architecture | pass — stage-specific only; not functional acceptance |
| STAGE-REG | Required delivered-contract synchronization | Designated updater reconciles current delivered interfaces and supplies stage evidence | Durable completion/status/tracker contracts changed | Submission says owed; maintainability routes updater next | No registry report/submission exists under this package; registry/index/README edits were subsequently staged, but no updater submission/report establishes their producer/stage; D10 validates their structure | blocked — next evidence owner: task-contract-registry-updater; early requested discovery does not replace it |

## 4. Adversarial state and evidence checks

- Distinct current/previous observed sessions: D1 C07C/C07S rejects producer-as-collector and acceptance-as-each-prior-session, including coherent observed receipt/decision/ledger rewrites.
- Strict identities and types: D1 C07/C09 exercises wrong run/task/candidate/input/policy/flow, stale/boolean expected_version and missing/failed/stale/blocked/inconclusive/not-run families.
- Exact workspace: D1 C05 rejects code/config/source/visible-untracked/explicit ignored input/HEAD/index drift, while irrelevant ignored output remains excluded. D4 demonstrates the unprotected later window.
- Coherent retained evidence replacement: D1 C08R updates check log and nested digests; acceptance still binds the earlier proof and refuses. This is consistency relative to retained acceptance, not protection from an attacker rewriting all mutable local authority.
- Terminal/ownership: D1 C09/C09K and D9 cover reserved/running/unknown actor/check ownership; D7 independently confirms interruption/replay plus disappearance of worker/controller groups and inherited-pipe release at all five publication/recording checkpoints.
- Exact cardinality: D1 C09C synchronizes two completion coordinators and observes one publication; D1 C02 retries recording and observes one stable issue entry.
- Draft 2020-12: D1 C05N executes the real validator on produced valid completion/manifest and deliberately invalid constraint controls. Structural validator evidence supplements the executed behavior; it does not qualify the workflow alone.

## 5. Independent probes and command records

All commands ran from `/Users/mtrusov/work/skill-sources/personal-skills`, without provider/network I/O. Python test commands use the existing project .venv. No dependencies were installed. Full raw logs remain on disk; no failed run was discarded.

| ID | Exact command/probe | Current result and observed signal | Side effects/cleanup |
|---|---|---|---|
| D1 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k test_completion -v > /tmp/T-005.2-discovery-01-targeted.log 2>&1` | PASS: 18 tests in 18.794s; no skips. Public failing check/correction, collection rerun, acceptance, with/without issue, tamper/drift/identity guards, schema controls, contention and interruption. | Disposable local state removed; raw logs retained under /tmp; no network/provider or production changes. |
| D2 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k test_acceptance_v09_mixed_budget_revision_and_eligibility_at_limit -v > /tmp/T-005.2-discovery-01-budget.log 2>&1` | PASS: 1 test in 1.518s; accepted at count three versus later unresolved failed check; durable intervention. | Disposable local state removed; raw logs retained under /tmp; no network/provider or production changes. |
| D3 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k test_acceptance_v05_disposition_policy_and_v07_routes -v > /tmp/T-005.2-discovery-01-policy.log 2>&1` | PASS: 1 test in 2.990s; waiver, unresolved risk and unsupported correction cases. | Disposable local state removed; raw logs retained under /tmp; no network/provider or production changes. |
| D4/D5 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python /tmp/T-005.2-discovery-01-regressions.py Regressions > /tmp/T-005.2-discovery-01-regressions-focused.log 2>&1` | FAIL: 2 focused regression tests in 1.486s; F-01 completes changed code, F-02 refuses unchanged CRLF Markdown. No fixture process/group survives; publication child pipes drained/closed. | Disposable local state removed; raw logs retained under /tmp; no network/provider or production changes. |
| D6 | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p test_architecture.py > /tmp/T-005.2-discovery-01-architecture.log 2>&1` | PASS: 5 tests in 0.137s; required whole declared architecture scope, CLEAN policy. Static architecture evidence only. | Disposable local state removed; raw logs retained under /tmp; no network/provider or production changes. |
| D7 | `PYTHONDONTWRITECODE=1 PYTHONDONTWRITEBYTECODE=1 .venv/bin/python /tmp/T-005.2-discovery-01-lifecycle.py > /tmp/T-005.2-discovery-01-lifecycle.log 2>&1` | PASS: before/after publication, after ledger persistence, before/after tracker recording. Fresh coordinator exact reconciliation/replay; no actor/controller process groups or open child stdout/stderr. The extra misspelled env name is inert; correct PYTHONDONTWRITEBYTECODE is also set. | Disposable local state removed; raw logs retained under /tmp; no network/provider or production changes. |
| D8 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python /tmp/T-005.2-discovery-01-default.py > /tmp/T-005.2-discovery-01-default.log 2>&1` | PASS: omitted issue_tracker declaration selects default Markdown, conservative input dependency forces fresh affected public stages, then actual completion succeeds. | Disposable local state removed; raw logs retained under /tmp; no network/provider or production changes. |
| D9 | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_controller.py -k test_active_and_completed_tasks_refuse_revision -v > /tmp/T-005.2-discovery-01-revision.log 2>&1` | PASS: 1 test; reserved/running/unknown operations and completed task refuse input revision without changing snapshots. | Disposable local state removed; raw logs retained under /tmp; no network/provider or production changes. |
| D10 | `python3 tools/check_contracts.py --root . > /tmp/T-005.2-discovery-01-contracts.log 2>&1` | PASS: 8 subsystems / 49 indexed plan references in current WORKTREE. Registry bytes were initially unstaged but were staged unchanged later; this structural result covers those bytes, not execution/provenance of the designated registry stage. | Disposable local state removed; raw logs retained under /tmp; no network/provider or production changes. |
| D11 | `git diff --cached --check` | PASS: syntax/whitespace evidence only. | Disposable local state removed; raw logs retained under /tmp; no network/provider or production changes. |
| D12 | `Index/measurement binding probe described in section 7; retained output /tmp/T-005.2-discovery-01-maintainability-binding-final.log` | PASS: 25 maintainability report index blobs match; both reviewer measurements complete, errors=[], all 15 measured Python file hashes match the index. Initial inspection assumed a list for files and raised KeyError: 0; retained in /tmp/T-005.2-discovery-01-maintainability-binding.log; corrected mapping inspection supplies the current proof. | Disposable local state removed; raw logs retained under /tmp; no network/provider or production changes. |
| DX | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python /tmp/T-005.2-discovery-01-regressions.py > /tmp/T-005.2-discovery-01-regressions.log 2>&1` | INTERRUPTED: mistakenly selected imported ActorOperationsTest cases in addition to the two intended regressions. Stopped with SIGINT; no aggregate result and no successful qualification claimed. Process inspection after interruption found no surviving codex_worker or fixture actor. D4/D5 subsequently selected Regressions explicitly. Diagnostic mistake, not a justified gate. | Disposable local state removed; raw logs retained under /tmp; no network/provider or production changes. |

D4/D5 were also first executed as inline Python probes; their exact material setup is reproduced in the regression source appended below. They returned process exit 0 while printing the demonstrated incorrect behavior (not successful qualification). D4 first raw log: /tmp/T-005.2-discovery-01-adversarial.log; D5 first raw log: /tmp/T-005.2-discovery-01-crlf.log. The focused unittest rerun exits nonzero for both intended behavioral assertions.

Selector keys from the staged current submission:

- `C01`: `test_completion_v01_public_correction_gate_and_exact_replay`
- `C02`: `test_completion_v02_v03_stored_record_and_history_matrix`
- `C04`: `test_completion_v04_repository_tracker_and_unsupported_format`
- `C05`: `test_completion_v05_public_tracker_exception_drift_matrix`
- `C05I`: `test_completion_v05_input_tracker_requires_fresh_affected_evidence`
- `C05N`: `test_completion_v05a_new_tracker_and_v12_cli_schema`
- `C06`: `test_completion_v06_tracker_scope_revision_and_fresh_public_stages`
- `C07`: `test_completion_v07_required_evidence_status_and_identity_matrix`
- `C07C`: `test_completion_v07_conditional_proof_and_provenance`
- `C07D`: `test_completion_v07_nonaccept_and_unresolved_findings`
- `C07S`: `test_completion_v07_separate_acceptance_sessions_and_findings`
- `C08`: `test_completion_v08_retained_proof_matrix`
- `C08R`: `test_completion_v08_coherent_check_replacement_without_new_acceptance`
- `C09`: `test_completion_v09_reserved_live_unknown_and_request_guards`
- `C09C`: `test_completion_v09_contention_and_concurrent_recording_drift`
- `C09K`: `test_completion_v09_live_check_and_unknown_check_ownership`
- `C10`: `test_completion_v10_real_process_interruption_and_reconciliation`
- `C10D`: `test_completion_v10_conflict_drift_and_missing_publication`
- `B11`: `test_acceptance_v09_mixed_budget_revision_and_eligibility_at_limit`

## 6. Aggregate-gate record

| Field | Value |
|---|---|
| Exact canonical aggregate | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python tools/verify.py` |
| Status | **not run** in discovery |
| Owner/stage | This independent initial discovery pass |
| Reason | Decisive targeted failures F-01/F-02; broad execution cannot close either. Registry-stage evidence also outstanding. No selected material risk was hidden behind a successful aggregate. |
| Current evidence | D1–D12 and failed reviewer regressions; DX was unintended selection, interrupted, no gate result and not final evidence. |

The implementer's prior aggregate remains **FAILED**, not current independent discovery proof: /tmp/T-005.2-aggregate-final-evidence.log, inherited documentation link from docs/code-organization-cleanup-plan.md to absent code-organization-cleanup-task-map.json. The maintainability reviewer consumed the matching 597-entry native manifest and original-HEAD reproduction /tmp/T-005.2-head-retrieval.log. Its native binding now differs in unstaged registry/README/map prose, so do not re-label the old whole-worktree gate current. Submitted skips: 20 macOS sandbox-exec and 32 optional analyzer checks; no provider/sbx/model or semantic-quality qualification. Documentation/foundation owner resolves the inherited failure under its own scope, then the native verification owner reruns the required gate. D6 is the mandated focused architecture check, not a post-failure aggregate. D10 is a structural current-worktree contract check, not registry-stage completion.

## 7. Scope, byte identities and conditional evidence

Review scope: 25 initial index paths against HEAD, expanded by concurrent external staging to the 29 final index paths identified below. Behavioral probes apply to identical runtime/schema/test bytes in both scopes. Supplemental reference inspection covers the newly staged README/registry and corrected map. The existing maintainability report was consumed as evidence, not authenticated. No reset, staging, commit, production/test edits, official-plan edits or installation changes. Root architecture policy declaration is directly affected per the submission. Installer inspected: task-orchestrator is not DEVELOPMENT_SKILL_SOURCES-selected; no shared installed dependency changed, so no profile synchronization is implied by this staged change.

Maintainability evidence: reviews/maintainability-01.md is reviewer-owned, its staged-diff identity matches the original frozen diff, 65cc4a6331431d728a895e2689c0a0975424b133882c7442dd4f5c48eb9d8b98. The later staged-only additions and one prose correction are recorded here; the 15 measured Python paths remain exact. Do not claim the old report covers the newly added documentation/registry stage. Original B: `.quality/reports/T-005.2-baseline-01.{json,txt}` plus supplemental architecture-baseline-01; independent R: T-005.2-reviewer-01 and reviewer-architecture-01 JSON/text pairs. Both R reports have measurement_status complete, errors empty, full_profile true; all 15 file hashes match the index. R compares original B; new symbols have absent before-values. RA-01–RA-22 address retained hotspots/growth, with advisory limits and concrete boundary rationales. D12 corroborated identity/completeness, not a repeated general maintainability review. D6 covers the full declared native architecture scope. No maintainability finding IDs remain open in that report; that scoped result does not waive the required native aggregate or new functional findings.

Index/worktree identities for every reviewed path:

| Path | Index Git blob | Working Git blob at review |
|---|---|---|
| README.md | `9627d7033a8b6c0aa81d7fb787124a8a900ff03d` | `9627d7033a8b6c0aa81d7fb787124a8a900ff03d` |
| docs/contracts/index.json | `ca5463cae8f2efbbed05eb80adefea8d08e0271e` | `ca5463cae8f2efbbed05eb80adefea8d08e0271e` |
| docs/contracts/task-orchestrator.json | `bf7aa31a99eace439ac4d22092251055e9aebe4e` | `bf7aa31a99eace439ac4d22092251055e9aebe4e` |
| skills/task-orchestrator/SKILL.md | `03d96b9635fb08d061b670f0a115ddbbd534a9e3` | `03d96b9635fb08d061b670f0a115ddbbd534a9e3` |
| skills/task-orchestrator/assets/completion.schema.json | `0debb3d9c181b5fbf1d8a25e5b45e34b67efb744` | `0debb3d9c181b5fbf1d8a25e5b45e34b67efb744` |
| skills/task-orchestrator/assets/task-manifest.schema.json | `f797a15d6b0e11c2d863e9842ed98e858240ff93` | `f797a15d6b0e11c2d863e9842ed98e858240ff93` |
| skills/task-orchestrator/docs/tasks/T-005.2/implementation.md | `b7b81fa07106ed654671f212b691250ac0d14d44` | `b7b81fa07106ed654671f212b691250ac0d14d44` |
| skills/task-orchestrator/docs/tasks/T-005.2/preflight.md | `f047929acf9bc103baecf774a2ff84a17281718e` | `f047929acf9bc103baecf774a2ff84a17281718e` |
| skills/task-orchestrator/docs/tasks/T-005.2/reviews/maintainability-01.md | `e6b8c65a0623e100414bafe6f9b8c34fa56c876d` | `e6b8c65a0623e100414bafe6f9b8c34fa56c876d` |
| skills/task-orchestrator/docs/tasks/T-005.2/verification.md | `dd062b1cd7025272f2064869fe67fffc8ff29b5c` | `dd062b1cd7025272f2064869fe67fffc8ff29b5c` |
| skills/task-orchestrator/docs/tasks/T-005/controller-contract.md | `ff90ccd492af77ff1606b522b49ec102d7013314` | `ff90ccd492af77ff1606b522b49ec102d7013314` |
| skills/task-orchestrator/references/architecture-map.md | `f0249cbe6605f0f887830121844d1e45bbeb63c6` | `f0249cbe6605f0f887830121844d1e45bbeb63c6` |
| skills/task-orchestrator/references/index.md | `7d047f40427a1fd6098bf85674fe240b8b4e7e39` | `7d047f40427a1fd6098bf85674fe240b8b4e7e39` |
| skills/task-orchestrator/references/operator-guide.md | `ceeb88db82cec65da2ccaee75a329818116067ce` | `ceeb88db82cec65da2ccaee75a329818116067ce` |
| skills/task-orchestrator/scripts/acceptance_workflow.py | `54c673fea5859b23b0a6d91f0ee9e08cb9ad5579` | `54c673fea5859b23b0a6d91f0ee9e08cb9ad5579` |
| skills/task-orchestrator/scripts/actor_lifecycle.py | `2c90b8168721439bdaff4eef65a025e09a2e6665` | `2c90b8168721439bdaff4eef65a025e09a2e6665` |
| skills/task-orchestrator/scripts/candidate_checks.py | `ca10ce6a26247a150d4df809d002c34161167310` | `ca10ce6a26247a150d4df809d002c34161167310` |
| skills/task-orchestrator/scripts/completion_workflow.py | `bec59b8351ee8d706ab5b7ed00e4014bbcc2237b` | `bec59b8351ee8d706ab5b7ed00e4014bbcc2237b` |
| skills/task-orchestrator/scripts/controller.py | `2adcd5e0a19de306dfd03568316711a0a13570a3` | `2adcd5e0a19de306dfd03568316711a0a13570a3` |
| skills/task-orchestrator/scripts/input_revision.py | `bc57253b7aa22edaf65b29279c75127a7201bae5` | `bc57253b7aa22edaf65b29279c75127a7201bae5` |
| skills/task-orchestrator/scripts/issue_recording.py | `5e69f39161344b7aaf4ce70e9f1c02c49b7010d1` | `5e69f39161344b7aaf4ce70e9f1c02c49b7010d1` |
| skills/task-orchestrator/scripts/ledger.py | `b0877ad9a370b770e78c2e9d653d4ca26583040c` | `b0877ad9a370b770e78c2e9d653d4ca26583040c` |
| skills/task-orchestrator/scripts/operation_scheduling.py | `4ff620b6d90b0bf37502fb7f7737326318b5dce4` | `4ff620b6d90b0bf37502fb7f7737326318b5dce4` |
| skills/task-orchestrator/scripts/review_collection.py | `cfca07e7ed3020428f39652a54d9362570160ac6` | `cfca07e7ed3020428f39652a54d9362570160ac6` |
| skills/task-orchestrator/scripts/run_authority.py | `6061d6bcf9a48522d87fbb7cdcb2ae666d2d10dc` | `6061d6bcf9a48522d87fbb7cdcb2ae666d2d10dc` |
| skills/task-orchestrator/scripts/task_manifest.py | `a70c867d5a9f0c6f8a7ec501d7c8ef96d18c7ea7` | `a70c867d5a9f0c6f8a7ec501d7c8ef96d18c7ea7` |
| skills/task-orchestrator/tests/test_actor_operations.py | `6d8095d52458da03a9d028cc9266a26993f6d047` | `6d8095d52458da03a9d028cc9266a26993f6d047` |
| skills/task-orchestrator/tests/test_controller_state.py | `13f7f698eedf1845bc8de95162d113e3f79f45aa` | `13f7f698eedf1845bc8de95162d113e3f79f45aa` |
| tests/test_architecture.py | `dfd9aef3ed93878f2d5f72240a821e8055e0c068` | `dfd9aef3ed93878f2d5f72240a821e8055e0c068` |

Remaining unstaged tracked paths immediately before report creation (none after the concurrent staging):

| Path | Index Git blob | Working Git blob |
|---|---|---|
| none | N/A | N/A |

Unrelated untracked .DS_Store files and the prior maintainability report were preserved; another participant staged the latter without changing its bytes. The new report is not part of the reviewed bytes. Initial scope manifest retained at /tmp/T-005.2-discovery-01-scope.json (initial staged diff SHA-256 65cc4a6331431d728a895e2689c0a0975424b133882c7442dd4f5c48eb9d8b98); final scope at /tmp/T-005.2-discovery-01-scope-final.json; SHA-256 of staged binary diff is `4c4477efb171cd4bcecf110bcc873e4fafb3553779ed25640494b3214173ff45`. Runtime tests execute matching staged working bytes; newly staged reference prose was additionally inspected; staging is not stage-completion proof.

Exact status immediately before writing this report (`git status --short --untracked-files=all`):

```text
M  README.md
M  docs/contracts/index.json
M  docs/contracts/task-orchestrator.json
M  skills/task-orchestrator/SKILL.md
A  skills/task-orchestrator/assets/completion.schema.json
M  skills/task-orchestrator/assets/task-manifest.schema.json
A  skills/task-orchestrator/docs/tasks/T-005.2/implementation.md
A  skills/task-orchestrator/docs/tasks/T-005.2/preflight.md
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

Exact post-write status, independently compared immediately after creation; only this new report entry differs:

```text
M  README.md
M  docs/contracts/index.json
M  docs/contracts/task-orchestrator.json
M  skills/task-orchestrator/SKILL.md
A  skills/task-orchestrator/assets/completion.schema.json
M  skills/task-orchestrator/assets/task-manifest.schema.json
A  skills/task-orchestrator/docs/tasks/T-005.2/implementation.md
A  skills/task-orchestrator/docs/tasks/T-005.2/preflight.md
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
?? skills/task-orchestrator/docs/tasks/T-005.2/reviews/discovery-01.md
```

## 8. Questions, blocked work and residual limits

| ID | Current evidence or limit | Evidence/correction/authority owner |
|---|---|---|
| STAGE-REG | Missing registry producer/stage submission. Registry changes were staged by another participant during review and inspected as supplemental references; structural D10 does not establish designated-stage completion. | Evidence: designated registry updater; correction: implementation owner for contract source, updater for registry; authority: task brief/user. |
| F-01/F-02 | Confirmed behavior failures; no approved deferral or remediation implemented here. | Correction: implementation owner; evidence: fresh independent discovery; decision: separate acceptance call. |
| NATIVE-BASELINE | Submitted inherited missing plan target; prior aggregate failed. No current passing gate claimed. | Correction: documentation/foundation owner; execution: native gate owner after targeted clean evidence; disposition: separate acceptance/owner authority. |
| LIVE-LIMIT | No live provider/sbx/model, enforced reviewer isolation, semantic judgment or power-loss qualification. | T-006/owner for separately authorized proof. No new permission requested and no waiver recorded. |

No required scenario IDs are omitted. Remaining conditional evidence is explicitly blocked, rather than implied clean by passing local tests. Optional measurement instruments and live evidence were not rerun. No further broad gate is justified in this pass.

## 9. Coverage completeness and next route

Coverage is partial at the workflow level: every supplied finite behavior has a disposition, plus two distinct counterexamples, but registry producer/stage evidence is missing. Findings require correction and re-entry through affected required stages. No acceptance decision is issued.

Exact next route: **implementation owner corrects F-01/F-02 → affected architecture/maintainability duties (including significant test/harness changes) → designated contract registry updater → fresh independent discovery reruns these regressions, reconciles all rows and owns the justified aggregate after targeted success → separate acceptance decision.** The inherited documentation/native obligation stays separately owned. If source remains unchanged, the first unexecuted prior stage is registry synchronization; this early discovery report does not pretend it ran.

The next acceptance context must receive brief revision 1; verification revision 1; preflight.md including decision context; staged diff and new identities after any correction; this report and blocked STAGE-REG; maintainability and later registry reports; the exact reviewer regression/lifecycle/default scripts and logs below; and the inherited native failure/skip record. Naming this route does not execute any stage or advance work.

## 10. Discovery continuation

```text
Discovery continuation:
- Iteration/current byte identity: initial independent discovery; HEAD 8a4bb7748bcf54dfe51bab36b4380b78df4becc8; staged binary diff SHA-256 4c4477efb171cd4bcecf110bcc873e4fafb3553779ed25640494b3214173ff45.
- Coverage rows: V-01=pass; V-02=pass; V-03a=pass; V-03b=pass; V-03c=pass; V-03d=pass; V-03e=pass; V-03f=pass; V-03g=pass; V-03h=pass; V-03i=pass; V-03j=pass; V-04a=pass; V-04b=pass; V-04c=pass; V-04d=pass; V-04e=pass; V-05a=pass; V-05b=pass; V-05c=pass; V-05d=pass; V-05e=pass; V-05f=pass; V-05g=pass; V-05h=pass; V-05i=pass; V-05j=pass; V-05k=pass; V-05l=pass; V-05m=pass; V-05n=pass; V-06a=pass; V-06b=pass; V-06c=pass; V-06d=pass; V-07a=pass; V-07b=pass; V-07c=pass; V-07d=pass; V-07e=pass; V-07f=pass; V-07g=pass; V-07h=pass; V-07i=pass; V-07j=pass; V-07k=pass; V-07l=pass; V-07m=pass; V-07n=pass; V-08a=pass; V-08b=pass; V-08c=pass; V-08d=pass; V-08e=pass; V-08f=pass; V-09a=pass; V-09b=pass; V-09c=pass; V-09d=pass; V-09e=pass; V-09f=pass; V-09g=pass; V-10a=pass; V-10b=pass; V-10c=pass; V-10d=pass; V-10e=pass; V-10f=pass; V-10g=pass; V-11a=pass; V-11b=pass; V-11c=pass; V-11d=pass; V-12a=pass; V-12b=fail (F-01/F-02); V-12c=pass; V-12d=pass; DISC-PUB=fail (F-01); DISC-CRLF=fail (F-02); STAGE-MAINT=pass; STAGE-REG=blocked (missing stage report; unstaged edits excluded).
- Findings: F-01 suggested P1 publication-window drift; F-02 suggested P2 CRLF snapshot/recording mismatch; both newly confirmed by this reviewer, uncorrected, not dispositioned.
- Finding/scenario continuity: D1 normal journeys and finite negatives pass within their described setup; D4/D5 independently fail added sibling invariants; no prior discovery statuses. STAGE-REG remains blocked for missing stage report, not an environmental capability failure. Correction owner=implementation owner (registry edits=updater); evidence owners=fresh discovery and designated registry updater; decision/deferral authority=separate acceptance/owner. Siblings: all workspace/proof mutation windows; all supported Markdown paths/line endings/retry snapshots.
- Preparation/context: T-005.2 brief r1, verification r1, preflight decision context, staged implementation.md, T-005 parent controller-contract.md, T-005.1 accepted result/contract, current maintainability-01.
- Reviewer regressions: /tmp/T-005.2-discovery-01-regressions.py; PYTHONDONTWRITEBYTECODE=1 .venv/bin/python /tmp/T-005.2-discovery-01-regressions.py Regressions. Expected current result: 2 behavioral failures. Lifecycle/default scripts and all logs named in section 5; source appended for transfer.
- Aggregate: not run; exact command PYTHONDONTWRITEBYTECODE=1 .venv/bin/python tools/verify.py; owner=initial independent discovery; reason=F-01/F-02 decisive targeted failure. DX is an interrupted accidental selection, no gate evidence. Prior submitted native aggregate failed inherited documentation target, with skips unqualified.
- Next: implementation correction → affected required maintainability/architecture → registry updater → fresh discovery with regressions and justified aggregate → separate acceptance.
```

## Reproducible temporary reviewer probe sources

These are reviewer-owned disposable probes, not changes to maintained tests. Run from the repository root with the exact section 5 commands. Copy them to their named /tmp paths in an isolated session; they reuse current checked-in fixtures. The regression module imports the owning TestCase; the explicit `Regressions` argument is required to avoid selecting its imported tests. Process probes use observable files and bounded polling, not fixed synchronization sleeps.

### /tmp/T-005.2-discovery-01-regressions.py

```python
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / 'skills/task-orchestrator/tests'))
from test_actor_operations import ActorOperationsTest

class Regressions(unittest.TestCase):
    def fixture(self):
        case = ActorOperationsTest()
        case.setUp()
        self.addCleanup(case.doCleanups)
        return case

    def test_publication_drift(self):
        case = self.fixture()
        controller, run, _ = case.completion_journey(issue=True)
        request = case.completion_request(controller, run)
        self.assertEqual('recorded', controller.record_issues(run, request)['status'])
        source = '''import sys,json,time
from pathlib import Path
sys.path.insert(0,sys.argv[1]);import controller
run=Path(sys.argv[2]);request=json.loads(sys.argv[3])
original=controller._storage_module.publish_or_reuse_bytes
def publish(path,content):
 if path.name=='completion.json':
  (run/'discovery-ready').touch()
  deadline=time.monotonic()+8
  while not (run/'discovery-release').exists():
   if time.monotonic()>deadline:raise RuntimeError('sync timeout')
   time.sleep(.01)
 original(path,content)
controller._storage_module.publish_or_reuse_bytes=publish
print(json.dumps(controller.complete_task(run,request)),flush=True)
'''
        process = subprocess.Popen([sys.executable, '-c', source,
            str(ROOT/'skills/task-orchestrator/scripts'), str(run), json.dumps(request)],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
        try:
            case.wait_file(run/'discovery-ready')
            (case.repo/'product.py').write_text('def calculate(x): return 99\n')
            (run/'discovery-release').touch()
            stdout, stderr = process.communicate(timeout=10)
            self.assertEqual(0, process.returncode, stderr)
            result = json.loads(stdout)
            print('PUBLICATION_DRIFT', result['status'], case.read_ledger(run)['state'],
                  controller.status_run(run)['completion_blocker'], flush=True)
        finally:
            if process.poll() is None:
                process.kill()
                process.communicate(timeout=5)
            with self.assertRaises(ProcessLookupError):
                os.killpg(process.pid, 0)
            self.assertTrue(process.stdout.closed and process.stderr.closed)
            print('CLEANUP: child/group absent and inherited stdout/stderr released', flush=True)
        self.assertEqual('refused', result['status'])
        self.assertFalse((run/'completion.json').exists())
        self.assertNotEqual('completed', case.read_ledger(run)['state'])

    def test_crlf_tracker(self):
        case = self.fixture()
        original = case.producer_run
        def producer(*args, **kwargs):
            tracker = case.repo/'docs/known-issues.md'
            tracker.write_bytes(tracker.read_bytes().replace(b'\n', b'\r\n'))
            subprocess.run(['git', '-C', str(case.repo), 'add', 'docs/known-issues.md'], check=True)
            subprocess.run(['git', '-C', str(case.repo), 'commit', '-qm', 'reviewed CRLF Markdown tracker'], check=True)
            return original(*args, **kwargs)
        case.producer_run = producer
        controller, run, _ = case.completion_journey(issue=True)
        request = case.completion_request(controller, run)
        result = controller.record_issues(run, request)
        print('CRLF_RECORDING', result, flush=True)
        self.assertEqual('recorded', result['status'])
        self.assertEqual('completed', controller.complete_task(run, request)['status'])

if __name__ == '__main__':
    unittest.main(verbosity=2)
```

### /tmp/T-005.2-discovery-01-lifecycle.py

```python
import json, os, subprocess, sys
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path('skills/task-orchestrator/tests').resolve()))
import test_actor_operations as tests
for boundary in ('before-publication','after-publication','after-state','before-recording','after-recording'):
    case=tests.ActorOperationsTest(); case.setUp()
    try:
        recording='recording' in boundary
        controller,run,_=case.completion_journey(issue=recording)
        request=case.completion_request(controller,run)
        original=subprocess.Popen
        def spawn(*args,**kwargs):
            return original(*args,**dict(kwargs,start_new_session=True))
        with mock.patch.object(subprocess,'Popen',side_effect=spawn):
            process=case.completion_process(run,request,command='record' if recording else 'complete',boundary=boundary)
        try:
            case.wait_file(run/'checkpoint')
        finally:
            process.kill();process.communicate(timeout=5)
        try:os.killpg(process.pid,0)
        except ProcessLookupError:pass
        else:raise AssertionError('controller process group survives')
        assert process.stdout.closed and process.stderr.closed
        fresh=tests.load_controller()
        if recording:assert fresh.record_issues(run,request)['status']=='recorded'
        assert fresh.complete_task(run,request)['status']=='completed'
        before=(run/'ledger.json').read_bytes(),(run/'completion.json').read_bytes()
        assert tests.load_controller().complete_task(run,request)['status']=='completed'
        assert before==((run/'ledger.json').read_bytes(),(run/'completion.json').read_bytes())
        for op in case.read_ledger(run)['actor_operations']:
            observed=op.get('transport',{}).get('outcome',{}).get('observed',{})
            if observed.get('observed_process_pid'):
                try:os.killpg(observed['observed_process_pid'],0)
                except ProcessLookupError:pass
                else:raise AssertionError('actor descendants/group survive')
        print(boundary,'PASS; exact reconciliation/replay; actor and controller groups absent; pipes released',flush=True)
    finally:case.doCleanups()
```

### /tmp/T-005.2-discovery-01-default.py

```python
import sys
from pathlib import Path
sys.path.insert(0,str(Path('skills/task-orchestrator/tests').resolve()))
import test_actor_operations as tests
case=tests.ActorOperationsTest();case.setUp()
try:
    original=case.producer_run
    def producer(*args,**kwargs):
        kwargs.pop('issue_tracker')
        return original(*args,**kwargs)
    case.producer_run=producer
    c,run,_=case.completion_journey(issue=True)
    request=case.completion_request(c,run)
    initial=c.record_issues(run,request)
    assert initial['status']=='refused' and 'fresh affected evidence' in initial['reason'],initial
    assert (case.repo/'docs/known-issues.md').is_file()
    op=next(op for op in reversed(case.read_ledger(run)['actor_operations']) if op['assignment']['stage']=='correction')
    assert c.inspect_candidate(run,op['operation_id'])['status']=='passed'
    check=case.reserve(run,'verify','default-tracker-fresh-check')
    assert c.check_candidate(run,check['assignment'],timeout_seconds=5)['status']=='passed'
    assert case.collect(c,run,key='default-tracker-fresh-collection')[0]['blocker'] is None
    assert case.accept(c,run,{'decision':{'dispositions':[case.disposition('known_issue')]}},key='default-tracker-fresh-acceptance')[0]['blocker'] is None
    result=c.complete_task(run,case.completion_request(c,run))
    assert result['status']=='completed',result
    print('V-04a PASS: no issue_tracker declaration; default Markdown; conservative input refresh followed by actual public completion')
finally:case.doCleanups()
```
