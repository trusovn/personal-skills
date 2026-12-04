# Personal Skills

This repository is the canonical editable source for general-purpose personal
agent skills used by the Local Workbench.

## Development

Start with the [project map](docs/project-map.md) and
[setup and verification guide](docs/development.md) to install `requirements-dev.txt`
in the project virtual environment. Run the owning focused
suite first; use `python3 tools/verify.py` for repository-wide local verification.
It reports optional skips and excludes live model evals and dependency installs.
The [contract index](docs/contracts/index.json) routes to currently implemented
reusable surfaces. Source and installed skills are separate; checking drift does
not refresh an active installation.

## Layout

```text
skills/
├── README.md
├── <skill-name>/
│   ├── SKILL.md
│   └── <skill-owned references, scripts, fixtures, or evals>
└── task-implementation-flow/
    ├── README.md
    └── <flow-skill>/
        ├── SKILL.md
        └── <skill-owned references, scripts, fixtures, or evals>
```

Each directory containing a `SKILL.md` is the complete skill-owned package. Its
frontmatter `name` is the identifier used by workbench profiles and installers.
Keep files used only by one skill inside that skill's directory. Shared
repository-level runtime tooling is separate: when a skill or flow explicitly
names a shared script/schema as a dependency, that dependency must also be
installed or copied.

Current source skills:
- `architecture-guardrails`
- `ask-user-questions`
- `ai-flow-foundation`
- `bounded-task-implementer`
- `foundation-readiness-review`
- `idea-brief`
- `idea-challenger`
- `idea-investigator`
- `ollama-delegate`
- `project-delivery-plan`
- `project-direction`
- `project-bootstrap`
- `project-plan-verification`
- `repo-foundation`
- `senior-code-review`
- `session-handoff`
- `skill-creator`
- `task-acceptance-review`
- `task-brief-designer`
- `task-contract-registry-updater`
- `task-maintainability-review`
- `task-preflight`
- `task-review-discovery`
- `task-verification-designer`
- `task-orchestrator`
- `testing-discipline`

## Installation and shared integrations

### Preferred development-profile installation

For a local Git repository that should receive the normal development skill set,
including this source repository, use the canonical installer rather than
manually copying individual skills and shared helpers:

```bash
python3 /path/to/personal-skills/scripts/install_development_skills.py \
  /path/to/target-repo
```

The predefined development profile (`development`) starts at repository-stage
project direction and installs the foundation and delivery-planning skills,
the seven task-implementation-flow skills, `senior-code-review`,
`ollama-delegate`, `testing-discipline`, and `session-handoff`. Pre-repository
idea work (`ask-user-questions`, `idea-challenger`, `idea-investigator`, and
`idea-brief`), the specialist `skill-creator`, and the explicitly invoked
`task-orchestrator` remain separate installs. The profile also installs the
shared workflow/runtime/evidence files required by the current bounded
implementation integration plus the Ollama delegation runtime and its local
model-alias configuration, plus the portable measurement runtime, shipped defaults
and analyzer pins listed in the [measurement guide](scripts/measure-maintainability.md).

The installer:

- locates source skills and shared helpers relative to its own script path;
- copies complete selected skill packages into `.agents/skills/` while preserving
  their source-relative nested layout;
- copies `skills/README.md` to `.agents/skills/README.md` as the concise usage,
  input, output, and call-order guide for the installed profile;
- replaces only those selected skill directories on rerun, so stale files inside
  a managed package are removed without deleting unrelated local skills;
- updates only the explicitly managed shared files under `.agents/scripts/`;
- preserves existing target `AGENTS.md` content and adds/updates one marked
  project-local skill-resolution block;
- validates the staged evidence/runtime installation before replacing managed
  targets and runs the installed `run_evidence.py ... availability` check again
  after replacement;
- installs into a genuine unborn target repository (a fresh `git init` with no
  commit yet): workflow identity and both availability gates report the unborn
  state explicitly without creating a commit or fabricating one;
- supports using the source repository as the target because all selected files
  are staged before managed destinations are replaced; and
- is safe to rerun as the normal update mechanism for this profile.

To refresh the project-local installation in this source repository itself, run:

```bash
python3 scripts/install_development_skills.py .
```

### Checking the installed profile for drift

The installer also has an explicit read-only check mode that compares an
installed development profile with its canonical source without changing
anything:

```bash
python3 /path/to/personal-skills/scripts/install_development_skills.py \
  --check /path/to/target-repo
```

The check never installs, stages copies, refreshes, writes files or Git
metadata, or starts an evidence run. It compares every file in each selected
skill package (references, evals, and setup files included), the installed
profile guide, every explicitly managed shared script/config/schema under
`.agents/scripts/`, and the marked `AGENTS.md` block against the source
projection, applying the same transient exclusions as installation
(`__pycache__`, `*.pyc`, `.DS_Store`, `node_modules`). Source-side
enumeration follows directory symlinks exactly as install-time copying
does, so content linked into a selected source package is compared like any
other file the installer copies; installed trees are never traversed
through inner symlinks. Acyclic directory aliases — several links to one
directory, or a link to an existing sibling directory — are copied by the
installer and therefore compared at every linked path; only a link that
closes a directory cycle back to one of its own ancestors fails with
`cannot enumerate source skill directory: <path>: directory cycle` and
exit 2. Unmanaged bytes never
cause drift: unselected skills, non-selected scripts, other `.agents`
content, and `AGENTS.md` text outside the marked block are not compared.

Results and exit semantics are stable for human and subprocess callers: the
check prints one JSON object with `match`, `compared_paths`, and the
changed, missing, and unexpected managed paths in `differences`; exit 0 means
the managed projection matches, exit 1 means managed drift (including a
missing installation), and exit 2 means the check itself failed — unusable
source or target, required content that cannot be read or whose directory
cannot be enumerated, or malformed/ambiguous `AGENTS.md` markers — and a
failure never reports a match. Source inputs are
resolved relative to the installer's own location, not the caller's working
directory. The check compares only current bytes and retains no versions:
refresh deliberately by rerunning the installer between check invocations.

**Maintenance contract for future skill changes:**
The implementer and maintainability reviewer consume a target project's
`docs/code-organization.md` when present or equivalent explicitly routed
guidance. The installer ships those consumers but does not copy this source
repository's organization policy into target projects or own their policy files.
An absent standalone policy does not block unrelated projects.

`scripts/install_development_skills.py` is part of the distribution surface.
Any change that renames, moves, adds, or removes a skill that belongs in the
`development` profile, or changes shared runtime files required by those skills,
must inspect and, when needed, update `DEVELOPMENT_SKILL_SOURCES`,
`PROFILE_SKILLS_README`, `SHARED_SCRIPT_FILES`,
`tests/test_install_development_skills.py`, and this installation documentation
in the same change. Root `AGENTS.md` repeats this rule so an agent working on
future skill updates sees it before finishing.

### Manual/project-specific installation

This source repository keeps editable skills under `skills/` and shared tooling
under `scripts/`. For a project-local manual installation, use the project's
`.agents/` namespace rather than adding agent infrastructure to the
application's own top-level directories:

```text
project/
└── .agents/
    ├── skills/
    │   └── <selected skills>
    └── scripts/
        └── <shared tooling required by those skills>
```

A skill-owned directory is the complete package only for files owned by that
skill. Shared scripts/schemas explicitly named by the skill or flow are separate
runtime dependencies and must be copied when that integration is wanted.

Current shared integrations:

| Capability | Project-local files | Required? |
| --- | --- | --- |
| Workflow fingerprinting | `.agents/scripts/workflow_version.py` | Only when workflow identity/fingerprinting is wanted |
| Generic runtime identity | `.agents/scripts/runtime_context.py`, `.agents/scripts/runtime-context.schema.v1.json` | Only when trusted runtime identity is supplied/consumed |
| Bounded-run evidence | `.agents/scripts/run_evidence.py` plus the workflow-version and runtime-context files above | Optional in ordinary guided use; may be made mandatory by an explicit repository/user/machine contract |
| Python measurement | `.agents/scripts/measure_maintainability.py` and its adjacent helpers/defaults/pins | Optional advisory measurement; explicit `setup --root <target>` provisions target-native dependencies |
| Ollama cloud delegation | `.agents/skills/ollama-delegate/`, `.agents/scripts/ollama_delegate.py`, `.agents/scripts/ollama-models.json` | Only when a bounded task should be delegated to an Ollama-backed model through the configured local daemon |

`workflow_version.py` supports both this source repository layout
(`skills/` + `scripts/`) and the project-local installation layout
(`.agents/skills/` + `.agents/scripts/`). Shared tooling is resolved from the
same installation root as the active skills tree: `scripts/` beside `skills/`
in this source repository, or `.agents/scripts/` beside `.agents/skills/` in a
project-local installation. Task skills should refer to that canonical shared
tooling convention rather than hardcode repository-root script paths.

`ollama-delegate` follows the same installation-root rule. Its adjacent
`ollama-models.json` is intentionally a small, editable provider-specific alias
file rather than a permanent catalog. The skill documents how an agent should
check the current official Ollama cloud catalog, distinguish it from locally
known models, request a one-time `ollama pull <model>:cloud` from the user when
needed, and update the JSON deliberately rather than silently substituting a
model.

An unchanged copied skill keeps the same fingerprint because absolute
filesystem location is not part of the fingerprint. For source-repository
skills, Git-aware tracked/non-ignored-untracked discovery remains authoritative.
For an explicit project-local installed skills tree, package files are read from
the installed skill directory itself using the same skill-owned exclusions, so
an application repository may ignore `.agents/` without erasing workflow
identity.

`bounded-task-implementer` remains usable without the run-evidence integration.
Missing optional shared tooling must not accidentally turn a normal standalone
bounded task into a formal/orchestrated workflow.

See `scripts/runtime-context.md` for the runtime identity contract and
`scripts/run-evidence.md` for evidence lifecycle, snapshot, recovery, and
deterministic-check semantics. Unborn-repository support covers installation,
workflow identity, and the availability check only; the run-evidence
collector's `begin`/`finish`/`recover` lifecycle still requires a resolved
HEAD.

## Portable maintainability measurement

Measure Python files or folders without changing skill behavior:

```sh
python3 scripts/measure_maintainability.py setup --root .
python3 scripts/measure_maintainability.py measure scripts tests
```

See [setup, baseline comparison, report fields, and verification](scripts/measure-maintainability.md).
Use [plan section 5](docs/project-plan.md#5-lifecycle-and-decision-rules) for current
feedback policy: below-target growth is information only; retained affected
breaches need proportionate rationale. Native required checks keep their policy.
The development profile installs this runtime as `.agents/scripts/measure_maintainability.py`
with adjacent helpers, shipped defaults and installation-owned pins. Each target
`.quality/maintainability.toml` or `.quality/ruff.toml` overrides its corresponding
default independently. Invalid present settings fail. Setup and measurement select
the same `--root`; measurement never installs packages. Target environments and
reports stay under `.quality/` and survive profile refresh. The Radon/Ruff values
remain advisory and do not change CI or native hard checks.

## Workflow version fingerprints

Every directory containing a `SKILL.md` is versionable through one canonical
deterministic tool:

```bash
python3 scripts/workflow_version.py bounded-task-implementer
```

The tool prints JSON with the skill ID, a SHA-256 fingerprint, the current Git
commit, current branch (or `null` for detached HEAD), repository dirty state,
and workflow dirty state. A repository whose HEAD still names its unborn first
branch reports `repository_commit` as `null` with the unborn branch in
`repository_branch`; that unborn identity is explicit, fabricates no commit,
and is replaced by the first real commit. An actual Git failure remains a
reported error and is never reported as a missing first commit. For source-repository skills, the fingerprint is derived from the current contents
and relative paths of tracked plus non-ignored untracked files inside that skill
directory. For an explicit installed skills tree beside the active shared scripts,
the same fingerprint framing reads the installed package files directly instead
of applying the target application's Git ignore policy. Both modes exclude obvious
transient files such as `__pycache__`, `*.pyc`, `.DS_Store`, and `node_modules`, plus
root-level development-only `evals/` and `tests/` directories.

This fingerprint answers "what workflow definition is present?" and is kept
separate from repository provenance. `repository_commit` and
`repository_branch` identify the checked-out Git state, while
`repository_dirty` and `workflow_dirty` show whether the repository or this
workflow differs from committed state. Unrelated repository changes therefore
do not change a skill fingerprint. There are no manually incremented per-skill
versions. The unborn, first-commit, and later committed states keep one
fingerprint for equivalent package bytes; only the commit identity tracks Git
HEAD.

Fingerprint semantics are a compatibility contract. Changes to input
selection/exclusion, path normalization, canonical ordering, hash framing, or
the hash algorithm can redefine fingerprints even when skill contents have not
changed. Do not change those semantics silently; treat such a change as an
explicit compatibility/versioning decision.

The mechanism intentionally versions only the skill-owned package in this
iteration. Do not add ad-hoc external dependency rules to individual skills;
extend the canonical tool later if a concrete shared runtime dependency makes
that necessary.

## Shared agent runtime context

External agent runtime identity uses a small provider-neutral contract in
`scripts/runtime-context.schema.v1.json` with loading/validation support in
`scripts/runtime_context.py`. Launcher-specific adapters may later normalize
trusted launcher/session metadata into that contract; consumers do not need
Codex-, OpenCode-, Ollama-, or provider-specific branches.

Runtime identity is optional. Missing trusted context normalizes to
`identity_source: "unavailable"` with unknown fields left `null`; LLM
self-identification is never canonical identity. See
`scripts/runtime-context.md` for the trust boundary, API, and CLI.

## Optional bounded-run evidence

`scripts/run_evidence.py` can capture raw begin/finish facts around
`bounded-task-implementer` invocations without changing the normal guided
workflow contract. It records Git-local run state, immutable begin/finish
worktree snapshot identities, canonical workflow fingerprint, optional runtime
context, optional task association, and raw deterministic-check execution
facts. It does not generate diffs, change statistics, scores, or acceptance
verdicts.

Evidence storage lives under the worktree's Git metadata and does not require a
`.gitignore` change. In ordinary guided use, instrumentation is best-effort:
missing or failed evidence tooling does not make an otherwise valid bounded
implementation fail. A repository/user/machine contract may opt into stricter
requirements separately.

Parallel multi-agent execution against one worktree is not supported by this
iteration of run evidence. Concurrent run claiming and its coordination must be
implemented separately before multi-agent use is treated as supported.

## How the skills fit together

These skills are a toolkit, not one mandatory pipeline. Start at the point that
matches the state of the work and use only the stages that reduce meaningful
uncertainty or risk.
### From an idea to a usable project foundation
```text
raw idea
  -> idea-challenger        optional pressure test
  -> idea-investigator      optional evidence-backed investigation
  -> idea-brief             portable early planning seed
  -> project-direction      owner-editable goals, priorities, and boundaries
  -> project-bootstrap      project charter and minimum foundation plan
  -> ai-flow-foundation     only when the product/runtime calls a model in its data/process flow
  -> repo-foundation        materialize the approved repository foundation
       -> architecture-guardrails when maintainability guardrails are planned
  -> foundation-readiness-review
  -> project-delivery-plan  when multi-task delivery needs a shared flow and handoff plan
  -> project-plan-verification  fresh-agent check before task planning
```
Not every project needs every idea stage. Enter at `project-direction` when the
desired experience and tradeoffs need clarification, or at `project-bootstrap`
when the objective and repository scaffold are already clear. Run
`ai-flow-foundation` before foundation materialization only when the product
or runtime itself has model-dependent behavior, so provider, validation,
deterministic-test, retry, and side-effect boundaries are part of the
materialization handoff. Coding-agent development or maintenance alone does not
trigger it; `repo-foundation` owns agent-legible repository setup for every
project.

`project-bootstrap` decides whether maintainability/architecture guardrails are
needed; `repo-foundation` owns their repository placement and integration. When
that capability is `ADD` or `REPAIR`, use `architecture-guardrails` to establish
the smallest useful deterministic architecture gate without redesigning the
product architecture.

`foundation-readiness-review` checks the resulting repository from a fresh
operator's perspective and recommends the cheapest safe delivery route. For
deeper SDD planning, go to the separate SDD repository.

`project-delivery-plan` is the lightweight default bridge from a ready
foundation to multi-task delivery when full SDD is unnecessary. It makes
end-to-end data/process/state flow, interfaces, artifacts, invariants, and task
handoffs explicit without pre-solving task-local implementation. Run
`project-plan-verification` with a fresh agent before implementation to
independently check scope, producer/consumer closure, interface/state
consistency, task coverage, and dependency composition. Use full SDD instead
when foundation readiness or project risk requires deeper specification
artifacts.
### Implementing a bounded change

The normal human-driven path is deliberately lightweight:

```text
clear request or task brief
  -> task-brief-designer       when the implementation contract has gaps
  -> task-verification-designer
                               required for a supplied executable task package
  -> task-preflight            required ready preflight for that package
  -> bounded-task-implementer  implementation and progressive verification
  -> architecture gate + task-maintainability-review
                               when repo policy requires maintainability review
  -> task-contract-registry-updater
                               when the repository uses implemented-contract
                               discovery and a durable cross-task contract changed
  -> task-review-discovery     fresh session publishing current evidence
                               whenever independent review is required
  -> task-acceptance-review    separate fresh decision that admits the
                               discovery report and decides every finding
  -> coordinator recording     approved deferrals are recorded by the human
                               coordinator before authorized continuation
```
For small, unambiguous **unpackaged conversational** work, go directly to
`bounded-task-implementer`; it performs a compact self-preflight. A supplied
executable task package always follows verification design and ready preflight
first. Packaged guided readiness is compact canonical `preflight.md`, bound to
the brief, scope and verification revision, with complete proof feasibility and
referenced decision context. Feasible future tests may be absent; indispensable
capability gaps block. Reasoned coverage revisions need focused new readiness;
expected implementation/report effects alone do not force rediscovery. On
packaged entry the implementer verifies current applicable readiness without
becoming the readiness owner, and its submission maps every verification
scenario ID to current evidence or an explicit blocked/unchecked reason and
next owner.
When the repo declares a required
maintainability gate, run that gate and a fresh `task-maintainability-review`
before the contract-registry stage, fresh discovery evidence and functional
acceptance. Every required-review submission names the first outstanding
applicable stage and the complete ordered remainder; a conditional stage
counts only with evidence current for the submitted bytes, and an implementation
correction, including a tests-only correction, re-enters the stages it affected
before fresh discovery and acceptance. When acceptance approves a bounded non-material
deferral, the coordinator (human or AI acting within the approved task authority)
alone records it before authorized advancement, in `docs/known-issues.md` (or
the repository's declared tracker and format). The AI coordinator needs no new
human confirmation for that recording; requirement/proof waivers and unresolved
material-risk decisions remain with the owner. Repeated recording preserves the
stable issue ID, acceptance provenance and history; recording failure blocks
advancement. Discovery and acceptance never write the tracker. A relevant later preflight
or acceptance reassesses recorded known issues against its own task's
exposure and obligations — unchanged compatible exposure preserves the
deferral, changed exposure routes through the record's follow-up owner, and
unrelated issues trigger no broad issue search. Use `testing-discipline`
alongside implementation
or review when behavioral evidence, test design, or QA risk is material. Use
`senior-code-review` for general diff/PR review when the stricter focused review
contracts are not needed. Use `ollama-delegate` when a separate Ollama-backed
model should independently inspect the repository under one of the installed
skill contracts; its V1 repository tools are intentionally read-only.

Significant changed tests, evaluations, fixtures and harness code are a risk
reason for the existing conditional maintainability review. Significance follows
ownership, dependencies, scenario authority, isolation, oracle structure or
harness behavior. An ordinary assertion edit alone does not require this review;
a tests-only label never waives an affected required review.

The detailed guided, maintainability-gated, and high-assurance variants are
documented in
[`skills/task-implementation-flow/README.md`](skills/task-implementation-flow/README.md).
That guide also explains how to follow the plan's intended result through the
current work report to the evidence and next action, without copying progress
into the plan.
### Task orchestrator status

`task-orchestrator` is an experimental, incomplete high-assurance execution
path, not the default way to run the skills above. Its controller currently
supports frozen-input initialization, status/reservation/revision, and reserved
actor launch, observation, stop requests and intervention history. Terminal
preflight can admit readiness. The controller can inspect terminal implementation
or correction work, run candidate-bound checks and admit fresh independent
collection with collector-owned reruns and finding history. Failed checks use the
shared bounded correction budget. A fresh separate acceptance reviewer can now
admit candidate-bound decisions and dispositions, authorize review-driven correction,
or return missing proof to its owner. The coordinator can record unchanged
approved bounded issues and publish one exact completion after revalidating
current proof and actual tracker content. Status exposes final eligibility,
retained completion and blockers. `run-next` remains a legacy refusal/reporting
stub. See the
[operator guide](skills/task-orchestrator/references/operator-guide.md) for commands
and qualification limits. Plan-to-manifest preparation, automatic recovery and
unattended end-to-end execution remain unimplemented. The completion submission
still requires independent discovery and separate acceptance; real sbx/provider
qualification remains future work.
Use it only when its current controller contract is specifically needed and
the required manifest/policy inputs already exist. Otherwise run the bounded
flow directly under human coordination.
### Supporting skills

- `ask-user-questions` supplies a consistent clarification protocol when a
  consequential decision cannot safely be inferred.
- `ollama-delegate` runs a bounded second-model repository inspection through a
  configured Ollama daemon without granting write or shell tools.
- `session-handoff` preserves verified context between sessions or agents.
- `skill-creator` creates, validates, and evaluates skills in this source repo.

Edit skills in this source repository, validate them here, and redistribute
using the installation conventions defined above.


<!-- contract-registry-flow:root-readme:begin -->
## Implemented-contract discovery in the delivery flow

For projects that enable machine-readable contract discovery, the end-to-end flow distinguishes intended and implemented system state:

```text
project-bootstrap
  -> ai-flow-foundation (when the product/runtime calls a model)
  -> repo-foundation
  -> foundation-readiness-review
  -> project-delivery-plan
  -> project-plan-verification
  -> task brief
  -> separate verification design (required for a supplied executable task package)
  -> ready preflight
  -> bounded implementation
  -> deterministic architecture validation
  -> maintainability review
  -> contract-registry synchronization
  -> independent review discovery
  -> acceptance review
```

Planning artifacts (`project-plan.md`, `task-map.json`, task briefs) may describe future contracts. `docs/contracts/*.json` describes reusable contracts that are currently implemented. Stable plan IDs paired with their owning plan path connect the two when a planned contract materializes. The registry indexes these pairs as `<plan-path>#<id>` so separate plans can reuse short IDs. Executable declarations and code/tests remain the underlying authority.
<!-- contract-registry-flow:root-readme:end -->

## Archived delivery documents

Completed delivery documents were archived and retired. Some qualification was
incomplete; future issues will use new work. The future-work catalog remains
active in [docs/future-work/FEATURE-MAP.md](docs/future-work/FEATURE-MAP.md).

Fixed archive tag: `archive/documentation-pre-cleanup-2026-10-14`.
Exact commit: `0ad1706cecc6f7d115e510762bf74c58d732cb6a` ([original docs](https://github.com/trusovn/personal-skills/tree/0ad1706cecc6f7d115e510762bf74c58d732cb6a/docs)).
Recover it in a fresh directory:

```sh
git init delivery-history
git -C delivery-history fetch --no-tags https://github.com/trusovn/personal-skills.git refs/tags/archive/documentation-pre-cleanup-2026-10-14:refs/tags/archive/documentation-pre-cleanup-2026-10-14
git -C delivery-history rev-parse archive/documentation-pre-cleanup-2026-10-14^{commit}
git -C delivery-history switch --detach 0ad1706cecc6f7d115e510762bf74c58d732cb6a
```

Check that the printed commit equals the exact SHA above. Historical verdicts and
unrun qualification limits remain as originally recorded. Composition tests use
owned local inputs under `tests/fixtures/review-composition/`; archive recovery
is not required to run them.
