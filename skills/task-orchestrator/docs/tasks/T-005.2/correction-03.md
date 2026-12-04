# T-005.2 correction 03 — Preserve publication when ledger rollback fails

**Implemented:** Ready for review. The staged index still identifies the bytes reviewed in discovery-04. This correction is in the worktree.

## Authority and pre-edit invariant

[Brief](brief.md) AC-03 through AC-06, [verification design revision 1](verification.md), and [ready preflight with decision context](preflight.md) govern this correction. [Acceptance-01](reviews/acceptance-01.md) recorded INCONCLUSIVE and corroborated F-03's serialized refusal archival. [Discovery-04](reviews/discovery-04.md) reproduced F-04 and issued no verdict. The previous acceptance decision and the earlier F-01 through F-03 repairs remain the continuation context.

A durable completion receipt must keep its publication when ledger restoration fails or may be incomplete. A controller that detects drift after persisting the ledger still refuses. If the rollback write fails, it cannot safely archive the publication because the durable receipt may still point to it. Candidate, tracker, and retained-proof drift share that post-persistence cleanup path. The complete pre-edit row map was recorded at `/tmp/T-005.2-correction-03-row-map.md` before code or test edits.

## Correction

- `scripts/completion_workflow.py` keeps the lock through validation, rollback and possible archival. Failed ledger restoration disables archival for that refusal. The response includes the original failure, the restoration error and the retained `completion.json` path.
- `tests/test_actor_operations.py` uses the existing public accepted journey, real first ledger/publication writes, actual candidate drift and one injected rollback write error. A fresh controller refuses while stale. After exact product bytes are restored, exact replay reuses the same publication and ledger.
- `references/architecture-map.md` explains the restoration and archival ordering, retaining the previous note about archival errors. The designated registry updater owns registry attestation after maintainability.

If the write fails after the ledger was persisted, the durable ledger can still show the prior completion receipt. Status exposes the stale completion blocker and directs the operator to inspect the retained record. The fix preserves that record and keeps stale proof ineligible. No new recovery protocol is introduced.

## Verification

Run all Python commands with `PYTHONDONTWRITEBYTECODE=1` from the repository root. Raw logs are in `/tmp/T-005.2-correction-03-<label>.log`.

| Label | Command | Implementation evidence |
|---|---|---|
| red, green | `.venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py -k completion_f04 -v` | Before the fix, the maintained regression failed because refusal returned a path under refused-completions. Afterwards it passed, including stale refusal and exact replay after restoration. |
| reviewer-f04 | `.venv/bin/python /tmp/T-005.2-correction-03-reviewer-f04.py` | Discovery-04 D13 setup with a corrected oracle. Injected ENOSPC preserves the file and exact receipt digest, reports both causes and exposes the stale blocker in status. Original source at `/tmp/T-005.2-discovery-04-rollback.py` remains available with its original defect oracle. |
| original-f01-f02 | `.venv/bin/python /tmp/T-005.2-discovery-01-regressions.py Regressions` | Two prior regressions passed. |
| original-f03 | `.venv/bin/python /tmp/T-005.2-discovery-04-archive.py` | Serialized refusal cleanup and exact retry passed. |
| lifecycle | `.venv/bin/python /tmp/T-005.2-discovery-01-lifecycle.py` | Five process interruption boundaries passed with process groups gone and pipes released. |
| owner | `.venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_actor_operations.py` | 93 passed in 101.224s, no skips. |
| architecture | `python3 -m unittest discover -s tests -p test_architecture.py` | Five passed, including whole declared import scope and CLEAN policy. |
| contracts | `python3 tools/check_contracts.py --root .` | Eight subsystems, 49 indexed references. Structural check. |
| retrieval | `.venv/bin/python -m unittest discover -s skills/task-orchestrator/tests -p test_retrieval_surface.py -k test_current_markdown_links_resolve -v` | Previously failing link check passed with the existing staged plan link repair. |
| worktree check | `git diff --check` | Passed for the correction diff. The prior staged acceptance report's whitespace was left intact. |

## Measurement and scope

Original B is `.quality/reports/T-005.2-baseline-01.json` and `.txt`. Its 39 embedded source hashes matched HEAD before editing. The separate original architecture B matched HEAD across 24 assets. Prior comparisons remain retained. Fresh comparison is `.quality/reports/T-005.2-correction-03-comparison.json` and `.txt`, complete full profile, two changed Python files, zero measurement errors. Use these same paths in shared checkouts or transfer both files when the reviewer uses an isolated checkout.

```text
PYTHONDONTWRITEBYTECODE=1 .quality/envs/Linux-aarch64-cpython-3.14.4-79dbf22b5bc1/bin/python .agents/scripts/measure_maintainability.py compare skills/task-orchestrator/scripts/completion_workflow.py skills/task-orchestrator/tests/test_actor_operations.py --root . --baseline .quality/reports/T-005.2-baseline-01.json --output .quality/reports/T-005.2-correction-03-comparison.json
```

`complete_task` was absent in original B. Its previous comparison measured CC 20 / 46 statements and correction-03 measures CC 21 / 50 statements with two parameters. The additional compensation branch depends on archival authority, which the locked transaction already owns. Moving the branch to a second mutating owner would spread the rule for when archival is safe. The new regression and its local injected boundary remain below advisory targets.

Correction worktree binary diff SHA-256 is `268a3225e75726d6c89e53c63e7fbe28017fdacb40490add3a2cd09153c64853`, excluding this untracked handoff file. The pre-existing staged diff remains `4bd64c656017c03833c905b6bef5d9c7605c4309d3d87d87f62a99147fdcd936`. The unrelated staged cleanup plan and maintainability skill edits remain under their separate owners.

## Coverage and next route

- Prior fail `DISC-ROLLBACK`, `V-10g` and `V-12b` have current implementation evidence in the red/green and reviewer-f04 records. The current architecture map documents the new outcome. The designated updater and fresh discovery still own the registry and interface proof for V-12b.
- Prior blocked `STAGE-REG` remains with the designated registry updater after current maintainability review. Prior blocked `SCOPE-AUX` remains with the coordinator or user. These entries retain their discovery disposition.
- Prior pass rows, with fresh independent re-admission still owned by discovery: V-01, V-02, V-03a, V-03b, V-03c, V-03d, V-03e, V-03f, V-03g, V-03h, V-03i, V-03j, V-04a, V-04b, V-04c, V-04d, V-04e, V-05a, V-05b, V-05c, V-05d, V-05e, V-05f, V-05g, V-05h, V-05i, V-05j, V-05k, V-05l, V-05m, V-05n, V-06a, V-06b, V-06c, V-06d, V-07a, V-07b, V-07c, V-07d, V-07e, V-07f, V-07g, V-07h, V-07i, V-07j, V-07k, V-07l, V-07m, V-07n, V-08a, V-08b, V-08c, V-08d, V-08e, V-08f, V-09a, V-09b, V-09c, V-09d, V-09e, V-09f, V-09g, V-10a, V-10b, V-10c, V-10d, V-10e, V-10f, V-11a, V-11b, V-11c, V-11d, V-12a, V-12c, V-12d, DISC-PUB, DISC-CRLF, STAGE-MAINT, DISC-ARCHIVE, G-NATIVE. These prior states are navigation context. The current focused commands above provide separate implementation evidence, including the representative F-01 through F-03 sibling regressions and G-NATIVE link retest.

The full `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python tools/verify.py` aggregate was left to fresh discovery. This correction is confined to one workflow owner, its integration test and the corresponding architecture reference. No current whole-gate result is claimed.

Next stage is affected independent maintainability review, then designated registry synchronization, fresh independent discovery and separate acceptance. The implementer owns the correction, discovery owns independent corroboration and acceptance owns the decision. The prior acceptance report and task plan were preserved.
