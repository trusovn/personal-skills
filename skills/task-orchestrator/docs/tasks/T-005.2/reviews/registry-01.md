# T-005.2 staged contract registry reconciliation

`REFERENCE_UPDATE: UPDATED`

The existing staged updates cover the delivered contract delta. No additional
registry or reference edits were needed.

## Scope and authority

Reconciled the Git index against HEAD
`8a4bb7748bcf54dfe51bab36b4380b78df4becc8` using the [task brief](../brief.md),
[consolidated controller contract](../../T-005/controller-contract.md), staged
implementation and schemas, and [maintainability review](maintainability-04.md).

| Staged authority | Git blob |
|---|---|
| `docs/contracts/task-orchestrator.json` | `2e1e5b4eae2bee85e7ce636206a0ba1305d34b99` |
| `docs/contracts/index.json` | `ca5463cae8f2efbbed05eb80adefea8d08e0271e` |
| `skills/task-orchestrator/references/architecture-map.md` | `2ea583b20c47da4081e707b1abca7834a88049d5` |

## Contract delta

- Frozen issue-tracker configuration and coordinator recording preserve the
  approved disposition and its history. Completion validates actual stored
  bytes. The tracker-only comparison exception requires both tracker input
  flags to be false. Other workspace evidence remains exact.
- Exact completion binds the request and current evidence, publishes a single
  record, and persists its receipt in the ledger. The workflow revalidates proof
  after publication and ledger persistence. It can reconcile an exact pending
  publication after interruption and retains a refused new publication under
  the command lock when cleanup succeeds.
- The registry preserves `IF-004`, `ART-002`, `ART-007`, and `ART-009` and adds
  `ART-010` for approved known-issue recording.

The staged root README, orchestrator architecture map, operator guide, and
reference index describe or route to the delivered interface. The module
development README and root project map still point to the correct owners.
No agent routing changes were needed.

## Verification and remaining gates

- `python3 tools/check_contracts.py --root . --write-index` reproduced the staged
  index. `python3 tools/check_contracts.py --root .` passed with 8 subsystems and
  49 indexed plan references.
- `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p test_architecture.py`
  passed all 5 tests. `git diff --cached --check` passed.
- The inherited aggregate failure remains open. The cleanup plan links to the
  missing `code-organization-cleanup-task-map.json`. The documentation owner
  owns that repair under separate scope. Fresh independent discovery must
  corroborate the current references and obtain current aggregate evidence,
  followed by a separate acceptance decision. See the
  [prior acceptance review](acceptance-01.md).
