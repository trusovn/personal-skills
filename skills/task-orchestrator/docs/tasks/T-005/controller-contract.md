# T-005 controller contract — acceptance, recording and completion

Submission interface for T-006. T-005.1 is independently accepted; T-005.2 is an
implementation submission awaiting its required independent reviews. The
[T-005.2 implementation record](../T-005.2/implementation.md) owns current local
proof, native failures, report locations and qualification limits. This contract
consolidates the accepted [T-004 interface](../T-004/controller-contract.md) and
[T-005.1 acceptance interface](../T-005.1/controller-contract.md); their assignment,
check, collection, decision and conditional-review formats remain authoritative.

## Operating sequence and authority

Use `scripts/controller.py` from the installed/source skill directory. Public
operations are `init`, `status`, `reserve`, `launch`, `observe`, `stop`, `intervene`,
`revise-inputs`, `inspect-candidate`, `check-candidate`, `check-collection`,
`record-issues` and `complete`. `run-next` remains a reporting stub. No operation
here commits, releases dependencies, selects another task, provisions tools or
runs a live sbx pilot.

The public loop is preflight → implementation → inspect-candidate → reserved
verify/check-candidate → fresh independent semantic_review/check-collection →
separate acceptance. Failed required checks or an admitted authorized blocking
review can request correction. Initial work is cycle zero; check, review and
explicit environment repairs share three corrections. At count three current
passing proof and acceptance can still complete; unresolved failure cannot.
Missing proof returns to its evidence owner. Blocked authority/capability and
exhaustion retain their evidence and are relayed through `intervene` in the active
chat. A recorded acknowledgement grants no authority.

Frozen actor profiles and fresh observed-session rules are unchanged. Reviewer
assignments prohibit product edits and tracker writes. These are assignment
rules under approved sbx/YOLO assumptions, not enforced edit isolation. Required
conditional maintainability/registry receipts remain preparation-declared,
coordinator-supplied proof; this interface does not launch those owners.

## Declaring a tracker and its input relationships

The optional task-manifest field `issue_tracker` has exact fields:

```json
{
  "path": "docs/known-issues.md",
  "format": "markdown",
  "implementation_input": false,
  "check_input": false
}
```

Preparation must establish the actual relationships. These booleans are reviewed
input declarations, not automatic dependency inference. An actor cannot change
them. The path must also occur explicitly in `allowed_paths`. Initialization and
an authorized input revision freeze this configuration. Without a declaration,
the default path is `docs/known-issues.md`, format Markdown, with conservative
input relationships (both true). No tracker is required or created without an
approved deferral. An undeclared path or relationship change requires the existing
owner-authorized `revise-inputs` route at an idle safe boundary and fresh preflight
and affected evidence. Revision cannot preserve old eligibility or reset counts.

The supported adapter adds readable, delimited Markdown entries to existing
prose at either the default or declared path. It preserves unrelated content and
records each stable finding/issue ID, task, original approval operation/session/
candidate, every approved disposition field and the admitted finding history.
Existing managed entries reuse the stable ID and retain the ledger's approval
history. Actual content must equal that expected from the acceptance launch
snapshot and unchanged approved findings; a receipt alone is insufficient.
Duplicate IDs, deleted unrelated history, missing/changed fields or broader
rationale/consumers refuse. Unsupported declared formats stop for an approved
format adapter. There is no universal tracker schema or JSON tracker migration.
Symlink trackers and frozen-authority document paths are refused.

An authorized coordinator alone invokes recording. It cannot create an approval,
waive proof or broaden a disposition. Discovery and acceptance never record it.

## Exact recording and completion requests

First inspect current authority:

```sh
python3 scripts/controller.py status --run-dir RUN
```

Save `request.json` with exactly:

```text
expected_version: status.state_version (positive integer)
task_id: status.task_id
candidate_sha256: status.candidate_sha256
decision_sha256: status.evidence.acceptance.sha256
```

Then, only if an approved known issue needs recording:

```sh
python3 scripts/controller.py record-issues --run-dir RUN --request request.json
```

Recording returns `recorded` plus absolute tracker `path` and `sha256`, or
`not_required`. Recording owns no ledger transition, so the same request version
can be used immediately for completion:

```sh
python3 scripts/controller.py complete --run-dir RUN --request request.json
```

Equivalent controller callables, using `Path` run directories:

- `record_issues(run_dir, request)`;
- `complete_task(run_dir, request)`; and
- `status_run(run_dir)`.

Invalid requests return `status=refused`, a concrete `reason` and `next_actions`;
the completion refusal also returns the retained publication path when present.
CLI refusals return nonzero. Recording write failure blocks completion and leaves
the admitted acceptance judgment unchanged. Temporary tracker bytes are replaced
atomically; this is not a power-loss guarantee. Interrupted complete entries can
be validated and reused by a replacement coordinator without another issue ID.

## Final gate and tracker exception

`completion_workflow` owns one `RunCommandLock` transaction. It reloads frozen
run/task/input/policy/flow identity, requires terminal ownership and no unresolved
operational blocker, then revalidates current readiness, implementation candidate,
checks/execution/logs, independent collection/rerun, required conditional proof,
admitted decision and observed role receipts. Raw preflight and inspected producer
result bytes are digest-bound; old runs without those identities need fresh
preflight/producer inspection. Later evidence operations supersede old acceptance.
No success filename, cached status, raw acceptance output, known issue or weaker
profile can replace required proof. Acceptance must remain a fresh separately
observed `accept`, with no unfinished duty or unresolved blocking finding.

Only the configured tracker may differ from the accepted workspace, only for
unchanged approved issues and only when both input declarations are false.
Validation removes that single path from the workspace files/status comparison;
HEAD, index tree and every other observed path remain exact. Actual stored
recording is validated separately. Product/check consumers of the tracker require
fresh affected candidate/check/collection/acceptance evidence after recording.
Other code, config, source-document, visible-untracked, explicitly evaluated
ignored-input, HEAD or index drift refuses old-proof completion. Irrelevant ignored
outputs retain the inherited exclusion behavior. The exception is available to
recording/completion validation, not ordinary stage admission or reservations.

`status_run` adds `completion`, `pending_completion_path` and `completion_blocker`.
`completion_eligible` now means the final proof and recording requirements pass;
`acceptance_decision` still exposes the separate judgment when recording is owed.
A completed run is terminal (`state=completed`) with its selected task accepted,
original counts/history preserved and no dependency-release bookkeeping.

## Publication, replay and bounded reconciliation

ART-007 is the single external `RUN/completion.json`, declared by
[completion.schema.json](../../../assets/completion.schema.json). The record binds
its exact original request, run/task/candidate/input/policy/flow identities,
admitted decision digest/path, required evidence references, known issues,
validated tracker digest/path, correction count and truthful limitations. Success
returns `status=completed`, `path=completion.json` and the record as `completion`.
The ledger's `completion={path,sha256}` binds the exact published bytes.

Publication uses exclusive durable storage before atomic ledger replacement.
An exact retry after publication but before state persistence revalidates current
proof and reconciles that exact record once. A retry after a lost response returns
the same record without changing version, findings or count. Stale versions,
wrong task/candidate/decision, conflicting/partial bytes, missing persisted
publication, changed proof or unknown/live ownership refuse without overwriting
records or publishing a second completion. A changed candidate cannot inherit an
old decision. Inspect `retained_path`, `pending_completion_path`, `completion_blocker`
and the original request/proof before retrying. Interventions remain available;
there is no automatic recovery service or power-loss claim.

## Evidence and successor limits

The implementation record maps V-01–V-12 and finite child cases to current tests,
real files/Git/checks/processes, stored-record validation and interruption proof.
The composed journeys use real failing product checks, actual code corrections,
fresh scripted observed sessions, independent reruns and separately admitted
acceptance. Scripted roles control responses/edits, not successful stage records.
They prove local controller wiring, not semantic reviewer judgment, runtime-enforced
reviewer isolation, provider/model identity or real sbx containment. T-006 retains
the full coordinator instruction delivery and separately authorized live pilot;
the owner's first useful sbx proof is not complete. Independent discovery and
separate acceptance of this submission remain required.
