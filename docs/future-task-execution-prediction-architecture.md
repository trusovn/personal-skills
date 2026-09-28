# Future Task Execution Prediction — Architecture and Research Direction

## Status

This document captures the **long-term architectural intent** behind collecting task-execution evidence in `personal-skills`.

It is not:

- an implementation specification;
- a final training-data schema;
- a model design;
- a commitment to machine learning;
- a routing-policy specification.

Its purpose is to preserve the larger idea while the project begins with the much narrower task of collecting useful raw execution evidence.

---

# 1. Why this direction exists

The current task-planning workflow uses heuristic judgments such as:

- estimated agent/tool calls;
- estimated implementation duration;
- recommended model tier;
- reasoning effort;
- decomposition thresholds.

The current sizing rules are operational policy thresholds, not empirically calibrated predictions.

That creates a long-term opportunity:

> Can task execution decisions eventually be informed by observed historical evidence rather than primarily by manually designed or LLM-generated complexity heuristics?

The original research question deliberately avoided assuming that the answer must be a traditional complexity classifier. A more useful formulation may be:

```text
task
+ repository state
+ workflow
+ execution profile
    ↓
probability of successful execution
```

with decomposition or routing decisions made afterward by a separate policy.

The immediate goal is therefore **not to replace the existing heuristics**.

The immediate goal is to preserve enough trustworthy historical evidence that this question can be tested later.

---

# 2. The central architectural idea

The proposed future architecture separates four concerns:

```text
RAW OBSERVATIONS
        ↓
DERIVED REPRESENTATIONS / FEATURES
        ↓
PREDICTION
        ↓
DECISION POLICY
```

followed by execution and feedback:

```text
Raw historical evidence
        ↓
Feature / representation layer
        ↓
Predict expected execution outcome
        ↓
Deterministic policy
        ↓
Choose execution strategy
        ↓
Execute task
        ↓
Observe actual outcome
        ↓
Historical evidence
```

These layers should remain conceptually separate even if the eventual implementation is small.

This separation is important because each layer changes for different reasons.

A collector should remain useful even if the feature engineering changes.

A feature extractor should remain replaceable if a better model representation appears.

A predictor should estimate something observable rather than encode business policy.

A routing policy should be free to change thresholds, cost preferences, or safety requirements without retraining the predictor.

---

# 3. Raw evidence is the durable asset

The most important long-term asset is not a trained model.

It is the historical observation set.

The project should therefore prefer retaining reproducible facts over storing premature interpretations such as:

```text
complexity = 7.4
risk = high
task = G3
```

The reason is architectural longevity.

Suppose the project stores:

```text
original task
repository state
planner information available at the time
execution profile
observed execution
verification/review outcome
```

Several different future approaches remain possible:

```text
heuristics

TF-IDF + linear model

structured features + logistic regression

gradient boosting

nearest-neighbor / historical-similarity prediction

Item Response Theory

hybrid text + structural models

something not yet considered
```

If instead the system stores only a current complexity score, most of those experiments become impossible.

Therefore:

> **Raw historical evidence should outlive any particular prediction approach.**

---

# 4. The prediction boundary

One of the strongest conclusions from the research is that the architecture must distinguish:

```text
PRE-RUN
EXECUTION
POST-RUN
```

The critical boundary is PRE-RUN.

The future predictor must only use information that could genuinely have been known when the execution decision was made.

Conceptually:

```text
PRE-RUN
task
repository
workflow
available planning information
candidate execution profile

---------------- PREDICTION BOUNDARY ----------------

EXECUTION
agent activity
tools
errors
iterations
corrections

POST-RUN
final change
verification
review
acceptance
actual resource use
```

This is not merely a data-cleanliness preference.

It prevents **data leakage**.

Research on coding-agent task difficulty provides a useful warning. Al-Haque and Johnson show that static task characteristics can contain substantial predictive signal, but some of their strongest predictors involve properties of the final/reference patch. Those features are useful for retrospective benchmark analysis but cannot be used honestly when deciding how to execute a new task because the correct patch does not yet exist.

Therefore the architecture must preserve the distinction between:

```text
information available before execution
```

and:

```text
information discovered because execution happened
```

The latter may be a training outcome but must not become an input for predicting the same attempt.

---

# 5. The unit of observation is an execution attempt

A useful future dataset should not assume:

```text
one task = one outcome
```

Instead:

```text
logical task
    ├── attempt A
    ├── attempt B
    └── attempt C
```

Different attempts can use different:

- models;
- reasoning levels;
- workflows;
- tools;
- repository states;
- correction history;
- execution conditions.

And even identical configurations may produce different outcomes.

Research on agent benchmarks increasingly treats task-level performance probabilistically rather than assuming that every task has a deterministic “difficulty.” Agent Psychometrics explicitly models task and agent/profile effects through task-level success probabilities rather than relying solely on aggregate benchmark scores.

This suggests that historical execution evidence should preserve individual attempts rather than collapsing them too early into:

```text
task X = hard
```

Aggregated task-level properties can always be derived later.

The underlying attempts cannot be reconstructed if they were discarded.

---

# 6. What should eventually be predicted?

This remains partly open.

Several formulations are plausible.

## 6.1 Complexity class

For example:

```text
task → G1 / G2 / G3 / G4
```

This is operationally convenient.

However, it has an important conceptual weakness:

> What objectively makes a task G2 rather than G3?

If the answer is simply “the current planner said so,” a learned model would mostly reproduce the current heuristic.

Therefore complexity grades should not currently be treated as ground-truth labels.

They may still become useful **policy outputs**.

---

## 6.2 Expected effort

Possible predictions include:

```text
expected execution time
expected number of tool interactions
expected retries
expected correction cycles
```

These could be useful for resource planning.

But effort is not necessarily equivalent to difficulty.

A long execution could result from:

- slow tests;
- tool latency;
- poor environment setup;
- unnecessary exploration;
- an inefficient model;
- waiting for external resources.

The research therefore treats measured effort as important evidence but not automatically as the definition of task difficulty.

---

## 6.3 Profile-conditioned probability of success

The strongest current candidate is:

```text
P(success |
  task,
  repository state,
  workflow,
  execution profile)
```

This better matches the real decision the system eventually needs to make.

A task does not necessarily have one intrinsic operational grade.

It may instead have:

```text
P(success | cheap / low)       = low
P(success | standard / medium) = high
P(success | strong / high)     = very high
```

The interesting question then becomes:

> What is the least expensive execution strategy that satisfies the required confidence or quality threshold?

This formulation also naturally allows model capabilities to change over time.

---

## 6.4 Latent task difficulty

A later model could infer something like:

```text
task difficulty
+
execution-profile ability
    ↓
probability of success
```

Item Response Theory is a natural example.

Agent Psychometrics demonstrates this approach for coding-agent benchmarks and further decomposes agent ability into model and scaffold components.

This is attractive because it separates:

```text
how demanding is the task?
```

from:

```text
how capable is this execution configuration?
```

But it requires enough overlapping observations between tasks and execution profiles.

For that reason, IRT should remain a **possible future model**, not a present architectural commitment.

---

# 7. Prediction and decision-making must remain separate

Even if a future model produces:

```text
P(success | standard/medium) = 0.78
P(success | strong/high)     = 0.96
```

that does not by itself determine what should happen.

The decision also depends on policy.

For example:

```text
required success confidence
execution cost
latency
availability
consequence of failure
review requirements
capability constraints
```

Therefore:

```text
PREDICTOR
"What is likely to happen?"
```

should remain distinct from:

```text
POLICY
"What should we do?"
```

This distinction also appears in practical model-routing systems.

RouteLLM, for example, estimates whether a stronger model is advantageous and applies a configurable threshold to determine which model to use; that threshold represents a cost/quality choice rather than an inherent property of the task.

For `personal-skills`, this means future architecture should conceptually support:

```text
prediction
    ↓
policy
    ├── execute normally
    ├── choose stronger profile
    ├── decompose
    ├── require review
    └── possibly defer / escalate
```

The exact policy is an open question.

---

# 8. Current heuristics should become baselines, not disappear

The existing task-planning mechanism already generates useful judgments such as:

```text
estimated calls
estimated duration
confidence
suggested execution profile
split / no-split decision
```

These should not become ground truth.

But they can become valuable **historical predictions**.

This creates an important future research test:

```text
Does a learned predictor actually outperform
the current planner heuristic?
```

That comparison should exist before ML is justified.

Possible progression:

```text
current heuristic
       ↓ compare
simple deterministic model
       ↓ compare
simple statistical model
       ↓ compare
more sophisticated model
```

If a learned system does not materially improve decision quality, the architecture should remain simple.

The purpose of collecting evidence is not to prove that ML is necessary.

The desired outcome is to determine whether a learned grader/router is justified, not to justify one in advance.

---

# 9. Historical semantic similarity as a separate research branch

One particularly promising question is:

> Does similarity to previous execution evidence improve prediction for a new task?

The intuition is straightforward.

Suppose the system receives a new task and can retrieve earlier tasks that resemble it:

```text
new task
    ↓
historically similar tasks
    ↓
their execution profiles
    ↓
their observed outcomes
```

Historical evidence could potentially answer questions such as:

```text
Have we done something similar before?

Which execution profiles succeeded?

Did similar tasks require retries?

Were apparently similar tasks actually very different
once repository context was considered?
```

However, similarity itself should **not** be stored as an immutable property of an observation.

It is derived.

Different future systems might define similarity using:

```text
TF-IDF
embeddings
repository structure
task type
affected modules
historical co-change information
hybrid representations
```

Therefore the architecture should be:

```text
RAW HISTORICAL OBSERVATIONS
          ↓
versioned similarity representation
          ↓
nearest / comparable historical observations
          ↓
derived historical-outcome signal
          ↓
prediction
```

The initial research question should be modest:

> Does historical similarity add predictive value beyond a global baseline?

A reasonable progression would be conceptually:

```text
text-only baseline
        ↓
simple lexical similarity
        ↓
semantic similarity
        ↓
task + repository similarity
        ↓
possibly retrieval-assisted reasoning
```

There is no current evidence that a full RAG system is necessary.

RouteLLM is useful prior art here because one of its routing approaches explicitly weights historical comparisons according to embedding similarity before estimating relative model performance.

This does not prove that the same method will work for coding-task execution, but it demonstrates that similarity-weighted historical performance is a legitimate routing pattern worth testing.

---

# 10. Derived features belong to a replaceable layer

Potential future representations include:

```text
task text length
requirement count
TF-IDF vectors
embeddings
repository size
test-file count
module count
dependency structure
task-type classification
historical change frequency
similarity to previous tasks
```

These should not be part of the conceptual raw-observation contract unless they are already naturally occurring facts.

Instead:

```text
raw evidence
     ↓
feature extractor v1
     ↓
features
```

and later:

```text
same raw evidence
     ↓
feature extractor v2
     ↓
different features
```

This allows experiments to be reproduced and previous observations to be reprocessed when better representations appear.

It also prevents early assumptions about what “difficulty” consists of from becoming embedded permanently in the evidence layer.

---

# 11. Selection bias is an architectural problem, not just a modeling problem

A future router changes the data it later learns from.

Consider:

```text
apparently easy tasks → cheap profile
apparently hard tasks → strong profile
```

After enough executions, the historical dataset may show:

```text
cheap profile  → high success
strong profile → lower success
```

That does **not** mean the cheap profile is better.

The two profiles received different task populations.

More seriously, the system may have almost no evidence showing what the cheap profile would have done on tasks normally routed to the strong profile.

The original research identified this as a critical area and proposed eventually creating overlapping observations through approaches such as calibration subsets, duplicate runs, shadow evaluation or controlled experiments.

This has two architectural consequences.

First, the system should preserve **why an execution profile was selected**, not merely which profile eventually ran.

Second, the future research architecture needs some source of controlled overlap.

Possible forms include:

```text
replay / benchmark suite

occasional duplicate executions

controlled comparison of adjacent profiles

small low-risk randomized calibration population
```

No such experiment needs to exist now.

But if the architecture ignores this issue, later profile comparisons may be fundamentally misleading.

---

# 12. Selection occurs even before model routing

There is another, subtler source of bias.

The current planning workflow can decompose or reject large candidate tasks before an implementation attempt occurs.

If only the resulting executable leaves are preserved, the historical dataset may eventually contain:

```text
tasks that passed the existing decomposition policy
```

but omit:

```text
larger original candidates
that the policy decided not to execute directly
```

This means future analysis of:

```text
Should this task be decomposed?
```

requires preserving some notion of the selection/decomposition history.

This does not imply a particular implementation today.

It is an architectural requirement that the system should not silently erase decisions that prevented an execution from occurring.

---

# 13. Success itself is not yet fully defined

`P(success)` is useful shorthand, but its exact meaning remains open.

Possible evidence includes:

```text
implementation completed

verification passed

independent review accepted

no human correction required

no retry required

task integrated successfully

no subsequent defect discovered
```

These are related but not identical.

For example:

```text
execution completed
```

does not imply:

```text
implementation was correct
```

Similarly:

```text
tests passed
```

does not necessarily imply:

```text
independent acceptance succeeded
```

The future architecture may therefore require either:

### one carefully defined primary outcome

or:

### several related outcomes

such as:

```text
P(verification_pass)

P(independent_acceptance)

P(success_without_retry)

expected correction cost
```

This remains deliberately open.

The important principle is that labels should come primarily from **observed execution and review outcomes**, not from an LLM retrospectively declaring that a task was difficult.

---

# 14. Evaluation must match deployment

A future predictor should not be evaluated only on randomly shuffled historical rows.

Coding tasks may share:

- repositories;
- modules;
- repeated patterns;
- parent tasks;
- near-identical subtasks;
- previous attempts.

A random split could therefore put very similar observations on both sides of train/test evaluation.

The eventual evaluation strategy will likely need several views.

### Temporal evaluation

```text
past observations → predict future observations
```

This most closely resembles production use.

### Task-family grouping

Attempts or derived subtasks belonging to the same logical work should not trivially appear on both sides of evaluation.

### Repository-aware evaluation

This can answer two different questions:

```text
Does prediction work inside repositories
the system already knows?
```

and:

```text
Does prediction transfer to a new repository?
```

These are different capabilities and should not be conflated.

---

# 15. Probability quality matters more than ranking alone

A routing system eventually needs to know the difference between:

```text
51% confidence
```

and:

```text
96% confidence
```

not merely which task ranks as harder.

Therefore eventual evaluation should probably include probability-sensitive measurements such as:

```text
log loss
Brier score
calibration / reliability
```

alongside policy-level measures such as:

```text
successful tasks per unit cost

strong-profile usage

retry rate

cost per accepted task
```

The exact metric set remains open.

The important architectural conclusion is:

> Evaluate both the predictor and the decision policy.

They solve different problems.

---

# 16. Model sophistication should increase only when evidence justifies it

The research considered several plausible model families:

```text
logistic regression
ordinal regression
TF-IDF + linear models
Random Forest
XGBoost / similar tree ensembles
Item Response Theory
hybrid structured + text models
```

The goal of considering them was not to choose one, but to ensure that today's evidence does not unnecessarily prevent future experiments.

The architecture should therefore support a progression such as:

```text
existing heuristic
        ↓
simple statistical baseline
        ↓
structured / text model
        ↓
historical-similarity augmentation
        ↓
more advanced models only if necessary
```

A complex neural model should not be the default assumption.

Neither should embeddings or LLM-generated features.

Simple approaches are especially valuable because they make it easier to understand whether any improvement is real.

---

# 17. Model and workflow drift must be expected

Execution profiles will change.

For example:

```text
model generation changes
reasoning behavior changes
skill instructions change
tooling changes
repository workflow changes
```

A profile that succeeds today may behave differently six months later.

Therefore the architecture cannot assume:

```text
"profile X"
```

is a timeless capability.

Historical observations must retain enough execution/workflow identity to determine what actually generated them.

This is one reason the project already introduced workflow-version and runtime-context evidence infrastructure.

The long-term model may eventually need to distinguish:

```text
task difficulty
model capability
workflow/scaffold capability
```

How much historical evidence should remain usable after major profile changes remains an open question.

---

# 18. Conceptual end state

A mature version of this direction might eventually look like:

```text
                     ┌──────────────────────┐
                     │ Historical attempts  │
                     │ + observed outcomes  │
                     └──────────┬───────────┘
                                │
                                ▼
                     ┌──────────────────────┐
                     │ Versioned feature /  │
                     │ representation layer │
                     └──────────┬───────────┘
                                │
        ┌───────────────────────┼────────────────────────┐
        │                       │                        │
        ▼                       ▼                        ▼
  structured model      similarity evidence      latent / IRT model
        │                       │                        │
        └───────────────────────┼────────────────────────┘
                                │
                                ▼
                     ┌──────────────────────┐
                     │ Calibrated outcome   │
                     │ predictions          │
                     └──────────┬───────────┘
                                │
                                ▼
                     ┌──────────────────────┐
                     │ Deterministic policy │
                     └──────────┬───────────┘
                                │
           ┌────────────────────┼──────────────────────┐
           │                    │                      │
           ▼                    ▼                      ▼
       execute              decompose            stronger profile
           │                                           │
           └────────────────────┬──────────────────────┘
                                │
                                ▼
                         observe execution
                                │
                                ▼
                         historical evidence
```

This is an architectural direction, not a required implementation.

Several pieces may prove unnecessary.

---

# 19. Open research questions

Many questions should remain unresolved at this stage.

## Target and labels

- What exactly constitutes successful execution?
- Is one binary outcome sufficient?
- Should verification, acceptance and retry-free completion be modeled separately?
- Should effort be predicted independently of correctness?

## Task representation

- How much predictive information exists in raw task text alone?
- How much do repository facts add?
- Which repository facts are worth extracting routinely?
- Should planner-declared structure be treated as a feature, a baseline prediction, or both?

## Historical similarity

- Does similarity to previous tasks improve prediction?
- Does lexical similarity already provide most of the value?
- Do embeddings materially improve it?
- Does repository context need to be included in similarity?
- How should outcomes from partially similar tasks be weighted?
- Is retrieval useful as direct predictive evidence, as model features, or only as an explanation mechanism?

## Execution profiles

- Should model and workflow/scaffold capabilities be represented separately?
- How should historical observations be treated after a model upgrade?
- When are two runtime configurations meaningfully the same profile?

## Decomposition

- Is decomposition best predicted directly?
- Or should it be derived from expected execution success?
- Is a large task intrinsically “hard,” or merely unsuitable as one execution unit?

## Calibration data

- How much cross-profile overlap is required?
- Can a replay suite provide enough information?
- Are occasional duplicate executions worth their cost?
- When would randomized routing be acceptable?

## Generalization

- Is the intended predictor repository-specific?
- Should it transfer between unrelated projects?
- How much historical evidence is needed before repository-specific learning becomes useful?

## Economics

- What is the actual objective function?

Potential examples:

```text
minimize execution cost
subject to P(success) >= threshold
```

or:

```text
minimize expected total cost
including retries and review
```

or:

```text
maximize accepted tasks per budget
```

The choice may materially change what should be predicted.

---

# 20. Research lineage

This architectural direction comes from several related sources.

## Internal project research

The original training-data-contract research established several foundational constraints:

- do not assume one global complexity score is correct;
- prefer success/outcome prediction;
- preserve the PRE-RUN boundary;
- collect raw facts rather than speculative metrics;
- avoid treating LLM judgments as labels;
- account for selection bias;
- evaluate whether ML actually improves over existing heuristics.

The subsequent evidence brainstorm expanded the possible observation space to include repository structure, planner assumptions, execution conditions, actual outcomes and historical precedent, while also emphasizing provenance, incomplete observations and selection history.

## External research

**Agent Psychometrics: Task-Level Performance Prediction in Agentic Coding Benchmarks**

Relevant because it demonstrates task-level success prediction and an IRT-style separation of task difficulty from agent/model/scaffold capability.

**What Makes Software Issue Resolution Tasks Difficult for Agents?**

Relevant because it demonstrates that coding-agent outcomes have predictable structure in task/repository properties, while also highlighting the danger of relying on final-patch information that would not be available during real pre-run prediction.

**Predicting Task Difficulty Without Rollouts**

Relevant because it directly studies ex-ante difficulty estimation and emphasizes that good ranking performance does not necessarily mean well-calibrated difficulty predictions.

**RouteLLM**

Relevant as an architectural analogy: prediction of relative model benefit is separated from the threshold/policy that chooses between stronger and weaker models, and its similarity-weighted routing approach provides precedent for investigating historical semantic similarity as predictive evidence.

---

# 21. Architectural principles to preserve

Unless future evidence strongly contradicts them, the project should preserve these principles:

1. **Raw observations are more durable than derived complexity scores.**
2. **Pre-run information must remain structurally separate from execution outcomes.**
3. **An execution attempt is the fundamental observation; tasks may have multiple attempts.**
4. **Current planner estimates are baseline predictions, not ground truth.**
5. **Prediction and decision policy are separate responsibilities.**
6. **Profile-conditioned success probability is currently a stronger conceptual target than a universal task grade.**
7. **Historical semantic similarity is a hypothesis to test, not an architectural dependency.**
8. **Selection and routing decisions change the data distribution and must be accounted for.**
9. **Evaluation should reflect temporal/task/repository structure and probability calibration, not only aggregate classification metrics.**
10. **The project should prefer the simplest predictive approach that materially improves execution decisions.**
11. **A learned grader/router is optional. If evidence shows that deterministic heuristics are sufficient, that is a valid successful outcome of this work.**

---

# 22. Near-term relationship to the evidence-collection work

The immediate evidence-collection work should be understood as the foundation beneath this architecture:

```text
TODAY
preserve trustworthy raw execution observations

LATER
build reproducible historical datasets

THEN
test whether useful prediction is possible

ONLY IF JUSTIFIED
introduce learned prediction into execution decisions
```

The current collection effort therefore should not attempt to encode this entire architecture.

Its role is narrower:

> Preserve the facts that would be impossible or unreliable to reconstruct later.

Everything else can remain experimental.
