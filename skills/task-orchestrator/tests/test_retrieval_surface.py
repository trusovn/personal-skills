import importlib.util
import json
from pathlib import Path
import re
import tempfile
import unittest


SKILL_ROOT = Path(__file__).parents[1]
LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def load_controller_state():
    path = SKILL_ROOT / "scripts" / "controller_state.py"
    spec = importlib.util.spec_from_file_location("task_orchestrator_controller_state", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class RetrievalSurfaceTest(unittest.TestCase):
    def test_expected_current_references_exist(self):
        expected = (
            "references/index.md",
            "references/operator-guide.md",
            "references/architecture-map.md",
            "assets/examples/minimal-run-policy.json",
            "assets/examples/minimal-task-manifest.json",
            "assets/examples/fast-local-flow.json",
            "assets/examples/reviewed-flow.json",
            "assets/examples/strong-local-flow.json",
            "assets/flow-profile.schema.json",
            "assets/handoff.schema.json",
            "assets/step-outcome.schema.json",
            "docs/direction-revised.md",
            "docs/direction-revised-notification-delta.md",
            "docs/direction-revised-correction-and-prelaunch-delta.md",
            "docs/direction-revised-authority-state-and-recovery-delta.md",
            "docs/direction-revised-recovery-correction-and-verification-delta.md",
            "docs/direction-revised-implementation-plan.md",
            "docs/direction-revised-implementation-map.md",
            "docs/direction-revised-architecture-guide.md",
            "docs/direction-revised-transition-model.md",
        )

        missing = [path for path in expected if not (SKILL_ROOT / path).is_file()]

        self.assertEqual([], missing)

    def test_skill_routes_through_controller_and_matches_commit_policy(self):
        skill = (SKILL_ROOT / "SKILL.md").read_text()
        index = (SKILL_ROOT / "references" / "index.md").read_text()

        self.assertIn("scripts/controller.py init", skill)
        self.assertIn("scripts/controller.py run-next", skill)
        self.assertIn("scripts/controller.py inspect", skill)
        self.assertIn("scripts/controller.py revise-flow", skill)
        self.assertIn(
            "[owner-confirmed notification boundary delta]"
            "(docs/direction-revised-notification-delta.md)",
            skill,
        )
        self.assertIn(
            "[owner-confirmed correction and pre-launch boundary delta]"
            "(docs/direction-revised-correction-and-prelaunch-delta.md)",
            skill,
        )
        self.assertIn(
            "[owner-confirmed recovery, correction, and verification reconciliation delta]"
            "(docs/direction-revised-recovery-correction-and-verification-delta.md)",
            skill,
        )
        self.assertIn(
            "[correction/pre-launch boundary delta]"
            "(../docs/direction-revised-correction-and-prelaunch-delta.md)",
            index,
        )
        self.assertNotIn("scripts/codex_worker.py start", skill)
        self.assertIn("`off` or `controller_exact_paths`", skill)
        self.assertNotIn("`per-task`", skill)

    def test_notification_delta_is_incorporated_into_governing_direction(self):
        direction = (SKILL_ROOT / "docs" / "direction-revised.md").read_text()
        delta = (
            SKILL_ROOT / "docs" / "direction-revised-notification-delta.md"
        ).read_text()
        plan = (
            SKILL_ROOT / "docs" / "direction-revised-implementation-plan.md"
        ).read_text()
        guide = (
            SKILL_ROOT / "docs" / "direction-revised-architecture-guide.md"
        ).read_text()

        self.assertIn(
            "one logical idempotent notification event", direction
        )
        self.assertIn(
            "task dependencies before durable completion readiness or turn terminal\n"
            "  notification publication into a prerequisite for earlier task advancement",
            direction,
        )
        self.assertIn("Notification is a convenience", delta)
        self.assertIn(
            "Notification failure never blocks task acceptance, completion readiness, advancement, "
            "run completion, or baseline closure",
            " ".join(plan.split()),
        )
        self.assertIn(
            "A physical publisher invocation may repeat after an ambiguous crash",
            " ".join(guide.split()),
        )
        self.assertNotIn("exactly one recorded publication attempt", plan)
        self.assertNotIn("prepared notification", guide.lower())
        self.assertNotIn("must produce an active notification", direction)

    def test_draft_plan_is_not_promoted_to_current_authority(self):
        skill = (SKILL_ROOT / "SKILL.md").read_text()
        index = (SKILL_ROOT / "references" / "index.md").read_text()
        evals = (SKILL_ROOT / "evals" / "evals.json").read_text()
        notification_delta = (
            SKILL_ROOT / "docs" / "direction-revised-notification-delta.md"
        ).read_text()
        plan = (
            SKILL_ROOT / "docs" / "direction-revised-implementation-plan.md"
        ).read_text()

        self.assertIn("Status: draft successor plan for owner review", plan)
        self.assertIn("No successor technical plan is currently approved", skill)
        self.assertIn("[draft implementation proposal]", skill)
        self.assertIn("[draft implementation proposal]", index)
        self.assertIn("draft successor proposal, not approved task authority", evals)
        self.assertNotIn("the current implementation plan", skill)
        self.assertNotIn("the current implementation plan", notification_delta)

    def test_planning_route_selects_candidate_before_loading_guide(self):
        skill = (SKILL_ROOT / "SKILL.md").read_text()
        index = (SKILL_ROOT / "references" / "index.md").read_text()

        for surface in (skill, index):
            plan = surface.index("direction-revised-implementation-plan.md")
            candidate_map = surface.index("direction-revised-implementation-map.md")
            guide = surface.index("direction-revised-architecture-guide.md")
            transition_model = surface.index("direction-revised-transition-model.md")
            self.assertLess(plan, candidate_map)
            self.assertLess(candidate_map, guide)
            self.assertLess(guide, transition_model)

    def test_authority_state_and_recovery_decisions_are_consistent(self):
        direction = (SKILL_ROOT / "docs" / "direction-revised.md").read_text()
        delta = (
            SKILL_ROOT
            / "docs"
            / "direction-revised-authority-state-and-recovery-delta.md"
        ).read_text()
        plan = (
            SKILL_ROOT / "docs" / "direction-revised-implementation-plan.md"
        ).read_text()
        candidate_map = (
            SKILL_ROOT / "docs" / "direction-revised-implementation-map.md"
        ).read_text()
        guide = (
            SKILL_ROOT / "docs" / "direction-revised-architecture-guide.md"
        ).read_text()
        transition_model = (
            SKILL_ROOT / "docs" / "direction-revised-transition-model.md"
        ).read_text()
        normalized_plan = " ".join(plan.split())
        normalized_map = " ".join(candidate_map.split())
        normalized_transition = " ".join(transition_model.split())

        self.assertIn("Status: owner-confirmed", delta)
        self.assertIn("A confirmed run's flow is immutable", direction)
        self.assertIn(
            "`revise-flow` may revise only an unconfirmed proposal",
            normalized_plan,
        )
        self.assertIn(
            "compatibility with the revised direction even when the current bytes "
            "match the recorded MVP-2 result",
            normalized_map,
        )
        self.assertIn("`task.ready` means launch eligibility", normalized_transition)
        self.assertIn(
            "`task_completion.completion_ready` is a separate immutable record",
            normalized_transition,
        )
        self.assertIn(
            "three controller-authorized recovery continuations per durable task lineage",
            normalized_plan,
        )
        self.assertIn(
            "Read-only reconciliation and process cleanup do not consume",
            normalized_plan,
        )
        self.assertIn("A successful recovery does not reset", normalized_transition)
        self.assertIn("stop before authorizing a fourth", normalized_transition)
        self.assertIn("No approved task remains", guide)
        self.assertIn("Approved tasks remain", guide)
        self.assertIn("completion_ready --> RunComplete", guide)
        self.assertIn("completion_ready --> AdvanceEligible", guide)
        for heading in (
            "## Proposal and authority",
            "## Run lifecycle",
            "## Task lifecycle",
            "## Flow cursor",
            "## Attempts and recovery",
            "## Findings and correction",
            "## Finalization",
            "## Completion and advancement",
            "## Terminal status and notification",
            "## Successor runs",
        ):
            self.assertIn(heading, transition_model)

    def test_interrupted_run_routes_to_recovery_candidate(self):
        guide = (SKILL_ROOT / "references" / "operator-guide.md").read_text()
        recovery = guide.split("## Interruption and recovery", 1)[1].split("##", 1)[0]
        normalized = " ".join(recovery.split())

        self.assertIn("task-local same-thread continuation to `D1-01`", normalized)
        self.assertIn(
            "`D2-02` only when task-set position or controller-restart state must also be restored",
            normalized,
        )
        self.assertIn("delegates actor continuation to `D1-01`", normalized)
        self.assertNotIn("interrupted-run reconciliation to `D2-02`", normalized)

    def test_reconciliation_contract_is_section_scoped_and_complete(self):
        direction = (SKILL_ROOT / "docs" / "direction-revised.md").read_text()
        delta = (
            SKILL_ROOT
            / "docs"
            / "direction-revised-recovery-correction-and-verification-delta.md"
        ).read_text()
        plan = (
            SKILL_ROOT / "docs" / "direction-revised-implementation-plan.md"
        ).read_text()
        candidate_map = (
            SKILL_ROOT / "docs" / "direction-revised-implementation-map.md"
        ).read_text()
        guide = (
            SKILL_ROOT / "docs" / "direction-revised-architecture-guide.md"
        ).read_text()
        transition = (
            SKILL_ROOT / "docs" / "direction-revised-transition-model.md"
        ).read_text()

        normalized_direction = " ".join(direction.split())
        normalized_delta = " ".join(delta.split())
        normalized_plan = " ".join(plan.split())
        normalized_map = " ".join(candidate_map.split())
        normalized_guide = " ".join(guide.split())
        normalized_transition = " ".join(transition.split())

        for surface in (normalized_delta, normalized_direction):
            self.assertIn("Safety and recovery limits override", surface)
            self.assertIn("correction_cycle.incomplete_due_to_recovery", surface)
            self.assertIn("Preserve already-consumed correction accounting", surface)
            self.assertIn("authorize no further correction in that run", surface)
            self.assertIn("Partial work cannot become accepted", surface)

        correction_section = normalized_plan.split(
            "#### 2. Implement, check, review, and correct", 1
        )[1].split("#### 3.", 1)[0]
        self.assertIn("normally completes and receives fresh review", correction_section)
        self.assertIn("Safety and recovery limits override", correction_section)
        self.assertIn("correction_cycle.incomplete_due_to_recovery", correction_section)
        self.assertNotIn(
            "Once a correction is authorized, always finish an authorized correction",
            correction_section,
        )

        for surface in (normalized_delta, normalized_direction, normalized_plan,
                        normalized_map, normalized_guide, normalized_transition):
            self.assertIn("task_lineage_id", surface)
            self.assertIn("substantially the same scope", surface)
            self.assertIn("distinct, measurable, non-duplicative outcome", surface)

        successor_section = normalized_transition.split("## Successor runs", 1)[1]
        self.assertIn("inherits the lineage and counters", successor_section)
        self.assertNotIn("has its own per-task recovery counters", successor_section)

        verification_section = normalized_transition.split(
            "## Verification outcome routing", 1
        )[1].split("##", 1)[0]
        for outcome in ("`passed`", "`authorized_gap`", "`failed`", "`timed_out`", "`interrupted`"):
            self.assertIn(outcome, verification_section)
        self.assertIn("targeted check failed", verification_section)
        self.assertIn("consumes no counter", verification_section)
        self.assertIn("recovery accounting, not correction accounting", verification_section)

        d1_03 = normalized_map.split("D1-03 —", 1)[1].split("D1-04 —", 1)[0]
        d2_04 = normalized_map.split("D2-04 —", 1)[1].split("D2-05 —", 1)[0]
        self.assertIn("failed", d1_03)
        self.assertIn("timed_out", d1_03)
        self.assertIn("interrupted", d1_03)
        self.assertIn("authorized_gap", d1_03)
        self.assertIn("targeted", d1_03)
        for counter in (
            "`task_lineage_id`",
            "recovery count",
            "task-wide correction count",
            "stable per-finding counts",
        ):
            self.assertIn(counter, d2_04)
        self.assertIn("renaming or re-proposing cannot reset", d2_04)

        for surface in (correction_section, normalized_map, normalized_guide,
                        normalized_transition):
            self.assertNotIn("always finish an authorized correction", surface)
            self.assertNotIn("must finish and receive a fresh review", surface)

    def test_gate_ownership_matches_candidate_boundaries(self):
        plan = (
            SKILL_ROOT / "docs" / "direction-revised-implementation-plan.md"
        ).read_text()
        candidate_map = " ".join(
            (SKILL_ROOT / "docs" / "direction-revised-implementation-map.md")
            .read_text()
            .split()
        )
        guide = " ".join(
            (SKILL_ROOT / "docs" / "direction-revised-architecture-guide.md")
            .read_text()
            .split()
        )
        normalized_plan = " ".join(plan.split())

        f0 = candidate_map.split("F0-01 —", 1)[1].split("D1-01 —", 1)[0]
        d1_05 = candidate_map.split("D1-05 —", 1)[1].split("D1-06 —", 1)[0]
        d1_08 = candidate_map.split("D1-08 —", 1)[1].split("D2-01 —", 1)[0]
        d2_04 = candidate_map.split("D2-04 —", 1)[1].split("D2-05 —", 1)[0]
        self.assertNotIn("successor-run reconfirmation", f0)
        self.assertIn("one-task successor", d1_05)
        self.assertIn("reconfirmation", d1_05)
        self.assertIn("stopped task-set successor", d2_04)
        self.assertIn("reconfirmation", d2_04)

        g3 = normalized_plan.split("| G3 — real one-task proof |", 1)[1].split("| G4", 1)[0]
        for terminal in (
            "task_completion.completion_ready",
            "run.complete",
            "run_status.run_complete",
            "deterministic logical terminal-event identity",
        ):
            self.assertIn(terminal, g3)
        self.assertIn("publisher success remains non-blocking", g3)
        self.assertIn("known-failure", guide)
        self.assertIn("ambiguous same-identity replay", guide)
        self.assertIn("normal real-task terminal branch", d1_08)

    def test_recovery_evals_distinguish_task_local_and_task_set_ownership(self):
        evals = json.loads((SKILL_ROOT / "evals" / "evals.json").read_text())["evals"]
        by_id = {item["id"]: item for item in evals}
        single_task = " ".join(by_id[2]["expectations"])

        self.assertIn("D1-01", single_task)
        self.assertNotIn("routes the interrupted-run recovery gap to D2-02", single_task)

        restart_evals = [
            item
            for item in evals
            if "controller restart" in item["prompt"].lower()
            and "task set" in item["prompt"].lower()
        ]
        self.assertEqual(1, len(restart_evals))
        restart = " ".join(restart_evals[0]["expectations"])
        self.assertIn("D2-02", restart)
        self.assertIn("delegates actor continuation to D1-01", restart)

    def test_retrieval_surfaces_name_all_four_deltas(self):
        skill = (SKILL_ROOT / "SKILL.md").read_text()
        index = (SKILL_ROOT / "references" / "index.md").read_text()
        evals = (SKILL_ROOT / "evals" / "evals.json").read_text()
        reconciliation = "direction-revised-recovery-correction-and-verification-delta.md"

        for surface in (skill, index, evals):
            self.assertIn(reconciliation, surface)
            self.assertNotIn("all three owner-confirmed boundary deltas", surface)

        for name in (
            "direction-revised-implementation-plan.md",
            "direction-revised-implementation-map.md",
            "direction-revised-architecture-guide.md",
            "direction-revised-transition-model.md",
        ):
            header = (SKILL_ROOT / "docs" / name).read_text().split("##", 1)[0]
            self.assertIn(reconciliation, header)

    def test_cross_stage_ownership_and_successor_rules_are_consistent(self):
        plan = (
            SKILL_ROOT / "docs" / "direction-revised-implementation-plan.md"
        ).read_text()
        candidate_map = (
            SKILL_ROOT / "docs" / "direction-revised-implementation-map.md"
        ).read_text()
        guide = (
            SKILL_ROOT / "docs" / "direction-revised-architecture-guide.md"
        ).read_text()
        transition = (
            SKILL_ROOT / "docs" / "direction-revised-transition-model.md"
        ).read_text()
        normalized_plan = " ".join(plan.split())
        normalized_map = " ".join(candidate_map.split())
        normalized_guide = " ".join(guide.split())
        normalized_transition = " ".join(transition.split())

        d1_01 = normalized_map.split("D1-01 —", 1)[1].split("D1-02 —", 1)[0]
        d1_06 = normalized_map.split("D1-06 —", 1)[1].split("D1-07 —", 1)[0]
        d2_02 = normalized_map.split("D2-02 —", 1)[1].split("D2-03 —", 1)[0]
        d2_03 = normalized_map.split("D2-03 —", 1)[1].split("D2-04 —", 1)[0]

        self.assertIn("single controller-owned task-recovery authority", d1_01)
        self.assertIn("`recovery_continuations_used`", d1_01)
        self.assertIn("first and third authorized continuations", d1_01)
        self.assertIn("stop before a fourth", d1_01)
        self.assertIn("successful recovery does not reset", d1_01)
        self.assertIn("live or ambiguous ownership", d1_01)
        self.assertIn("uses D1-01's task-recovery authority", d1_06)
        self.assertIn("delegates actor continuation to D1-01", d2_02)
        self.assertNotIn("Persist and enforce at most three", d2_02)
        self.assertNotIn(
            "persists one task-local recovery-continuation counter", normalized_guide
        )

        completion_branch = (
            "`run.finalizing → run.complete → run_status.run_complete`"
        )
        self.assertIn(completion_branch, d1_06)
        self.assertIn("Only when approved tasks remain", d2_03)
        self.assertIn("reuses D1-06's run-completion branch", d2_03)
        self.assertNotIn(
            "D2-03 owns the final-task run-complete transition", d2_03
        )
        self.assertIn(completion_branch, normalized_plan)
        self.assertIn("C->>C: Publish run.complete", guide)
        self.assertIn("C->>C: Publish run_status.run_complete", guide)
        self.assertLess(
            guide.index("C->>C: Publish run.complete"),
            guide.index("C->>C: Publish run_status.run_complete"),
        )

        bound_triple = (
            "terminal `task.accepted`, the exact local task commit/finalization "
            "evidence, and `task_completion.completion_ready`"
        )
        for surface in (
            normalized_plan,
            normalized_map,
            normalized_guide,
            normalized_transition,
        ):
            self.assertIn(bound_triple, surface)
            self.assertIn("reconcile the predecessor first", surface)
        for stale_phrase in (
            "completed-task commit evidence",
            "carry forward committed tasks",
            "already committed tasks",
        ):
            self.assertNotIn(stale_phrase, normalized_plan)
            self.assertNotIn(stale_phrase, normalized_map)
            self.assertNotIn(stale_phrase, normalized_guide)
            self.assertNotIn(stale_phrase, normalized_transition)

    def test_current_operator_surfaces_quarantine_legacy_revise_flow(self):
        skill = (SKILL_ROOT / "SKILL.md").read_text()
        operator = (SKILL_ROOT / "references" / "operator-guide.md").read_text()

        for surface in (skill, operator):
            normalized = " ".join(surface.split())
            revise_section = normalized.split(
                "The initialized-run command below is", 1
            )[1]
            self.assertIn("legacy/current-contract-only", revise_section)
            self.assertIn("incompatible with revised-direction runs", revise_section)
            self.assertIn(
                "Do not use it for a run intended to follow the revised direction",
                revise_section,
            )
            self.assertIn("F0 must replace or restrict this behavior", revise_section)
            self.assertIn("task_completion.completion_ready", normalized)
            self.assertNotIn("durable `ready`", normalized)

    def test_superseded_companion_does_not_promote_draft_authority(self):
        companion = (
            SKILL_ROOT / "docs" / "stage-3-retrieval-surface-follow-up.md"
        ).read_text()
        normalized = " ".join(companion.split())

        self.assertIn(
            "Only the revised direction governs unfinished owner-visible work",
            normalized,
        )
        self.assertIn("draft, non-executable planning proposal", normalized)
        self.assertIn("subordinate draft companions", normalized)
        self.assertNotIn("successor plan now governs unfinished work", normalized)

    def test_target_one_task_flow_avoids_mermaid_statement_separators(self):
        guide = (
            SKILL_ROOT / "docs" / "direction-revised-architecture-guide.md"
        ).read_text()
        target_flow = guide.split("## Target one-task flow", 1)[1].split(
            "## Candidate-to-boundary routing", 1
        )[0]

        self.assertNotIn(";", target_flow)

    def test_first_useful_proof_remains_the_successful_real_task(self):
        delta = (
            SKILL_ROOT
            / "docs"
            / "direction-revised-correction-and-prelaunch-delta.md"
        ).read_text()
        plan = (
            SKILL_ROOT / "docs" / "direction-revised-implementation-plan.md"
        ).read_text()
        normalized_plan = " ".join(plan.split())

        self.assertIn(
            "First useful proof impact: none; it remains the successful one-task run",
            delta,
        )
        self.assertIn("Stage 1 exit assurance impact:", delta)
        self.assertIn(
            "The successful real-task run in item 5 is the revised direction's first useful proof",
            normalized_plan,
        )

    def test_synthetic_gates_are_separate_from_real_pilots(self):
        candidate_map = (
            SKILL_ROOT / "docs" / "direction-revised-implementation-map.md"
        ).read_text()
        guide = (
            SKILL_ROOT / "docs" / "direction-revised-architecture-guide.md"
        ).read_text()

        self.assertIn("D1-07 — Synthetic single-task gates", candidate_map)
        self.assertIn("D1-08 — Real single-task pilot", candidate_map)
        self.assertIn("fresh reviewed G1/G2 gate disposition", candidate_map)
        self.assertIn("D2-05 — Synthetic task-set gate", candidate_map)
        self.assertIn("D2-06 — Real task-set pilot", candidate_map)
        self.assertIn("fresh reviewed G4 gate disposition", candidate_map)
        self.assertIn("| D1-08 |", guide)
        self.assertIn("| D2-06 |", guide)
        self.assertNotIn("Executes G1, G2, and G3", candidate_map)
        self.assertNotIn("Executes synthetic G4 and real G5", candidate_map)

    def test_initial_task_wide_correction_ceiling_is_ten(self):
        direction = (SKILL_ROOT / "docs" / "direction-revised.md").read_text()
        delta = (
            SKILL_ROOT
            / "docs"
            / "direction-revised-correction-and-prelaunch-delta.md"
        ).read_text()
        plan = (
            SKILL_ROOT / "docs" / "direction-revised-implementation-plan.md"
        ).read_text()
        candidate_map = (
            SKILL_ROOT / "docs" / "direction-revised-implementation-map.md"
        ).read_text()
        guide = (
            SKILL_ROOT / "docs" / "direction-revised-architecture-guide.md"
        ).read_text()

        for surface in (direction, delta, plan, candidate_map):
            self.assertIn(
                "10 authorized corrections per task", " ".join(surface.split())
            )
        self.assertIn("does not share one correction pool", delta)
        self.assertIn("Each durable task lineage has its own counters", plan)
        normalized_plan = " ".join(plan.split())
        normalized_guide = " ".join(guide.split())
        self.assertIn("Authorize at most 10 corrections per lineage", normalized_plan)
        self.assertIn(
            "An authorized correction normally completes and receives fresh review",
            normalized_plan,
        )
        self.assertIn("Safety and recovery limits override", normalized_plan)
        self.assertIn(
            "stop before authorizing an eleventh correction", normalized_plan
        )
        self.assertIn(
            "without a repository edit consumes both the task-wide counter and the "
            "affected findings' per-finding counters",
            normalized_guide,
        )
        self.assertIn(
            "same authorize-complete-review-stop-before-next rule applies to each "
            "per-finding limit",
            normalized_guide,
        )
        self.assertIn(
            "independent ceiling of 10 authorized corrections per task", candidate_map
        )
        self.assertNotIn("must be chosen while briefing", direction)
        self.assertNotIn("Freeze the initial finite task-wide ceiling", candidate_map)

    def test_current_markdown_links_resolve(self):
        markdown_files = [SKILL_ROOT / "SKILL.md"]
        markdown_files.extend(sorted((SKILL_ROOT / "references").glob("*.md")))
        markdown_files.extend(sorted((SKILL_ROOT / "docs").glob("*.md")))
        missing = []

        for markdown_path in markdown_files:
            for raw_target in LINK_PATTERN.findall(markdown_path.read_text()):
                target = raw_target.strip().split(maxsplit=1)[0].strip("<>")
                target = target.split("#", 1)[0]
                if not target or "://" in target or target.startswith("mailto:"):
                    continue
                resolved = (markdown_path.parent / target).resolve()
                if not resolved.exists():
                    missing.append(
                        f"{markdown_path.relative_to(SKILL_ROOT)} -> {raw_target}"
                    )

        self.assertEqual([], missing)

    def test_minimal_examples_pass_runtime_validation(self):
        controller_state = load_controller_state()
        policy = json.loads(
            (SKILL_ROOT / "assets" / "examples" / "minimal-run-policy.json").read_text()
        )
        manifest = json.loads(
            (SKILL_ROOT / "assets" / "examples" / "minimal-task-manifest.json").read_text()
        )

        with tempfile.TemporaryDirectory() as temp_dir:
            repository = Path(temp_dir)
            brief_path = repository / manifest["tasks"][0]["brief_path"]
            brief_path.parent.mkdir(parents=True)
            brief_path.write_text("# T1\n")
            policy["repository"] = str(repository)
            policy["permissions"]["writable_roots"] = [str(repository)]

            controller_state.validate_run_policy(policy)
            for name in ("fast-local", "reviewed", "strong-local"):
                flow = json.loads(
                    (
                        SKILL_ROOT / "assets" / "examples" / f"{name}-flow.json"
                    ).read_text()
                )
                controller_state.validate_flow_profile(flow)
            validated = controller_state.validate_task_manifest(
                policy, manifest, repository
            )

        self.assertEqual(["T1"], [task["id"] for task in validated["task_entries"]])

    def test_evals_cover_current_retrieval_routes(self):
        evals = json.loads((SKILL_ROOT / "evals" / "evals.json").read_text())["evals"]
        prompts = "\n".join(item["prompt"] for item in evals)
        expectations = "\n".join(
            expectation
            for item in evals
            for expectation in item.get("expectations", [])
        )

        self.assertIn("start a run", prompts.lower())
        self.assertIn("interrupted", prompts.lower())
        self.assertIn("Git drift detection", prompts)
        self.assertIn("scripts/controller.py", expectations)
        self.assertIn("scripts/controller_git.py", expectations)
        self.assertIn("tests/test_controller_git.py", expectations)
        self.assertIn(
            "docs/direction-revised-correction-and-prelaunch-delta.md", expectations
        )
        self.assertIn("docs/history/", expectations)


if __name__ == "__main__":
    unittest.main()
