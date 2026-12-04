# T-005.2 implementation submission

Status: **READY_FOR_REVIEW**. Implementation evidence only; no independent acceptance claimed.
The required aggregate remains failed on one independently reproduced inherited documentation link.

The coordinator can record unchanged approved bounded issues and publish one exact
completion after revalidating the current candidate, required proof and observed
role provenance. The final native gate outcomes and required review route are
recorded below; the official brief, plan and task indexes are unchanged.

## Authority and delivery

- [brief.md](brief.md), revision 1; [verification.md](verification.md), revision 1;
  supplied [preflight.md](preflight.md). Dependency: accepted
  [T-005.1 result](../T-005.1/result.md) and its controller contract.
- Guided entry. User authorized local measurement/evidence reports after the
  preflight's explicit permission request. Original source baseline was captured
  before implementation and validated against exact inventory/hashes, scope,
  project, selected checks, settings and pinned Radon/Ruff identities.
- Preserved supplied untracked preflight/verification and unrelated .DS_Store files.
  No commit, active-install refresh, provider/network call, next task or review
  delegation was performed.
- Deliverables: completion_workflow owns the locked final transaction;
  issue_recording owns additive Markdown recording and exact workspace exception;
  controller exposes record-issues/complete; existing evidence owners retain
  validation and admission. Frozen tracker declarations survive authorized revision.
  [Parent controller contract](../T-005/controller-contract.md) is the T-006 interface.
- The architecture gate's explicit dependency entries changed only for these new
  owners. Its root test is a necessary directly affected policy declaration;
  supplemental pre-edit measurement covers root tests. No boundary was relaxed.
  The development installer was inspected: task-orchestrator is not selected by
  DEVELOPMENT_SKILL_SOURCES and no installed shared dependency changed; profile,
  profile guide, installer tests and installation documentation need no update.

Actual contract impact:

- Added frozen optional task-manifest issue_tracker configuration (path, format,
  implementation_input, check_input), coordinator record_issues/record-issues,
  complete_task/complete and immutable completion.json/ledger completion receipt.
- Changed status completion eligibility to include final proof and recording;
  added terminal completed run state and completion/pending/blocker fields.
- Added retained raw preflight/producer digest obligations for new completion;
  older runs without them need fresh stages/inspection, with no hash backfill.
- Preserve accepted check/collection/decision interfaces, correction accounting,
  model/session policies and no automatic commit/release/recovery.

Executable contract declarations changed:

- assets/task-manifest.schema.json, assets/completion.schema.json;
  scripts/controller.py, task_manifest.py, ledger.py and frozen-input writers.
- Registry synchronization is owed to task-contract-registry-updater after fresh
  maintainability review; implementation does not edit docs/contracts.

## Verification commands and evidence

All commands run from repository root. Prefix for each test selector below:
`PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k SELECTOR`.
Tests use disposable Git/filesystem/check/process boundaries and distinct scripted
observed actors. Successful owned stages are produced publicly. Focused negative
states are identified below; they do not prove successful production.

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

V-01: C01 proves a real failing product check, actual correction, repeated passing
checks, fresh independent rerun, separate acceptance, one completion, exact replay,
unchanged HEAD, preserved count/history and no tracker or dependency release.
V-02: C02 proves the same public corrected prefix plus unchanged known-issue
approval, faithful coordinator recording/retry, and completion without a commit.
C05N independently covers first creation and the public CLI.
The fixture product actually exposes the bounded issue: writing diagnostic() to
the optional terminal yields `b'calculated'` with no newline. The test executes
that probe, binds the finding/disposition to it, and retains the observed bytes
in /tmp/T-005.2-retained-final-evidence.log. Required calculate behavior still passes.

Every finite verification row is mapped below. These are implementation claims;
fresh discovery must corroborate the required composed boundaries and separately
report its evidence. No reviewer status is assigned here.

| Scenario | Current implementation evidence | Setup / oracle / evidence limit |
|---|---|---|
| V-03a | C02 | Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. |
| V-03b | C02 | Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. |
| V-03c | C02 | Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. |
| V-03d | C02 | Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. |
| V-03e | C02 | Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. |
| V-03f | C02 | Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. |
| V-03g | C02 | Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. |
| V-03h | C02 | Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. |
| V-03i | C02 | Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. |
| V-03j | C02 | Real stored bytes: missing/changed fields, duplicate ID, deleted history, partial tracker and injected filesystem-replacement failure refuse; acceptance bytes remain exact. |
| V-04a | C02, C05N | Default Markdown path; both existing and absent tracker controls. |
| V-04b | C04 | Declared nondefault Markdown path succeeds; unsupported format refuses without migration. |
| V-04c | C04, C06 | Out-of-scope recording refuses; only explicit owner-bound revision can add scope. |
| V-04d | C02; existing acceptance unsupported-claim cases | Actual stored reviewer prompts prohibit tracker writes, assignments deny writes; actor result schema admits no recording authority. Assignment boundary only, not enforced YOLO isolation. |
| V-04e | C07D; existing acceptance disposition-policy matrix | Non-accept/unresolved duties refuse final gate; admission rejects required-check/material-risk waivers. |
| V-05a | C05N | Public accepted prefix, first tracker creation, CLI recording/retry/completion succeeds once. |
| V-05b | C02 | Public accepted prefix, existing tracker updated additively with one stable ID and exact unrelated history. |
| V-05c | C05I | Actual product or configured command reads tracker. Old proof refuses; fresh public affected checks/collection/acceptance recover and complete. |
| V-05d | C05I | Actual product or configured command reads tracker. Old proof refuses; fresh public affected checks/collection/acceptance recover and complete. |
| V-05e | C05 | Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. |
| V-05f | C05 | Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. |
| V-05g | C05 | Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. |
| V-05h | C05 | Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. |
| V-05i | C05 | Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. |
| V-05j | C05 | Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. |
| V-05k | C05 | Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. |
| V-05l | C02 | Changed approved field values and broadened disposition refuse stored-record validation. |
| V-05m | C05 | Public issue journey; real code/check/source/untracked/ignored/index/HEAD changes refuse without task/ledger mutation. |
| V-05n | C05 | Irrelevant ignored generated file permits exact completion. |
| V-06a | C06 | Real owner-bound revision adds tracker scope before implementation, invalidates readiness, then fresh public stages record and complete without resetting history/count. |
| V-06b | C04, C06 | Direct out-of-scope path check refuses; no recording request can widen frozen scope; positive revision is explicit. |
| V-06c | C09; inherited input-revision guards | Real live operation prevents revision; existing revision suite covers reserved/unknown ownership. |
| V-06d | C06 | Stale owner-bound revision refuses byte-for-byte unchanged. |
| V-07a | C07 | Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. |
| V-07b | C07 | Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. |
| V-07c | C07 | Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. |
| V-07d | C07 | Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. |
| V-07e | C07 | Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. |
| V-07f | C07 | Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. |
| V-07g | C07 | Each required family independently absent/missing/failed/stale/blocked/inconclusive/not_run; controlled negative ledger states, no seeded positive journey. |
| V-07h | C07, C08; inherited collection coverage/rerun cases | Missing/failed collection evidence and missing/replaced actual rerun/execution/log refuse; existing admission coverage cases retain their evidence limit. |
| V-07i | C07C | Coherent changed observed collector receipt/ledger reuses producer session; final gate refuses. Invented observation also refuses. |
| V-07j | C07D | Real separately admitted correct/missing_evidence/blocker decisions cannot complete. |
| V-07k | C07S | Change acceptance observed terminal/ledger/decision coherently to each prior observed actor session; final gate refuses all relationships. |
| V-07l | C07C | Both required conditional-stage receipts and underlying evidence individually missing/replaced refuse. |
| V-07m | C07S, C07D; inherited acceptance policy matrix | Unresolved finding/current-ledger mismatch and unfinished non-accept decisions refuse; missing proof is not a known issue. |
| V-07n | C07, C09 | Individually vary run/input/policy/flow/candidate identities and wrong task/request references; no publication or state mutation. |
| V-08a | C08, C07C, C08R | Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. |
| V-08b | C08, C07C, C08R | Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. |
| V-08c | C08, C07C, C08R | Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. |
| V-08d | C08, C07C, C08R | Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. |
| V-08e | C08, C07C, C08R | Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. |
| V-08f | C08, C07C, C08R | Current required records, execution/logs, role receipts, conditional receipts/proof independently missing or replaced; coherent check/log/local-digest replacement cannot reuse old admitted acceptance. Historical superseded proof is outside current eligibility. |
| V-09a | C09 | Actual reserved/running actor plus controlled unknown actor state refuse despite result bytes; no successor or correction charge. |
| V-09b | C09 | Actual reserved/running actor plus controlled unknown actor state refuse despite result bytes; no successor or correction charge. |
| V-09c | C09K | Real required check owns command lock while blocked by external synchronization; controlled unknown verifier with retained result refuses. |
| V-09d | C09K | Real required check owns command lock while blocked by external synchronization; controlled unknown verifier with retained result refuses. |
| V-09e | C09C | Two synchronized controller processes publish at most one exact completion; losing request refuses or reuses it. |
| V-09f | C09 | Stale/boolean version, wrong task/candidate/decision requests preserve ledger and observed workspace. |
| V-09g | C09C | Real second process changes code while recording is paused after tracker write; replacement final gate refuses and preserves edit/approval. |
| V-10a | C10 | Kill real recording process before/after atomic tracker write; fresh coordinator rereads exact entry, retries without duplicate ID and completes only after recording. |
| V-10b | C10 | Kill real recording process before/after atomic tracker write; fresh coordinator rereads exact entry, retries without duplicate ID and completes only after recording. |
| V-10c | C10 | Kill real completion process before exclusive publication, after durable record, and after ledger replacement; exact reload/retry preserves bytes/version/count/history. |
| V-10d | C10 | Kill real completion process before exclusive publication, after durable record, and after ledger replacement; exact reload/retry preserves bytes/version/count/history. |
| V-10e | C10 | Kill real completion process before exclusive publication, after durable record, and after ledger replacement; exact reload/retry preserves bytes/version/count/history. |
| V-10f | C10D, C02 | Partial/conflicting publication/recording is retained; drift after durable publication refuses reconciliation; missing persisted publication is not recreated. |
| V-10g | C10D, C02 | Partial/conflicting publication/recording is retained; drift after durable publication refuses reconciliation; missing persisted publication is not recreated. |
| V-11a | B11 | Accepted shared-budget public journey: clone exact accepted external run at count three completes; original later real failed check refuses fourth correction and completion. Clone is focused final-gate evidence, not a second independent review. |
| V-11b | B11 | Accepted shared-budget public journey: clone exact accepted external run at count three completes; original later real failed check refuses fourth correction and completion. Clone is focused final-gate evidence, not a second independent review. |
| V-11c | C07D, B11 | Admitted capability blocker and exhaustion retained through intervention/opened/response/reload; acknowledgement does not grant completion authority. |
| V-11d | C07D, B11 | Admitted capability blocker and exhaustion retained through intervention/opened/response/reload; acknowledgement does not grant completion authority. |
| V-12a | C05N | Execute actual CLI recording/complete/replays; Draft 2020-12 validates produced completion and frozen manifest plus independent invalid controls and runtime invalid declarations. |
| V-12b | Contract/source self-check; C01/C02/C05N/C10 | Consolidated commands match executable entry points and retained records. Local-only qualification, inherited failure and skips explicit; independent reference corroboration remains with discovery. |
| V-12c | C05N | Execute actual CLI recording/complete/replays; Draft 2020-12 validates produced completion and frozen manifest plus independent invalid controls and runtime invalid declarations. |
| V-12d | Contract/source self-check; C01/C02/C05N/C10 | Consolidated commands match executable entry points and retained records. Local-only qualification, inherited failure and skips explicit; independent reference corroboration remains with discovery. |

## Native evidence and retained reports

Current native/source identity is the 597-file manifest
`.quality/reports/T-005.2-native-final-evidence.sha256`, SHA-256
`701297e5671ae255e66dc3085b9507497d55d75ec8232c161c7b1d4e41d586b1`.
It covers tracked and untracked non-report source/authority bytes (excluding
unrelated .DS_Store files and this mutable implementation report). Its per-file
hashes were rechecked after the native run; current comparison hashes also match.
Producer/stage for all evidence below: this guided implementation invocation.
Policy: AGENTS.md, docs/development.md and package verification revision 1.

| Exact command / governed scope | Current result and raw evidence |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k test_completion -v` / all 18 new completion cases | PASS, 18 tests; `/tmp/T-005.2-completion-final-evidence.log`. This includes public failing behavior/correction, recording, drift, CLI/schema and real process interruption. |
| `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k test_acceptance_v09_mixed_budget_revision_and_eligibility_at_limit -v` / inherited mixed-budget journey extended with completion | PASS, `/tmp/T-005.2-budget-final.log`; unchanged relevant test/runtime bytes since that targeted execution except fixture additions that default off for this journey. The current aggregate independently reran this case. |
| `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p test_architecture.py` / all declared runtime imports and architecture declarations | PASS, 5 tests; `/tmp/T-005.2-architecture-native-final-02.log`. Runtime/policy bytes remain current; the aggregate also reran this gate. |
| `python3 tools/check_contracts.py --root .` / repository registry | PASS, 8 subsystems / 48 references; `/tmp/T-005.2-contracts-final.log`. This is structural registry validation, not delivered-contract reconciliation or behavior qualification. |
| `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python tools/verify.py` / all maintained suites, architecture, registry and installed-profile drift | **FAILED**, 7 checks / 1 failed, `/tmp/T-005.2-aggregate-final-evidence.log`. Orchestrator: 318 tests, 1 inherited documentation failure, 20 macOS sandbox-exec skips. All 89 actor-operation tests pass in this current owning constituent, including the 18 new tests and shared-budget journey. Root: 312 tests pass with 32 optional analyzer-environment skips. Other suites, architecture, registry and profile (112 compared paths) pass. Reuse constituent evidence; no redundant standalone actor rerun is claimed for current bytes. |

The sole current failure is
`test_retrieval_surface.RetrievalSurfaceTest.test_current_markdown_links_resolve`:
`docs/code-organization-cleanup-plan.md` references absent
`code-organization-cleanup-task-map.json`. The same failure occurs against an
untouched HEAD archive; `/tmp/T-005.2-head-retrieval.log` retains that execution.
This task did not edit the official plan or invent the missing map. A clean
required aggregate is **not** claimed; the documentation owner must resolve this
out-of-scope prerequisite under appropriate authority, then the native gate must
be rerun. Acceptance retains this outstanding native obligation.

Schema tests use real produced completion/manifest instances and Draft 2020-12
valid/invalid controls; syntax/schema validation alone is not behavioral evidence.
The 20 sandbox-exec cases and 32 optional analyzer tests did not execute and are
not qualified by the passing checks. No live provider/sbx check was run.

Retained current public journeys and raw artifacts:

- V-01: `/tmp/tmpkzp00oo3/repo` and `/tmp/tmpkzp00oo3/runs/run-flow`.
- V-02/V-03: `/tmp/tmp3c3j_wxs/repo` and `/tmp/tmp3c3j_wxs/runs/run-flow`.
- Execution/HEAD observations: `/tmp/T-005.2-retained-final-evidence.log`.
  Both invoke the same current owning tests directly, retaining their disposable
  occurrences after assertions. Each external run contains baseline/candidate,
  real failed/passed check execution/logs, prompts/observed terminal receipts,
  collection/rerun, admitted decision, ledger and completion.json. Both verify
  unchanged HEAD. The manifest also includes dependent future task T2; it is not
  released/selected/launched, and next.txt is absent. Prior retained runs/logs are
  historical evidence, not the current source binding.

Optional sidecar instrumentation began run
`run-20261116T143304Z-009bbfb3f873` under `.git/personal-skills/run-evidence/runs/`.
A later wrapper invocation rejected argument order before executing the native
check (`/tmp/T-005.2-architecture-final.log`). The active skill's skip-on-failure
rule prohibited further evidence operations in this invocation. Native checks
ran directly with the truthful outcomes above; optional instrumentation is
incomplete and the open sidecar requires normal recovery by the next implementer
invocation before beginning another run. This is not a behavioral or native-gate
success, and no lifecycle closure is invented.

Raw fail-first: `/tmp/T-005.2-fail-first.log` rejects the old implementation because
complete_task does not exist. Historical unsuccessful implementation/test setup
runs remain under `/tmp/T-005.2-*.log`; they are not current successful evidence.
The inherited broken task-map documentation link was reproduced in an untouched
HEAD archive: `/tmp/T-005.2-head-retrieval.log`. No official plan was changed.

Measurement originals (shared workspace, JSON plus sibling .txt):
`.quality/reports/T-005.2-baseline-01.{json,txt}` (scripts/tests) and
`.quality/reports/T-005.2-architecture-baseline-01.{json,txt}` (root tests).
Original pairs are retained through correction; no replacement starting state.
Comparison-01 is incomplete due to Python 3.11 f-string compatibility errors;
those bytes were corrected. Comparison-02 is a complete historical comparison.
Current comparison paths and affected-function rationales are recorded below.
No reports travel with a commit; isolated consumers must explicitly copy the
same relative .quality/reports JSON/text pairs and retained /tmp proof directories.

## Current measurement and retained-structure assessment

Original (actual pre-edit) reports:

- `.quality/reports/T-005.2-baseline-01.json` and
  `.quality/reports/T-005.2-baseline-01.txt`: all 39 Python files under
  skills/task-orchestrator/scripts and skills/task-orchestrator/tests.
- `.quality/reports/T-005.2-architecture-baseline-01.json` and
  `.quality/reports/T-005.2-architecture-baseline-01.txt`: supplemental actual
  pre-edit root tests capture before the architecture declaration change.

Current reports:

- `.quality/reports/T-005.2-final-evidence-comparison.json` and
  `.quality/reports/T-005.2-final-evidence-comparison.txt`: complete, compared to the
  original baseline across every changed/new implementation and test Python path.
- `.quality/reports/T-005.2-architecture-comparison-final.json` and
  `.quality/reports/T-005.2-architecture-comparison-final.txt`: complete, compared
  against the supplemental baseline; root architecture test bytes remain current.

The baseline and current inventories/hashes, project binding, settings/check/tool
identities and full profile were validated. No original before-state gap, uncovered
Python scope, rename or extraction is claimed. New functions have no before symbol;
that is absence, not a numeric zero. Untouched siblings are not attributed changes.
Documentation/schema measurement is N/A; their native/schema obligations remain.
Historical incomplete comparison-01 and subsequent complete comparisons are retained.
No dependency provisioning or installation-root fallback was used.

The following are advisory retained breaches in the delivery comparison above.
All other affected functions stay within targets; untouched above-target functions
need no task-local rationale. CC is cyclomatic complexity; statements/arguments
are the reported Ruff native counts, not inferred zeros.

| Affected function(s) | Known before → after | Cohesion, cleanup considered and retained alternative cost |
|---|---|---|
| completion_workflow._request_authority | new → CC 12 | Exact request/run/task/candidate/decision matching and idle ownership must finish before effects. A generic identity predicate would obscure the distinct refusal actions; retain the short explicit guard sequence. |
| completion_workflow._required_actor_proof | new → CC 13 | One observed-session inventory governs producer, collector, prior actor and conditional-review separation. Per-role functions would repeat that inventory or pass mutable partial proof through several owners. Existing check/collection owners still validate their own evidence. |
| completion_workflow.completion_context | new → CC 24, statements 53 | Candidate, accepted decision, tracker exception, raw preflight/producer records and terminal-role proof are one exact snapshot. Concrete check/collection/decision validators are already reused. A raw-actor snapshot helper could shorten this function, but would pass ledger/candidate/proof state while hiding which bytes the final acceptance binds. Retain the visible read/validate sequence; publication remains in complete_task. |
| completion_workflow.complete_task | new → CC 17 | Reload, retained-record conflict checks, exclusive publication, then ledger receipt/state persistence form one transaction with one lock. Splitting publication and persistence into independently callable operations would weaken the interruption/replay ownership. Small storage effects remain delegated to the existing storage owner. |
| issue_recording.expected_tracker | new → CC 11 | Additive replacement, stable provenance and monotonic history checks govern the same managed Markdown entry. A generic tracker/parser abstraction would add format authority outside scope; a separate block helper would shuttle prefix/ranges/provenance without another consumer. |
| actor_lifecycle._admit_actor_outcome | CC 12 → 12 | The preflight result digest is captured at its existing admission boundary. Moving it to completion would silently bless changed raw bytes. Keep this small binding with the admission; no broader lifecycle refactor. |
| candidate_checks.inspect_candidate | CC 26 → 26 | Producer raw-result digest belongs to the candidate inspected after terminal admission. Capturing it elsewhere would weaken the exact producer/candidate binding; existing baseline/scope transaction remains intact. |
| review_collection.validate_current_collection | CC 11 → 11 | Only propagate the narrow final-gate tracker exception into the existing candidate loader. It remains beside rerun/provenance validation; another collection validator would duplicate the inherited authority. |
| input_revision.revise_inputs | CC 29 → 30, statements 58 → 60 | Freeze the explicitly declared tracker configuration with the existing owner-authorized revision transaction. Moving just that field to another writer could publish mixed authority; keep its two-line copy beside other frozen fields. |
| run_authority.init_run | CC 16 → 17, statements 67 → 69 | Same declaration is frozen at initialization. A second configuration write would detach it from initial input identity; initialization and revisions remain their existing owners. |
| ledger.validate_ledger | CC 10 → 16 | New completed-state invariants join the existing state-specific dispatch: accepted selected task, completion receipt, no active attempt/operation. A dedicated completed-state helper could improve navigation with more rules; for this one guard it would separate the new terminal-state rule from its dispatch without reducing responsibilities. |
| operation_scheduling._reservation_options | CC 40 → 41 | The terminal completion receipt stops new reservations before active-work routing. A separate scheduler or new completion policy would duplicate this single terminal check; unrelated routing cleanup remains out of scope. |
| operation_scheduling.status_run | CC 15 → 21 | Project final-gate eligibility and recording blockers from the same original atomic ledger snapshot, preserving evidence-refresh actions. Completion validation stays with completion_workflow. A separate projection helper could shorten the status composer but would pass the original/projected ledger and action state across another seam for this single consumer. |
| task_manifest.validate_task_manifest_structure | CC 19 → 20 | New tracker shape is already extracted to validate_issue_tracker, keeping concrete declaration validation separate. The remaining one dispatch belongs in the task-field loop; replacing the existing loop/manifest validator would widen scope. |
| controller.build_parser | statements 53 → 57 | Two commands use one small shared CLI handler and the existing parser owner. A second parser module solely for two request-taking commands would complicate command discovery; no new parsing policy is duplicated. |
| ActorOperationsTest.producer_run / producer_run.initialize | arguments 6 → 8; initialize CC 9 → 13 | Explicit fixture inputs add frozen tracker configuration and a real future task to expose unintended advancement. An opaque options bag would hide authority inputs. Setup remains per occurrence and existing actor/Git/check builders are reused, avoiding a parallel success-seeding harness. |
| ActorOperationsTest.test_acceptance_v09_mixed_budget_revision_and_eligibility_at_limit | statements 66 → 76 | Extend the existing genuine three-cycle mixed-budget journey with completion-at-limit, later failure refusal and durable intervention/acknowledgement observations. A second full budget journey would duplicate expensive actors/checks and drift from the shared invariant; the exact accepted external-run clone is explicitly limited final-gate proof. |

The two new modules form an explicit concern boundary: the completion owner holds
locking/publication order and consumes existing evidence owners; the adapter owns
only Markdown representation, stored-entry validation and the one-path workspace
comparison. No module imports the controller or receives its namespace. The
existing actor test owner retains the composed public scenarios and reuses its
own workflow helpers; splitting it now would move unrelated predecessor test
orchestration into a new mixin solely to share setup.

## Remaining route and qualification limits

Required architecture gate → fresh task-maintainability-review →
task-contract-registry-updater → fresh independent task-review-discovery →
separate fresh task-acceptance-review. The implementation invocation does not start
any of those review roles. The required architecture gate has current passing evidence. The first
outstanding review stage is fresh task-maintainability-review, followed by registry
updater, fresh independent discovery and separate fresh acceptance. An inherited native failure is not a successful aggregate gate
or a waiver; its owner disposition remains visible for acceptance.

Markdown is the supported additive adapter; other declared formats require an
approved adapter. Input relationship declarations are reviewed facts, not runtime
source-dependency inference. Reviewer prompts prohibit edits/recording, but YOLO
does not enforce filesystem isolation. Interruption tests prove bounded process
reconciliation, not power-loss durability. Local scripted roles qualify controller
wiring, not live sbx/provider/model identity, containment or semantic review quality.
T-006 and the owner's first useful live sbx proof remain unrun and separately owned.


Report transfer: all named measurement JSON/text pairs and native/source manifests
are shared in this worktree at their exact .quality/reports paths. Current raw
logs and retained fixture directories are shared at the exact /tmp paths above.
An isolated reviewer must receive those files/directories explicitly; ignored
reports do not travel with commits. No independent review was launched.
