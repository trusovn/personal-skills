# Post-mortem: Revised Task-Orchestrator Planning Cycle

Date: 2026-08-06

Status: retrospective only; this document does not approve or change the
planning package

## Executive summary

The work did not stall because too little time was spent on planning. It
stalled because the kind of work changed without a corresponding change in
scope, process, or definition of done.

The intended result was a high-level implementation plan based on the approved
revised direction. The actual result became a detailed architecture package
for a durable workflow engine: an implementation plan, architecture guide,
canonical transition model, four direction deltas, a candidate map, operating
and retrieval updates, eval changes, and extensive document-regression tests.

Most review findings were reasonable. The central problem was that each fresh
reviewer was asked to search a growing and still-changing contract for any
possible inconsistency. Corrections often introduced new concepts or changed
owner-visible decisions. That made earlier review evidence stale and gave the
next reviewer a larger surface to inspect.

The main lesson is:

> To reach a high-quality result faster, decide the planning level first,
> freeze what “done” means at that level, and defer lower-level completeness to
> an explicitly named later stage.

A good high-level plan could probably have been completed in one day. A
complete, crash-recoverable orchestration architecture is a different and
larger deliverable.

Token use was substantial, but it was a secondary symptom. The primary cost
was finishing the day without a confidently approved result.

## Intended outcome

The original request was to revise the forward-looking task-orchestrator plan
so unfinished work followed `direction-revised.md` rather than the old Stage 3
framing.

A sufficient high-level result would have contained:

- an accurate account of what MVP-2 had already implemented and proved;
- a small number of delivery stages derived from the revised direction;
- a purpose, boundary, dependency, and observable exit for each stage;
- candidate seams that could later become bounded task briefs;
- explicit non-goals and deferred architecture decisions; and
- clear draft/approval status.

It did not require every status transition, crash window, recovery counter,
notification replay rule, or successor-run invariant to be fully designed
immediately. It only needed to say where those questions must be resolved
before dependent implementation begins.

## Actual outcome

The staged surface grew to 18 files with roughly 2,700 added lines. It now
contains, among other things:

- a roughly 600-line implementation plan;
- a roughly 570-line architecture guide;
- a roughly 250-line transition model;
- four direction-delta documents;
- changes to the governing direction and current operator/retrieval surfaces;
  and
- roughly 550 new lines in a retrieval/document test.

This is no longer merely a high-level plan. It is a substantial target
architecture and governance specification.

The work nevertheless produced useful results. It clarified, for example:

- launch-ready versus completion-ready;
- reviewer acceptance versus durable task acceptance;
- authority publication ownership;
- correction and recovery limits;
- post-confirmation flow revision and successor runs;
- task-set preparation and proof-gate ownership; and
- notification as a non-blocking convenience.

The day was not wasted. Architecture discovery happened successfully, but it
happened inside a planning-approval loop. That made completion hard to
recognize.

## What happened

The cycle was approximately:

1. Draft a high-level plan and candidate map.
2. Connect the draft to current skill, retrieval, eval, and test surfaces.
3. Add an architecture guide to help future task briefing.
4. Ask fresh reviewers to find inconsistencies across the direction, plan,
   guide, map, and related staged files.
5. Discover owner-visible decisions that had not been settled at
   implementation-grade precision.
6. Record those decisions as new direction deltas.
7. Propagate each delta across the growing document and test surface.
8. Find either a missed propagation point, a conflict introduced by the new
   rule, or a deeper state-model gap.
9. Repeat without a stable approval boundary or a rule for deferring detailed
   design.

There were about twelve separate review launches. Several correction threads
also exceeded the repository's intended 25–35-tool-call checkpoint; one
central thread exceeded 200 calls. The important meaning of that number is not
the token bill. It is that the work had plainly ceased to be one bounded
correction task.

## What went well

### The findings were generally substantive

The reviewers usually cited exact passages and described plausible
implementation consequences. Findings about lifecycle meaning, recovery,
authority, and gate ownership could genuinely lead separate task authors to
build incompatible behavior.

### Unnecessary complexity was challenged

The notification discussion is a good example. Once it became clear that
notification was a convenience rather than a readiness requirement, the owner
pushed the design toward a best-effort publication that blocks nothing.

Similar useful decisions were made about per-task correction accounting,
recovery limits, and successor behavior.

### Current implementation history was preserved

MVP-2 was generally treated as inherited evidence rather than erased. A new
direction still has to account for implemented commands, persisted states, and
existing contracts.

### The real product complexity became visible

“Submit tasks and leave” sounds like prompt routing. In practice it involves
durable execution, process ownership, partial failure, independent review,
bounded correction, authority management, replay-safe effects, lineage, and
dependency advancement.

Discovering that is valuable. The mistake was failing to reclassify and
re-scope the work once it became visible.

## What went wrong and why

### 1. The planning level was never frozen

Four different kinds of work became mixed together:

1. **Direction:** what experience and boundaries the owner wants.
2. **High-level plan:** what stages prove that experience.
3. **Architecture:** how state, ownership, recovery, and effects work.
4. **Implementation preparation:** what bounded tasks and tests build it.

Each level depends on the previous one, but a level does not need every lower
level to be complete before it can be approved.

The cycle effectively required the high-level plan to be as complete as an
implementation-ready state machine. “Done” therefore moved farther away every
time another architecture question appeared.

### 2. The review target was unbounded

“Review these documents for inconsistencies with the direction and related
staged files” has no finite end condition.

It permits review of every statement, every related staged file, current and
historical contracts, every implied transition, and any missing detail that
could produce divergent implementation.

As the staged set grew, “related staged” grew with it. A clean review became
harder after every correction, even when the correction was good.

### 3. New product decisions were treated as document fixes

Several findings required the owner to choose new behavior:

- whether notification failure blocks anything;
- whether correction needs a task-wide ceiling and what it is;
- how many recoveries are allowed;
- whether successor runs reset counters;
- whether flow changes require a successor; and
- how verification gaps affect acceptance.

When a finding requires a new owner-visible choice, the governing contract is
changing. The correct response is to pause, resolve and approve that decision,
then restart downstream design from the new baseline.

Instead, each new decision and all of its downstream propagation were folded
into the same running review loop.

### 4. Current-versus-target compatibility was not settled early

Two later findings illustrate this:

- existing `task.ready` meant “eligible to launch,” while new prose used
  “ready” for completed work; and
- existing `revise-flow` behavior conflicted with immutable, digest-bound
  startup authority.

These were not obscure edge cases. A focused survey of current states,
commands, and contracts before target design would probably have found both.

This is the kind of “pre-research” that was missing. External or web research
was not the main need.

### 5. Too many documents repeated the same rules

Status order, correction limits, recovery, notification, and successor
semantics appeared across direction documents, deltas, plan, architecture
guide, transition model, implementation map, current skill/operator guidance,
and tests.

Every repetition created another place where meaning could drift. Reviewers
often found real drift, but the document structure made drift likely.

One concern should have one canonical owner. Other artifacts should link to it
and summarize only what is necessary locally.

### 6. The draft was promoted before approval

The draft was connected to current retrieval, operator, skill, eval, and test
surfaces before it was approved. This created avoidable questions about which
plan governed unfinished work and whether current guidance described target or
implemented behavior.

Draft planning artifacts should remain isolated. Promotion into current
operating surfaces should be a separate small task after approval.

### 7. Reviews restarted instead of continuing

Implementation handoffs repeatedly recommended a fresh
`task-acceptance-review`, but the next prompt usually started another broad
consistency audit.

That lost stable finding IDs, a frozen coverage ledger, exact byte identity,
and a clear distinction between regression review and new design discovery.

Fresh eyes are useful. Fresh scope after every fix is expensive and makes
convergence unlikely.

### 8. Verification protected wording better than meaning

The retrieval tests became good at detecting missing links and expected
phrases. They could not prove that the lifecycle was complete or that two
prose rules composed safely after a crash.

This made every correction mechanically expensive while the important
semantic question still required another broad reviewer pass.

Document tests are useful for machine-consumed contracts and retrieval. For
planning semantics, a traceability table and focused design review are usually
better evidence than large collections of phrase assertions.

## Were the findings repetitive?

Usually not word-for-word, but many belonged to the same unresolved families:

| Family | Examples |
|---|---|
| Lifecycle/status | reviewer `ACCEPT` vs task acceptance; `ready` vs `completion_ready`; ownership of `run.complete`; missing normal reviewer/correction states |
| Correction/recovery | per-finding vs per-task limits; correction ten; recovery exhaustion; successor reset; lineage; aggregate correction cycles |
| Authority | publication owner; digest-bound bytes; `revise-flow`; successor confirmation; draft authority |
| Notification | active delivery vs attempt; retries; blocking behavior; ambiguous replay |
| Stage ownership | task-set preparation; recovery ownership; synthetic gates vs real pilots; exit evidence |

The individual findings were often new. The recurrence shows that a canonical
model was missing or changing. After the second or third finding in one family,
the right move is to model that family once—not patch another sentence.

## The main improvement: optimize for time-to-trustworthy-result

The answer is not to plan less. Proceeding from a weak plan can be much more
expensive than spending another day on design.

The answer is to sequence quality work so each artifact proves exactly what it
needs to prove:

1. Make important decisions at the earliest stage where they are necessary.
2. Deliberately defer decisions that do not yet block the current artifact.
3. Give every review a finite contract, so “safe to advance” has a concrete
   meaning.

Deferral is not hand-waving when it names the owning stage, the decision that
must be made, and the gate that prevents premature implementation.

## Planning for dummies

### Step 1: Decide what kind of document you are making

Finish this sentence before starting:

> At the end of this work, I want to be able to decide ________.

Examples:

- Direction: whether this is the experience and boundary I want.
- High-level plan: whether these stages are the right path to the outcome.
- Architecture: whether the system can be built coherently and safely.
- Task brief: whether one implementer can execute the change without inventing
  requirements.

For the planning task, the answer should initially have been:

> whether the proposed stages are the right path from MVP-2 to the revised
> desired experience.

It should not have been:

> whether every future failure and state transition is already specified.

### Step 2: Define “done” before drafting

For a high-level implementation plan, “done” can mean:

- the current foundation is represented accurately;
- every direction outcome maps to a stage or an explicit deferral;
- every stage has a purpose, boundary, dependency, and exit proof;
- future architecture decisions have named owners and deadlines/gates;
- no draft is presented as approved or implemented; and
- the owner can approve the path without approving every internal mechanism.

If a reviewer requests detail beyond this, decide whether it exposes a real
plan contradiction or belongs to later design. Do not expand automatically.

### Step 3: Check what already exists

Create a small current-versus-target table before designing:

| Concern | Current behavior | Desired behavior | Action |
|---|---|---|---|
| Status vocabulary | What `ready` means now | What the direction needs | Keep, rename, or split |
| Flow revision | Current `revise-flow` | Confirmation-bound authority | Identify compatibility work |
| Review | Current reviewer contract | Independent acceptance | Record the gap |
| Finalization | Current behavior | Commit before completed readiness | Assign design ownership |
| Recovery | Current state/counters | Bounded continuation | Decide now or name its design gate |

This short survey prevents the plan from accidentally using familiar words
with incompatible meanings.

### Step 4: Separate decisions from open questions

An open question is not automatically a plan defect.

| Question | Needed to approve this plan? | Action |
|---|---|---|
| What outcome must Stage 1 prove? | Yes | Decide now |
| Does notification block readiness? | Usually no | Assign to design unless the plan claims it does |
| Exact recovery counter mutation | No | Assign to state-model design |
| Which stage owns recovery behavior? | Yes | Name the owning stage |

A question blocks the current artifact only if that artifact cannot be
understood or approved without the answer.

### Step 5: Write the smallest useful artifact

A high-level plan usually needs:

- three to five stages;
- one outcome and exit proof per stage;
- a short dependency map;
- explicit non-goals;
- an open-design-questions table; and
- seams for future task briefs.

Avoid detailed counter ordering, crash windows, and replay semantics unless the
current decision truly depends on them.

When those details become necessary, stop and start an architecture task. Do
not quietly turn the plan into an architecture specification.

### Step 6: Run one comprehensive but finite review

The first reviewer should answer:

- Does the plan preserve the direction?
- Is every required outcome owned by a stage?
- Does any stage add owner-visible behavior silently?
- Is current implementation evidence described accurately?
- Are unresolved architecture decisions clearly assigned?
- Can the plan later be split into bounded design and implementation tasks?

Ask the reviewer to batch all findings and name the broken planning rule or
invariant. This reduces sentence-by-sentence whack-a-mole.

### Step 7: Triage before fixing

Place each finding in one bucket:

1. **Plan blocker:** contradicts the direction or prevents the stage path from
   achieving it.
2. **Direction decision:** needs a new owner choice; pause and approve it
   separately.
3. **Later design work:** important, but not required to approve the high-level
   path; assign it to a named design candidate.
4. **Not an issue or accepted residual risk:** record why and move on.

This is how quality and speed coexist. Treating all four buckets as “edit all
documents now” caused the endless loop.

### Step 8: Correct one consolidated batch

Fix all accepted plan blockers together. If several findings share one root
cause, repair the invariant once and update only directly dependent surfaces.

Do not promote the draft or update operator guidance, evals, and tests unless
that promotion is part of the current approved deliverable.

### Step 9: Run targeted acceptance review

The next reviewer gets:

- the finite plan acceptance criteria;
- exact files and revision identity;
- preceding finding IDs and dispositions;
- correction evidence; and
- explicitly deferred design rows.

Its primary question is:

> Were the agreed blockers corrected without a directly related regression?

It is not asked to restart unlimited architecture discovery.

### Step 10: Approve with named obligations

A strong high-level plan may still say:

- approve the canonical state model before briefing candidate D1-03;
- resolve notification semantics before they can gate Stage 1;
- reconcile `revise-flow` compatibility during the foundation audit; and
- do not begin dependent implementation until those gates pass.

That is not a weak plan. It is a plan that puts detail where it can be decided
with the right information.

## Recommended artifact sequence

### 1. Direction

Owns desired experience, scope, priorities, trust, intervention, and the
meaning of successful completion.

### 2. High-level delivery plan

Owns stages, dependencies, first useful proof, stage exits, deferrals, and
architecture decision gates.

### 3. Architecture design

For a stateful orchestrator, owns vocabulary, durable-state ownership,
transitions, failure/recovery behavior, replay rules, current-state
compatibility, and expensive-to-reverse decisions.

### 4. Candidate and task design

Owns bounded changes, files/interfaces, acceptance criteria, failure cases,
tests, and verification commands.

### 5. Implementation and acceptance

Implements one bounded task and independently reviews its exact task-owned diff.

Implementation acceptance should not be used to finish unresolved product or
architecture design.

## How the SDD workflow could help

The useful SDD pieces for this case are:

1. **Survey** the current controller, commands, states, and active authority.
2. **Classify size** so autonomous recoverable orchestration is not treated as
   a small document edit.
3. Apply **Clarify** reasoning to terms from which two engineers could build
   different behavior.
4. Use **Design** for the state/ownership model and ADRs after the high-level
   path is approved.
5. Use **Sequences** for normal, correction, interruption, finalization, and
   successor flows.
6. Use **Tasks** only after the relevant design decisions are accepted.

The most useful habit is stage separation with fresh-context handoffs. Each
stage re-reads durable inputs instead of relying on one huge conversation to
remember evolving decisions.

Running the entire SDD pipeline mechanically could itself overproduce. Since
`direction-revised.md` already serves much of the product-spec role, reuse the
gates and separation rather than duplicating every artifact.

## How to use the review skills

### `project-direction`

Use once to confirm that the high-level plan preserves the approved owner
experience, priorities, scope, trust, and intervention boundaries.

Do not repeatedly restart this audit after every correction. Continue from a
frozen traceability ledger.

### `task-acceptance-review`

Use after a bounded correction with the exact request, scoped diff, preceding
findings, finite coverage ledger, and correction evidence.

It is a good fit for proving that agreed findings were corrected. It is not a
substitute for unresolved architecture design.

### `senior-code-review`

Use for implemented code or once as a final risk-oriented check of a stable,
implementation-grade design.

Its whole-change merge-gate posture is too broad for repeatedly reviewing a
draft high-level plan.

### A planning-review gap

A useful technical-plan review should distinguish:

- direction contradiction;
- missing stage ownership;
- correctly deferred design question;
- premature implementation detail; and
- optional improvement.

Use that protocol manually a few times before creating another skill. Skills
are best at making a known process repeatable, not discovering the process.

## Reusable review contract

```text
Review target: high-level implementation plan, not implementation-grade
architecture.

Source of truth: <exact approved direction revision>.

In scope: <exact plan files>.
Out of scope: historical cleanup, operating-surface promotion, detailed state
machine completeness, and task-level tests unless the plan claims those
details are already decided.

Required review rows:
1. Every direction outcome maps to a stage or explicit deferral.
2. No stage changes owner-visible scope, trust, intervention, or readiness.
3. Existing implementation evidence is represented accurately.
4. Every stage has an observable exit and later drill-down seam.
5. Open architecture decisions are assigned before dependent tasks.

Batch all blockers in one pass. Classify other observations as deferred design
or optional improvement. “Clean” means safe to approve at high-level-plan
altitude, not that every implementation detail is specified.
```

## Practical stop and escalation rules

Stop and re-scope when:

- a high-level plan needs a second normative architecture companion to remain
  understandable;
- a finding requires a new owner-visible outcome, stop rule, permission, or
  trust decision;
- the governing direction changes after downstream review starts;
- a third finding appears from the same unresolved model family;
- “related files” expands beyond the named review packet;
- an unapproved draft correction requires operating docs, evals, and tests;
  or
- the 25–35-tool-call checkpoint arrives without a nearly complete bounded
  result.

The correct output then is a short re-scope proposal, not another large fix.

## Faster path for similar task-orchestrator work

1. Survey current states, commands, persistence, `revise-flow`, and MVP-2
   evidence.
2. Write a current-versus-target gap table.
3. Draft only the high-level plan and candidate map.
4. Assign unresolved status, recovery, notification, and successor semantics
   to named architecture candidates.
5. Run one project-direction review against a fixed acceptance contract.
6. Triage findings and resolve genuine direction decisions separately.
7. Apply one consolidated plan correction.
8. Run one targeted task-acceptance review.
9. Approve the high-level plan and expose it only through planning/retrieval
   surfaces that clearly describe it as future work.
10. Start a separate architecture phase for the canonical model and ADRs.
11. Update operator guidance and behavioral evals only as the corresponding
    runtime behavior is implemented; do not present target behavior as current.

This does not skip architecture. It prevents architecture discovery from
making the high-level plan impossible to finish.

## Compact checklist

Before drafting:

- [ ] I can name the artifact level.
- [ ] I can finish “At the end, I need to decide …”.
- [ ] I have a finite definition of done.
- [ ] I have surveyed current contracts and vocabulary.
- [ ] I know which decisions are owner-controlled.
- [ ] I have exact allowed files and explicit non-goals.

Before review:

- [ ] The governing direction revision is frozen.
- [ ] Drafts are not presented as current authority.
- [ ] Each concern has one canonical document owner.
- [ ] Open questions have an owning stage and gate.
- [ ] Review rows and blocker rules are finite.
- [ ] The reviewer knows the artifact level.

Before correction:

- [ ] Every finding has a disposition.
- [ ] Findings are grouped by root invariant.
- [ ] Direction decisions are separate from document fixes.
- [ ] Later design is not being pulled into the current deliverable.
- [ ] Allowed paths are exact.

Before acceptance:

- [ ] The revision identity is known.
- [ ] Finding IDs and coverage rows are preserved.
- [ ] Corrected findings and credible siblings are checked.
- [ ] Deferred rows remain visible but do not block the wrong stage.
- [ ] Approval means safe to advance at the stated artifact level.

## Lesson for future skill creation

“Let’s create a skill for this simple thing” is a useful warning sign when the
thing coordinates multiple agents, durable state, recovery, independent
review, or side effects.

Before automating such a workflow:

1. Run it manually on representative cases.
2. Record where owner decisions are consistently needed.
3. Stabilize inputs, outputs, gates, and definition of done.
4. Separate optional depth from mandatory correctness.
5. Write examples of what the skill must deliberately not do.
6. Only then encode the stable path and add evals.

A skill is good at making a known process repeatable. It is an expensive place
to discover what the process should be.

## Final conclusion

The work took too long not because planning was unnecessary, but because the
process sought architecture-level certainty while still calling the
deliverable a high-level plan.

The quality-preserving shortcut is not “plan less.” It is:

- plan at one level at a time;
- inspect the current system before designing the target;
- make owner decisions explicit and freeze them;
- give reviews finite acceptance contracts;
- defer lower-level completeness to named gates; and
- approve each artifact when it is trustworthy for its intended decision.

That reaches the desired result faster while protecting against the much
larger cost of implementing from a weak or misleading plan.
