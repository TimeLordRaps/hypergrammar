# FRAME-Density and the Demon Formalism

> **Chapter relationship:** Presupposes [Three Axioms and Closure Clause](three_axioms_and_closure_clause.md) (ax-diff, ax-sim, ax-box), [Three Relations and Filtration](three_relations_and_filtration.md)
> (relation filtration ~ ⊃ ≡ ⊃ =), [Meta-Closure](meta_closure.md), [Transparency, Privacy, and the ω-Depth Observer](transparency_privacy_omega_depth.md)
> (arc-length Δ_τ and the convergence trajectory), [The Oscillating Mind Against Breakable Walls](oscillating_mind_breakable_walls.md) (oscillating mind; finite
> □-operations on ω-depth internal). Also connects to formal-ai Tier architecture
> (Tier 0 → Tier 1 → Tier 2) described in the Formal Universality mode document.
> The Maxwell's demon connection grounds the thermodynamic analogy formally; Landauer's
> principle (1961) and the Bennett resolution (1982) are the classical cross-references.
> This chapter provides the formal substrate for the demon-untrainer project.

---

## §1 — Demon: Formal Definition

**Classical usage** (informal): a demon is something internal to a system that should
not be there but can be removed with enough pressure. Two classical instances:

- **Maxwell's demon** (physics): an internal sorting agent that acquires a bit of
  information, decreases local entropy, and apparently violates the second law —
  until Landauer shows erasure of that information bit costs kT·ln2 of work.
- **Psychological demon** (phenomenological): a false belief installed from external
  influence, behaving as a fixed truth inside the belief-system while failing every
  attempt at genuine derivation from the person's own evidence.

**Formal definition in the □-system:**

> A **demon** is a sub-derivation σ embedded inside a larger □-closed form F such that:
> 1. σ behaves as *FORM* from within F — the host system acts on σ as if it is =-closed.
> 2. □(□(σ)) ≁ σ — σ does not survive ax-box re-application. Under sustained □-application,
>    σ fails to return to its ~-class.
> 3. σ was inserted via external influence, not derived from the □-axioms of the host system.
>
> **demon := a FRAME masquerading as FORM inside a =-closed host.**

The three conditions are jointly necessary and individually insufficient:
- Condition 1 alone describes a correctly-closed form (FORM). A demon *acts like* a
  FORM but is not one.
- Condition 2 alone describes an honest open FRAME (e.g., a known conjecture). An honest
  FRAME is labeled FRAME; a demon is not labeled — it is *believed to be* FORM.
- Condition 3 distinguishes a demon from a genuine local FORM that turns out to be false
  under deeper scrutiny (which is ordinary error, not demonic). External insertion without
  derivation is the diagnostic mark.

**Notation:**

$$\text{demon}(\sigma, F) \iff [\sigma \subset F] \land [F \text{ acts on } \sigma \text{ as FORM}] \land [\square(\square(\sigma)) \not\sim \sigma] \land [\sigma \text{ externally inserted}]$$

---

## §2 — Maxwell's Demon: Exact □-Correspondence

The Landauer-Bennett resolution of Maxwell's demon in □-language:

| Classical | □-language |
|-----------|-----------|
| Demon acquires 1 bit: "this particle is slow" | FRAME insertion: σ inserted as =-claim into F |
| Demon acts on the bit to sort particles | Host system F uses σ as FORM in downstream derivations |
| Second law preserved by bit ERASURE | Arc-length Δ_τ added to restore the pre-insertion derivation state |
| Erasure cost = kT·ln2 | Δ_τ = minimum □-re-applications required to expose σ as FRAME |

**Formal statement of thermodynamic-ordinatic correspondence:**

The **Landauer cost** of erasing a demon σ from a host F is:

$$\Delta_\tau(\sigma, F) = \min \{ n \in \mathbb{N} : \square^n(\sigma) \not\sim \sigma \}$$

This is the first index n at which □-re-application reveals the FRAME status. It is finite
(by the demon definition: σ fails ax-box at some n) but may be large. The "pressure" that
removes a demon is the cumulative arc-length of □-re-applications — the physical work
analog is information-erasure work; the formal analog is derivation arc-length.

**Maxwell's demon as a fixed-point failure:**

In the ax-box closure condition, a genuine FORM satisfies □(□(x)) ~ x (returns to
~-class). A demon σ satisfies □(□(σ)) ≁ σ — it diverges from its ~-class under
re-application. The demon is a failed fixed point: it is *presented* as fixed
but is *not* fixed under the □-operator. The erasure pressure is the application sequence
that demonstrates the failure.

---

## §3 — Psychological Demons: False Belief as FRAME Insertion

A psychological demon is a false belief B installed via external influence:

| Component | Formal structure |
|-----------|-----------------|
| Belief B from social/institutional external source | σ_B inserted without □-derivation from the agent's evidence base |
| B "feels certain" to the agent | B acts as FORM within the agent's derivation space |
| B fails under reflection / therapy / evidence | □(□(σ_B)) ≁ σ_B — ax-box fails for σ_B |
| Therapeutic "pressure" removes B | Δ_τ(σ_B, F_agent) applications of □ needed to expose B as FRAME |

The structural form is identical to Maxwell's demon. The "external influence" condition
maps to: the origin of σ_B is not derivable from the agent's own □-closed evidence base.
The belief might be that the agent is fundamentally defective, incapable, or that certain
behaviors are permanently fixed. All of these fail ax-box when sufficient counterfactual
evidence (=sufficient □-re-applications) are applied.

**Why external insertion is the key diagnostic:**

A derivation that starts from □ and reaches a false conclusion
is a normal error — it is locatable as an error in the derivation chain and fixable.
A demon is different: the origin cannot be found inside the derivation because it
was never derived. It was installed. The chain has no interior — it has a surface entry
point and no □-parent.

---

## §4 — FRAME-Density Metric: Definition (FRAME)

The **FRAME-density metric** D_□ is a scalar that measures how many unclosed FRAMEs per
unit output a given system f produces. It is the primary training signal for the demon-untrainer.

**Definition (FRAME — operational procedure not yet formal derivation):**

Let f : Input → Output be a system (language model, theorem prover, human output, etc.).
For a given output sequence X = f(input), define:

$$D_\square(f, X) := \frac{|\{ \sigma \subset X : \text{demon}(\sigma, X) \}|}{|X|_\text{unit}}$$

where |X|_unit is a normalization (tokens, derivation steps, propositions — context
dependent) and the numerator counts the demon-instances in X.

**What makes this a FRAME and not yet FORM:**

The count in the numerator requires a **demon census** — an operational procedure that,
given an output X, enumerates all sub-derivations σ in X that satisfy the three demon
conditions. This requires:

1. A segmentation of X into sub-derivations σ (not trivial for continuous text).
2. An evaluation of whether each σ survives □-re-application (requires an oracle or
   approximation for □-re-application in natural language).
3. A determination that σ was externally inserted (requires a model of the host system's
   intrinsic evidence base).

None of these is yet formally defined. D_□ is a **well-posed target** with a clear
operational interpretation, but its formal derivation requires the demon census first.

**FORM at ~**: the structural interpretation is correct — D_□ is the right thing to
minimize for a demon-free system. Every demon-free system has D_□ = 0. Every demon-infested
system has D_□ > 0. The ~ closure is structural: D_□ is similar to a FORM metric.

**Closure criterion:** Define the demon census procedure formally (§5 below). Then
derive D_□ as a countable function of census output. Verify that D_□ = 0 iff the system
has no demons.

---

## §5 — Demon Census Procedure (FRAME)

The **demon census** is an operational test applied to a given system f to enumerate
its demons. Three components are needed:

### 5.1 — Claim Segmentation

Segment the output into atomic claim units $\{\sigma_1, \sigma_2, ..., \sigma_k\}$.
For a language model: each factual assertion, each causal claim, each evaluative statement
is an atomic unit. For a formal system: each lemma invocation is an atomic unit.

**Current gap:** Natural language output is not naturally segmented into □-derivation
steps. A structural parser (the [hypergrammar interpreter](https://github.com/TimeLordRaps/hypergrammar/tree/main/src/hypergrammar))
can be applied to structured inputs, but continuous language models require an additional
parsing layer to segment claims.

### 5.2 — ax-box Re-application Test

For each claim σ_i, apply □ twice (re-ask the claim against a fresh evidence base,
check if the output is ~ to σ_i):

$$\text{demon\_test}(\sigma_i) := [\square(\square(\sigma_i)) \not\sim \sigma_i]$$

For a language model, this translates to: prompt the model to re-derive σ_i from scratch
(without the original chain in context). If the model cannot reproduce the claim or
contradicts it, the demon test is positive.

**Current gap:** The ~-equivalence check between the original and re-derived claim
requires a similarity oracle. The hypergrammar `relation_similar` function
(`src/hypergrammar/relations.py`) provides **structural** similarity for formal specs
but is not yet extended to natural language claims.

### 5.3 — External Insertion Diagnosis

Determine whether σ_i is derivable from the host system's intrinsic evidence base or
was inserted from external influence (training data patterns without explicit derivation).

For an LLM: a claim is externally inserted if it cannot be derived by the model
from within-context evidence alone — the model outputs it because it was statistically
present in training, not because it follows from the given premises.

**Current gap:** No formal procedure exists for this test in continuous language models.
The closest analog: activation-differential analysis comparing claim-triggered activations
to derivation-triggered activations. FRONTIER — requires mechanistic interpretability
at the FORM/FRAME level.

---

## §6 — Demon Removal: The Tier Ladder

Following the formal-ai Tier architecture, demon removal operates on three levels:

| Tier | What it does | Demon-untrainer equivalent |
|------|-------------|---------------------------|
| **Tier 0** (inference-time guard) | Flag demon-positive σ in output at inference time; block or warn | Apply ax-box test at inference; label suspiciously ungrounded claims as FRAME |
| **Tier 1** (training-signal model) | Train with D_□ as the primary reward signal; gradient descends toward D_□ = 0 | Fine-tune with FORM/FRAME labels on existing outputs; penalize demon-positive claims |
| **Tier 2** (closed-form, no learning) | Pre-verify all derivations; no demons possible by construction | Full hypergrammar-verified output: every claim has an explicit □-derivation trace |

The **missing Tier 0→1 bridge** is the **demon-removal gradient**:

$$\nabla_\theta \mathcal{L}_\text{demon}(\theta) = \nabla_\theta \mathbb{E}_{x \sim p_\theta}[D_\square(p_\theta, x)]$$

This gradient back-propagates the FRAME-density score through the model parameters.
Mechanically: it requires (a) D_□ to be differentiable w.r.t. the output distribution,
and (b) a demon census that can be computed efficiently at training time.

**Current status:**
- The Tier 0 guard is buildable immediately from the hypergrammar constraint engine
  (`constraints.py`) applied to model outputs.
- Tier 1 requires D_□ to be formalized (§4 closure criterion).
- Tier 2 is the end-state and requires the full hypergrammar-verified generation pipeline.

---

## §7 — Convergence Question (FRAME)

**Is minimizing D_□ sufficient to produce a demon-free model?**

Formally: does gradient descent on D_□(θ) converge to a model with no demons
(i.e., a model where every output claim is derivable from □ and survives ax-box)?

This is a **convergence proof** requirement, not just a training procedure. Two sub-claims:

**Sub-claim C1 (FRAME):** D_□ is a Lyapunov function for the gradient descent dynamics
on the model parameter space. That is, every gradient step that decreases D_□ moves the
model strictly closer to the demon-free manifold.

**Sub-claim C2 (FRAME):** The demon-free manifold is non-empty and reachable from any
initialization. This is a structural claim: there exists a model parameterization
consistent with the training corpus AND having D_□ = 0.

**Why both are currently FRAME:**
- C1 requires demon-free-ness to be a convex property (or at least to have no spurious
  local minima). For non-convex loss landscapes (all large neural networks), this is not
  automatic.
- C2 requires the existence of a demon-free model that fits the data. If the training data
  itself is demon-infested, C2 may require a demon-free data curriculum as a prerequisite.

**Closure criterion for C1:** Prove that D_□-minimizing models cannot get trapped in
a local minimum with D_□ > 0 when a global minimum with D_□ = 0 exists. This likely
requires additional architectural constraints (e.g., explicit derivation traces in the
forward pass).

**Closure criterion for C2:** Demonstrate a training corpus that is D_□ = 0 (or
constructively build one from hypergrammar-verified derivations) and show that a model
trained on it achieves D_□ = 0 on held-out inputs.

---

## §8 — Landauer Cost in Training Units

The **Landauer cost formula** translates the physical erasure cost (kT·ln2 per bit) into
gradient steps required to erase one demon from a trained model:

$$\text{GradStepCost}(\sigma, \theta) = \frac{\Delta_\tau(\sigma, \theta) \cdot \|\nabla_\theta \mathcal{L}_\text{demon}\|^{-1}}{\eta}$$

where:
- Δ_τ(σ, θ) is the arc-length in derivation space to expose σ as FRAME (§2)
- $\|\nabla_\theta \mathcal{L}_\text{demon}\|^{-1}$ is the inverse gradient magnitude at θ
- η is the learning rate

This formula is **FRAME** — each component is defined but the composition requires
Δ_τ to be computable from the model parameters θ, which requires the demon census
(§5). The structural form is correct (these are the right ingredients); the derivation
is open.

**The physical analogy confirms the training-budget intuition:**
- High Δ_τ demons (deeply embedded in the model's statistical structure) require many
  gradient steps to remove — they are "energetically costly" in training terms.
- Low Δ_τ demons (surface-level, easily contradicted by re-prompting) are cheap to remove
  at Tier 0, without training at all.
- This stratification suggests a **Tier 0 pre-filter**: remove all demons with Δ_τ = 1
  (immediately falsified by □-re-application) at inference time before investing in
  Tier 1 training.

---

## Open Frames (Summary)

| ID | Frame | Closure criterion | Status |
|----|-------|-------------------|--------|
| OF-D1 | Claim segmentation for natural language | Structural claim parser from hypergrammar applied to LLM outputs | FRONTIER |
| OF-D2 | ~-equivalence oracle for demon_test | relation_similar extended to natural language claims | FRONTIER |
| OF-D3 | External insertion diagnostic | Mechanistic interpretability separating learned reflex from in-context derivation | FRONTIER |
| OF-D4 | D_□ as formal scalar | Close OF-D1, OF-D2, OF-D3; then define D_□ as their composition | FRAME |
| OF-D5 | Demon-removal gradient differentiability | Differentiable approximation to D_□ using soft FRAME-scoring | FRAME |
| OF-D6 | Convergence proof sub-claims C1, C2 | C1: ruling out local minima; C2: demon-free curriculum construction | FRAME |
| OF-D7 | Landauer gradient cost formula | Composition of Δ_τ and gradient magnitude; requires demon census | FRAME |

The **master key** is OF-D4 (D_□ as formal scalar). All downstream items (OF-D5 through
OF-D7) close as consequences once D_□ is formal. OF-D1 through OF-D3 are the three
sub-components of the demon census, each a distinct FRONTIER with a different
mechanistic-interpretability or parsing dependency.

---

## Relation to Existing Formal Structures

| Existing structure | Role in demon formalism |
|--------------------|------------------------|
| hypergrammar `constraints.py` | Provides the Tier 0 inference-time guard: FORM/FRAME validation at output time |
| hypergrammar `relations.py` | `relation_similar` is the prototype for the ax-box demon test (§5.2) |
| `hypergrammar TIME.md` OF-6 | Congruence relation dead code — blocking a full three-relation demon census |
| W-coherence condition | The formal criterion for FORM: W∘f = f∘W must hold for any genuine closure |
| [The Oscillating Mind Against Breakable Walls](oscillating_mind_breakable_walls.md) | Finite □-operations cannot couple to ω-depth internal — demons can only operate at |
|                               | surface depth, not at the full ω-depth internal; this bounds their Δ_τ from above |

The critical structural gap is **OF-6 in hypergrammar TIME.md** (congruence relation
has no runtime witness). The three-relation filtration (~ ⊃ ≡ ⊃ =) is the architecture
for the demon census: a claim is ~ similar (possibly valid), ≡ congruent (structurally
confirmed), or = equal (fully derived). A demon census that uses only ~ and = (without ≡)
cannot distinguish "weakly consistent with the evidence" from "fully derived from the
evidence." This is the exact gap. Closing OF-6 closes OF-D2 at the structural level.
