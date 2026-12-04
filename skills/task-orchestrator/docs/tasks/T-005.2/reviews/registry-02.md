# T-005.2 contract registry reconciliation

`REFERENCE_UPDATE: UPDATED`

## Scope and authority

Reviewed staged tree `04f435295ba03305c99c356c26a3066cc81e8976` against
HEAD `8a4bb7748bcf54dfe51bab36b4380b78df4becc8`. The
[task brief](../brief.md), [controller contract](../../T-005/controller-contract.md)
and staged implementation and tests define the scope. The
[correction handoff](../correction-03.md) identifies the affected boundary.
[Maintainability-05](maintainability-05.md) records its independent review
and architecture result for that tree.

## Contract delta and discovery references

The staged implementation adds frozen tracker configuration, coordinator
recording of approved dispositions, and exact completion from current accepted
proof and verified tracker bytes. The [earlier reconciliation](registry-01.md)
covers the main delta. This pass reconciled the subsequent F-04 correction.

When completion refuses after a ledger persistence or revalidation failure,
it attempts to restore the prior ledger under the command lock. If that
restoration fails, the refusal reports both errors and returns
`retained_path=completion.json`. The file stays in place because the durable
ledger may still reference its exact bytes. When restoration succeeds or was
unnecessary, refusal cleanup can archive a new publication and report a
separate archival error. Exact replay still requires current proof. This
preserves the planned exact publication and receipt semantics.

Updated the coordinator interface (`IF-004`) and exact completion artifact
(`ART-007`) in `docs/contracts/task-orchestrator.json`. The resulting blob is
`400162ae1a93e847fc3b9f860d04decce6e36159`. Regeneration reproduced the staged
index blob `ca5463cae8f2efbbed05eb80adefea8d08e0271e`. The staged registry also
retains `ART-002`, `ART-009` and the new recording reference `ART-010`.

The staged architecture map already describes failed restoration and
publication retention. The operator guide, reference index, module development
README, root README, project map and root agent routing were checked.
The staged discovery references needed no further edits.

## Verification and remaining gates

- `python3 tools/check_contracts.py --root . --write-index` and
  `python3 tools/check_contracts.py --root .` passed with 8 subsystems and
  49 indexed plan references. These are structural checks.
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p test_architecture.py`
  passed all 5 tests. Log at `/tmp/T-005.2-registry-architecture.mZL8Tb`.
- `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k completion_f04 -v`
  passed the maintained rollback regression. It exercises a real completion
  publication and ledger write, candidate drift, an injected rollback write
  failure, stale refusal and exact replay after proof is restored.
  Log at `/tmp/T-005.2-registry-f04.k7C9mS`.
- `git diff --check` passed for this registry edit. Maintainability-05 records
  existing whitespace in the staged historical acceptance report.

The registry edit and this report are in the worktree for inclusion in the
discovery candidate. Fresh independent task-review-discovery is the next task
stage, followed by separate task-acceptance-review. Maintainability-05 records
the aggregate profile-drift failure and 20 containment plus 32 optional
analyzer skips. The environment owner owns profile reconciliation and the
coordinator owns the auxiliary staged scope decision. Live sbx/provider
qualification remains future work.
