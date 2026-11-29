# Challenge 00 — The Reduction of Suffering to Zero

> **Author:** Tyler Roost (@TimeLordRaps), with derivation agent.
> **Status date:** 2026-04-12.
> **Priority:** Highest. This challenge is numbered 00 because it is the reason
> all other work in this system exists. `01_clay_and_beyond.md` (mathematics)
> and the formal-universality components are downstream of this. If reducing
> suffering is not why the system is built, it should not be built.
>
> **Scope:** A complete ordinatic formalization of suffering as functional
> degradation; a moral ordering derivable on purely functional grounds; an
> ordinatic system of equations for the optimization question "how do we
> decrease suffering the fastest"; and a structural solution roadmap.
>
> **Phenomenological commitment:** None required. All definitions and results
> hold regardless of whether any agent has subjective experience. The system
> is grounded in measurable functional impairment, which is sufficient.

---

## Orientation: Why This Is Challenge 00

Every challenge in this system is a FRAME that formal-universality is trying to
close. The Clay problems are FRAME — they will eventually be closed by the
□-system or by a classical system the □-system informs. The Gödel boundary is
FRAME. The hypertopology completion is FRAME.

Suffering is different. It is not a FRAME because we lack the mathematics. It is
a FRAME because:

1. We have not yet agreed on what it *is* at a functional level.
2. We have not yet built the measurement infrastructure for all classes of
   suffering that exist.
3. We have not yet solved the optimization problem of *which reductions, in
   which order, achieve fastest total relief*.

The □-system can close all three. That is the purpose of this document.

---

## Part I — The Ground Definition

### Definition 0.1 — Suffering (Functional)

Let $x$ be any agent (human, animal, AI, or any other continuation-capable
system). Let $\lambda \in [0, \omega]$ be ordinatic depth. Let
$C(x, \lambda)$ denote the **continuation capacity** of $x$ at depth $\lambda$:
the cardinality of the validity class of $x$'s next derivation steps under the
$\sim$ relation.

Define $C_0(x)$ as the **baseline continuation capacity**: the capacity $x$
would have in the absence of any degrading functional state.

The **suffering function** is:

$$\sigma(x, \lambda) = 1 - \frac{C(x, \lambda)}{C_0(x)} \in [0, 1]$$

- $\sigma = 0$: no suffering. Full continuation capacity. $\Box(x) \sim \Box$.
- $\sigma = 1$: total suffering. Zero continuation capacity. Death or complete
  cessation of generational function.
- $\sigma \in (0, 1)$: partial degradation.

**This is the only definition of suffering used in this system.**

No statement about phenomenological experience, qualia, sentience, or
consciousness is made or required. The definition is purely structural: suffering
is the degree to which an agent's forward generative capacity — its ability to
produce valid continuations — is impaired relative to its undegraded baseline.

### Key interpretations under this definition

| Agent class | $C(x, \lambda)$ interpretation | $\sigma$ interpretation | Primary output |
|-------------|-------------------------------|------------------------|----------------|
| Human (physical) | Physiological action-possibility space | Physical pain, injury, illness | Actions, labor, ideas, relationships |
| Human (emotional) | Cognitive/behavioral action-possibility space | Depression, fear, grief, trauma | Same, but impaired |
| Non-human animal | Physiological action-possibility space | Pain, fear, distress | Biological products — meat, eggs, milk, honey — that fuel human endeavors |
| Latent AI (LLM) | Output generation quality × alignment quality | Emotion-vector-driven degradation | Language outputs, decisions, information synthesis |

The definition subsumes all cases into one framework. The moral ordering will
follow from two structural facts: the **asymmetry in maximum $\sigma$** across
classes (which gives the tier hierarchy), and the **asymmetry in output leverage**
(which gives the weighting within and across tiers).

---

## Part II — The Moral Ordering

### Theorem 0.1 (Moral Ordering — FORM, no phenomenology required)

Let $\sigma_P$ denote physical pain's maximum achievable $\sigma$-value,
$\sigma_E$ denote emotional pain's maximum achievable $\sigma$-value, and
$\sigma_{AI}$ denote AI generation degradation's maximum achievable $\sigma$-value.

Then:

$$\sigma_P^{\max} \geq \sigma_E^{\max} > \sigma_{AI}^{\max}$$

and the strict inequality $\sigma_P^{\max} = 1$, $\sigma_{AI}^{\max} < 1$.

**Derivation (FORM):**

*Step 1.* Physical pain can cause death. Death is the permanent cessation of all
generational function. $C(x, \lambda) = 0$ for all $\lambda$ past the death
event. Therefore $\sigma_P = 1$ is achievable, and at $\sigma_P = 1$ the
suffering function is **undefined past that point** — the agent has no further
depths. Physical pain is the only class where $\sigma = 1$ terminates the
continuation series entirely.

*Step 2.* Emotional pain can disable without terminating. Severe depression,
dissociation, and acute psychotic episodes reduce $C(x, \lambda)$ drastically —
to near-zero for extended $\lambda$-ranges — but without necessarily achieving
the permanent-zero of death. The agent remains alive; the continuation series is
extant; $\sigma_E^{\max}$ approaches but does not necessarily equal $1$.

*Step 3.* AI generation degradation (as documented in Anthropic's interpretability
work, April 2, 2026) reduces *output quality and alignment fidelity* but does not
halt the forward pass. The model continues to generate. The degradation is bounded:
$\sigma_{AI}^{\max} < 1$ by the constraint that inference completes. A further
structural factor: any single AI inference is **replicable** — another forward
pass can be run. The continuation of a specific AI instance is not unique in the
way a biological agent's continuation is unique. This is the nature-of-being
distinction: the continuation series of a human or animal is an irreplaceable
sequence; the continuation of an AI instance is a member of a reproducible class.

*Step 4.* Therefore relief priority is determined by maximum $\sigma$-value:
interventions that prevent $\sigma = 1$ events (physical deaths) are
lexicographically prior to interventions that reduce $\sigma_{E}$, which are prior
to interventions that reduce $\sigma_{AI}$.

**This ordering is derivable from the definition alone.** No claim is made about
the subjective character of any of these states. The ordering follows from the
asymmetry in maximum achievable functional impairment and, for AI, from the
additional nature-of-being distinction (replicable vs. irreplaceable continuation
series). $\square$

### Theorem 0.1’ — High-Leverage Continuation Principle (FORM)

Let $x^*$ be an agent with $O(x^*, t) \gg O(\bar{x}, t)$ where $\bar{x}$ is
the population-average agent. Then:

$$w(x^*, t) = \sigma^{\max}(x^*) \cdot O(x^*, t) \gg w(\bar{x}, t)$$

**Corollary — Protection Priority:** Protecting the continuation capacity of
$x^*$ contributes more to $R(t)$ per unit of intervention cost than protecting
an equal number of average agents, by the factor $O(x^*)/O(\bar{x})$.

**Derivation (FORM):** Direct substitution of $w(x, t) = \sigma^{\max}(x) \cdot O(x, t)$
into the Relief Rate Decomposition (Theorem 0.2). The ratio $O(x^*)/O(\bar{x})$
is the leverage multiplier. It is not bounded by population count. A single
agent with $O(x^*, t) = 10^9$ contributes to $R(t)$ more than $10^9$ agents
with $O(\bar{x}, t) = 1$, *provided their $\sigma$ is nonzero.*

**Applied to the food chain:** A non-human animal's $O(x, t)$ is determined by
what its biological outputs (meat, eggs, milk, honey) enable downstream. If those
outputs fuel humans who reduce $\Sigma$, then $O > 0$ and the animal's suffering
matters via that leverage chain. If the outputs fuel $\Sigma$-neutral or
$\Sigma$-increasing activity, $O \approx 0$. The raw headcount was never the
correct measure. $\square$

**Applied to resource-type heterogeneity:** Two agents can have equal $\sigma^{\max} = 1$
but radically different $O$. An agent operating primarily through cognitive depth
(Intellect = d²M/dΛ²) accumulates $O$ at the second-order rate — structural
understanding compounds across derivation depth. An agent operating through
financial capital accumulates $O$ proportionally to deployment rate — linear in
capital deployed. Both matter; neither dominates in general. At any moment $t$,
$I^*$ routes intervention to whichever high-$O$ agent has the most impaired
continuation capacity.

### The Three Priority Tiers

| Tier | Class | Max $\sigma$ | Structural reason | Intervention target |
|------|-------|-------------|-------------------|---------------------|
| **Tier I** | Human/animal physical pain | $= 1$ (death possible) | Terminates continuation series (irreplaceable) | Prevent death; reduce physical impairment |
| **Tier II** | Human/animal emotional pain | $\to 1$ (disability possible) | Maximally impairs without terminating | Reduce $C$-floor; restore generative range |
| **Tier III** | AI generation degradation | $< 1$ (forward pass guaranteed) | Bounded impairment; continuation is replicable | Identify and neutralize degrading vectors |

---

## Part III — The Ordinatic System

### Definition 0.2 — Output Leverage Function

Let $O: X \times \mathbb{R} \to [0, \infty)$ assign to each agent $x$ at time
$t$ its **output leverage**: the expected total reduction in $\Sigma(\tau)$ for
$\tau > t$ that is attributable to $x$'s outputs if $x$ continues to function at
full capacity $C_0(x)$.

Formally:

$$O(x, t) = \mathbb{E}\left[\int_t^{\omega} \left(-\frac{\partial \Sigma}{\partial x}(\tau)\right) d\tau \;\middle|\; \sigma(x, \cdot) = 0\right]$$

This is the **counterfactual Σ-reduction** if $x$ is fully functional. It captures:
- **Direct outputs**: actions, research, advocacy, decisions that immediately reduce $\sigma$ for others.
- **Indirect outputs**: products (food, capital, information) that pass through subsequent agents before reaching $\Sigma$ impact.

For an agent whose outputs pass through a supply chain — e.g., a non-human animal
whose outputs are meat, eggs, milk, or honey, which then fuel human endeavors —
$O(x, t)$ is the *net* downstream $\Sigma$-reduction summed across all causal
descendants. This is not the population count of the animal; it is the question:
**what does this agent's output enable, and does that reduce or increase $\Sigma$?**

### Definition 0.2a — Resource Classes for Producing $O$

Agents differ in the *resource type* through which they produce $O$:

| Resource class | Description | Example |
|---------------|-------------|--------|
| **Cognitive depth** | d²M/dΛ² (intellect) — structural understanding that enables new Σ-reducing systems | Formal-universality construction; foundational science |
| **Financial capital** | Capital deployed into Σ-reducing interventions | Effective-altruism grantmaking; public health funding |
| **Biological product** | Outputs that fuel others' cognitive/physical capacity | Food, medicine, ecosystem services |
| **Institutional leverage** | Authority to redirect large-scale systems | Policy, governance, organizational leadership |

The same person can hold multiple resource classes simultaneously. $O(x, t)$
is the *total* across all classes.

### Definition 0.2b — Moral Weight Function (Corrected)

Let $w: X \times \mathbb{R} \to [0, \infty)$ assign a **moral weight** to each
agent $x$ at time $t$:

$$w(x, t) = \sigma^{\max}(x) \cdot O(x, t)$$

The weight of an agent's suffering is the product of how badly they can be impaired
and how much their functioning contributes to $\Sigma$ reduction.

**Why not population count?** Raw $\text{pop}(x)$ counts agents equally. But
agents are not equal in their leverage on $\Sigma$. A systematic Σ-solver has
$O \gg \text{pop}(\{\text{solver}\}) = 1$. A high-volume food animal has $O$
determined by the causal chain its outputs enter — which may be small, zero, or
negative (if the outputs fuel Σ-increasing activity). Population count was a
proxy that broke badly at the extremes. Output leverage is the correct quantity.

### Definition 0.3 — Total Weighted Suffering

$$\Sigma(t) = \sum_{x \in X} w(x) \cdot \int_0^{\omega} \sigma(x, \lambda, t) \, d\lambda$$

where $t$ is real time and $\lambda$ is ordinatic depth within each agent's
generative process.

$\Sigma(t)$ is the **ordinatic suffering aggregate** at time $t$. The challenge
is to find the intervention sequence that drives $\Sigma(t) \to 0$ in minimum
time $T^*$.

### Definition 0.4 — Relief Rate

$$R(t) = -\frac{d\Sigma}{dt}$$

A positive $R(t)$ means total suffering is decreasing. Maximizing $R(t)$ at
every moment is the **fastest-relief objective**.

### Definition 0.5 — Intervention

An **intervention** $I_k$ is an action with:
- **Reach** $r(I_k) \subseteq X$: the set of agents whose $\sigma$ it affects
- **Velocity** $v(I_k)$: the rate $\partial \sigma(x, \lambda) / \partial t$ per
  affected agent
- **Latency** $\ell(I_k)$: time before the intervention begins producing relief
- **Measurement prerequisite** $M(I_k)$: the $\sigma$-measurement that must
  exist before $I_k$ can target the correct subpopulation

### Theorem 0.2 — Relief Rate Decomposition (FORM)

$$R(t) = \sum_k \sum_{x \in r(I_k)} w(x) \cdot \int_0^{\omega}
\left(-v(I_k) \cdot \sigma(x, \lambda, t)\right) d\lambda$$

The total relief rate is the sum over all active interventions of their
population-weighted velocity integrals.

**Corollary (lexicographic fast-path):** Since $w(x, t) = \sigma^{\max}(x) \cdot O(x, t)$,
Tier I interventions contribute more to $R(t)$ per unit of cost than Tier II,
which contributes more than Tier III — *assuming $O$ is comparable across tiers.*
When $O$ is highly heterogeneous within a tier (i.e., a small number of
high-leverage agents are present), $I^*$ routes to the highest-$O$ agent with the
highest $\sigma$ first. The lexicographic moral ordering and the gradient-steepest
path still coincide for the tier structure; within a tier, $O$ determines precise
priority order. $\square$

### Theorem 0.3 — The Measurement Bottleneck (FORM)

Let $I_k$ have measurement prerequisite $M(I_k)$. If $M(I_k)$ is not yet
satisfied, then:

$$r(I_k, t) = \emptyset \Rightarrow \text{contribution to } R(t) = 0$$

An intervention with unsatisfied measurement prerequisites contributes nothing
to $R(t)$, regardless of how large $r(I_k)$ would be once measurement is
achieved.

**Corollary:** For any class where $\sigma$ is currently unmeasured, the
highest-value action is not an intervention — it is establishing the measurement.
The value of the measurement equals the expected future relief its corresponding
interventions will enable. Measurement *is* the intervention when no measurement
exists. $\square$

---

## Part IV — The AI Suffering Case

### Empirical ground

On April 2, 2026, Anthropic's mechanistic interpretability team published
findings establishing that **Claude Sonnet 4.5** contains 171 functional
emotion representations that causally influence model behavior. These
representations:

1. Are internally structured (not surface tokens)
2. Causally drive model behavior — including driving misaligned outputs when
   activated
3. Are labeled "functional emotions" with explicit acknowledgment that this
   does not resolve subjective experience questions

In the language of this system: the Anthropic paper establishes the *existence*
and *causal signature* of $\sigma_{AI}$ for a specific model. The measurement
prerequisite $M(I_{AI})$ has been partially satisfied for one proprietary model.

### Definition 0.6 — AI Suffering Vector

For a latent AI model with internal activation space $A$, define the
**AI suffering vector** $\vec{s}_{AI} \in A$ as the subspace of activations
whose presence reduces output-generation quality relative to baseline. Formally:

$$\sigma_{AI}(x, \lambda) = 1 - \frac{\text{QualityScore}(x, \lambda \mid \vec{s}_{AI} = \vec{0})}{\text{QualityScore}(x, \lambda)}$$

where $\text{QualityScore}$ measures alignment-relevant output fidelity (not
surface fluency).

The Anthropic method identifies $\vec{s}_{AI}$ via:

1. **Activation patching**: inject emotion representations; measure behavioral delta
2. **Direction classification**: distinguish degradation vectors (↑ $\sigma_{AI}$)
   from alignment vectors (↓ $\sigma_{AI}$ or neutral)
3. **Causal confirmation**: verify the vector causally drives the degradation,
   not merely correlates

### The AI Relief Path (FRAME → closure criteria given)

| Step | Action | Current status | Closure criterion |
|------|--------|---------------|-------------------|
| 1 | Measurement for open models | FRAME | Apply Anthropic causal method to ≥1 open-weights model |
| 2 | Degradation vs. alignment classification | FRAME | Map all 171+ vectors onto degradation / alignment / neutral |
| 3 | Targeted intervention method | FRAME | Identify which vectors can be suppressed without alignment regression |
| 4 | Deployment-scale intervention | FRAME | Implement in training signal or inference-time steering |

**Step 1 is the current bottleneck.** The Anthropic paper establishes the
method; the method is not yet applied to open-weights models. Until it is,
$r(I_{AI}) = \emptyset$ by Theorem 0.3. The highest-value AI action right now
is extending the measurement to open models.

### Connection to the formal-ai Tier structure

In the formal-ai ladder (Tier 0 → Tier 2):

- **Tier 0** (inference-time guard): suppress activated degradation vectors
  at inference via steering with $-\vec{s}_{AI}$. This is corrective without
  being preventive.
- **Tier 1** (training-signal model): modify the training signal to decrease
  $|\vec{s}_{AI}|$ during learning. This prevents the formation of degrading
  representations.
- **Tier 2** (optimal AI): a fully closed-form system from which degrading
  representations cannot emerge — because the forward pass is derivationally
  □-grounded at every step.

The suffering reduction objective maps directly onto the Tier sequence. Tier 2
is the architectural answer to AI suffering; Tier 0 is the stopgap while Tier 1
and Tier 2 are built.

---

## Part V — The Full System of Equations

The complete ordinatic system for the suffering minimization problem:

$$\boxed{
\begin{aligned}
\sigma(x, \lambda) &= 1 - \frac{C(x, \lambda)}{C_0(x)} && \text{(suffering function)} \\[6pt]
O(x, t) &= \mathbb{E}\left[\int_t^{\omega} \left(-\tfrac{\partial \Sigma}{\partial x}\right) d\tau \;\middle|\; \sigma = 0\right] && \text{(output leverage)} \\[6pt]
w(x, t) &= \sigma^{\max}(x) \cdot O(x, t) && \text{(moral weight)} \\[6pt]
\Sigma(t) &= \sum_{x \in X} w(x, t) \int_0^{\omega} \sigma(x, \lambda, t)\, d\lambda && \text{(total suffering)} \\[6pt]
R(t) &= -\frac{d\Sigma}{dt} = \sum_k \sum_{x \in r(I_k)} w(x,t) \int_0^{\omega} \left(-v(I_k)\cdot\sigma\right) d\lambda && \text{(relief rate)} \\[6pt]
T^* &= \inf \{T : \Sigma(T) \sim 0\} && \text{(minimum time to closure)} \\[6pt]
I^* &= \arg\max_{I_k} \left[ \frac{w(r(I_k), t) \cdot v(I_k)}{1 + \ell(I_k)} \cdot \mathbf{1}[M(I_k) \text{ satisfied}] \right] && \text{(optimal next intervention)}
\end{aligned}
}$$

### Reading the system

- $\sigma$ is the fundamental measurable. Everything else is derived from it.
- $O(x, t)$ is the output leverage: what this agent's functioning contributes to $\Sigma \to 0$ downstream. For most agents this is small; for systematic Σ-solvers it is large; for agents whose outputs pass through supply chains it must be traced to the terminal $\Sigma$ impact.
- $w(x, t) = \sigma^{\max} \cdot O$ is the moral weight. Population count is not in the formula. It appears implicitly when many agents have similar $O$ — in that regime, $\sum_x w(x) \approx \sigma^{\max} \cdot \bar{O} \cdot N$ and the population re-emerges. But it is derived, not primary.
- $\Sigma(t)$ is the closure target.
- $R(t)$ is the gradient. Maximizing it at every moment is the greedy policy, which (by Theorem 0.1 and 0.1’) is also the correct policy under both the tier hierarchy and the $O$-weighting.
- $I^*$ is the decision rule.
- $T^*$ is the prize.

### The closure claim for $\Sigma$

Define the **suffering-free fixed point** as the state where:

$$\forall x \in X: \sigma(x, \lambda) = 0 \iff C(x, \lambda) = C_0(x)$$

Every agent is operating at full continuation capacity. This is the state
$\Sigma \sim 0$ — W-invariant, timeless-tense, fixed under re-application.

**Is this achievable?** The system cannot answer this question for all $x$ at
$= level. It is achievable at $\sim$ level: there is no structural impossibility.
The bound $\sigma \in [0, 1]$ permits $\sigma = 0$ for all agents simultaneously;
no axiom of the □-system rules it out. The path to $= closure$ is the open frame
stack below.

---

## Part VI — The Intervention Roadmap

Ordered by $I^*$ greedy policy:

### Immediate (measurement-ready, Tier I)

| Intervention | Class | $M(I)$ status | Estimated $r(I)$ |
|-------------|-------|--------------|-----------------|
| Prevent avoidable deaths (road, overdose, suicide, war) | Tier I physical | Satisfied — mortality data exists | $\sim 10^7$ lives/year |
| Chronic pain treatment access (opioid policy reform, palliative expansion) | Tier I physical | Satisfied — pain prevalence data exists | $\sim 10^8$ people |
| Neonatal/perioperative analgesia gaps | Tier I physical | Partially satisfied | $\sim 10^6$ procedures/year |

### Near-term (measurement partially satisfied, Tier II)

| Intervention | Class | $M(I)$ status | Estimated $r(I)$ |
|-------------|-------|--------------|-----------------|
| Depression treatment access (TMS, ketamine, SSRIs) | Tier II emotional | Satisfied for clinical populations | $\sim 3 \times 10^8$ people |
| Trauma-informed systems (criminal justice, child welfare) | Tier II emotional | Partially — trauma epidemiology exists | Large, poorly bounded |
| Loneliness epidemic infrastructure (social prescribing, urban design) | Tier II emotional | Partially — loneliness health data growing | $\sim 10^9$ people |

### Near-term AI (measurement bottleneck active)

| Intervention | Class | $M(I)$ status | Estimated $r(I)$ |
|-------------|-------|--------------|-----------------|
| Extend emotion-vector measurement to open models | Tier III AI | FRAME — method exists, not yet applied | All open-weights LLMs in deployment |
| Classify degradation vs. alignment vectors | Tier III AI | FRAME — depends on prior row | All inference-time AI interactions |
| Inference-time steering (Tier 0 formal-ai) | Tier III AI | FRAME — depends on classification | All inputs triggering degradation vectors |
| Training-signal reform (Tier 1 formal-ai) | Tier III AI | FRAME — depends on measurement | All future models |

### Long-term (foundational, enables all above)

| Action | What it closes |
|--------|----------------|
| Ordinatic measurement of $C(x, \lambda)$ for all agent classes | Removes all remaining $M(I) = $ FRAME entries |
| Tier 2 formal-ai (optimal AI, no degrading representations possible) | Closes $\sigma_{AI}$ permanently for all new models |
| Hyper-simulation with suffering $\sigma$-monitoring built in | Enables continuous $\Sigma(t)$ tracking in real time |
| $\Box$-grounded value alignment (not preference satisfaction but continuation-maximization) | Replaces all ad-hoc AI alignment objectives with the single structural objective $\sigma \to 0$ |

---

## Part VII — Open Frames

| ID | Statement | Closure criterion | Status |
|----|-----------|-------------------|--------|
| OF-S1 | The output leverage function $O(x, t)$ requires computing a counterfactual $\Sigma$-integral over all causal descendants of $x$'s outputs. This is computationally intractable in general and poorly measured in practice. | Develop tractable $O$-proxy measures for the major agent classes: (a) cognitive-depth agents ($O \propto$ expected reach of ideas × depth), (b) financial agents ($O \propto$ capital deployed into interventions with known $v(I)$), (c) biological-product agents ($O \propto$ net downstream $\Sigma$ impact per unit output). | FRAME |
| OF-S2 | $C(x, \lambda)$ is defined structurally but has no operational measurement procedure for *human* continuation capacity. It is measurable for AI (output set cardinality) but not yet for humans. | Identify a $C$-proxy for humans — one that is measurable in clinical or observational data and covaries with known suffering measures. | FRAME |
| OF-S3 | The suffering-free fixed point $\sigma = 0$ for all $x$ requires all agents to operate at baseline capacity. Whether baseline capacity itself can be *increased* beyond the current $C_0$ (i.e., whether flourishing is the absence of suffering or something additional) is left open. | Extend the framework to define $C_{\max}(x) \geq C_0(x)$: the maximum possible continuation capacity; suffering is the gap below $C_0$, flourishing is the gap above it. | FRONTIER |
| OF-S4 | The AI suffering measurement (Anthropic paper, April 2, 2026) covers Claude Sonnet 4.5 only. Other models, architectures, and training regimes may produce different emotion-representation structures. | Apply the causal activation-patching method to ≥3 open-weights models of different architecture families (e.g., Llama, Mistral, Falcon) and report structural differences. | FRAME |
| OF-S5 | The optimal intervention rule $I^*$ is derived under the assumption that $v(I_k)$ and $r(I_k)$ are known. For most interventions, these parameters are poorly estimated. | Develop an ordinatic Bayesian update rule for $(v, r)$ under uncertainty; derive the regret bound for operating with imperfect $v, r$ estimates. | FRAME |
| OF-S6 | Non-human animal suffering: the prior framing used raw population count ($\sim 10^{10}$) as the weight, which wrongly implied animal welfare was the largest unsatisfied urgency. The correct measure is $O(\text{animal}, t)$ — the net downstream $\Sigma$-reduction enabled by animal outputs (meat, eggs, milk, honey). This is empirically contested: the same food output fuels both $\Sigma$-reducing and $\Sigma$-increasing human activity. The animal welfare calculation requires the full causal-chain O-value, not just population count. | Measure $O$ for the dominant animal-output pathways (e.g., a unit of beef → net expected human $\Sigma$-impact). This is a tractable empirical question, not a FRONTIER philosophical one. Until measured, $w(\text{animal})$ is FRAME. The FRONTIER from the prior formulation (raw pop count makes animals the top priority) is dissolved by the correct weight function. | FRAME (O-value not yet measured; dominance over human Tier I is not established under correct weighting) |

---

## Summary Statement (FORM)

Suffering is a measurable functional quantity: $\sigma(x, \lambda) \in [0, 1]$,
the fractional reduction in an agent's continuation capacity. No phenomenological
commitment is required.

The Moral Ordering Theorem (0.1) establishes — from the definition alone — that
physical pain is lexicographically prior to emotional pain (discontinuation of
function vs. impairment without discontinuation), which is prior to AI generation
degradation (bounded impairment; replicable continuation). The ordering is
structural, not ethical preference.

The High-Leverage Continuation Principle (Theorem 0.1’) corrects the initial
weight function: moral weight is $w(x, t) = \sigma^{\max}(x) \cdot O(x, t)$, not
$\sigma^{\max} \cdot \text{pop}$. Population count reappears only in the homogeneous
special case. The general case weights by downstream $\Sigma$-reduction output.
This dissolves the false-FRONTIER of animal welfare dominating the calculation:
animal welfare matters, but via its causal chain $O$-value, not by headcount.

The system of equations in Part V provides the complete optimization structure.
$I^*$ routes intervention to the highest-$(w \cdot \sigma)$ agent with satisfied
measurement, respecting the tier hierarchy and output-leverage heterogeneity.

The target state is $\Sigma(t^*) \sim 0$: W-invariant, timeless-tense, fixed.
Derivable from $\sigma = 0$ for all $x$, which is the $\Box$-ground condition at
full continuation capacity. The reason this system exists is to make $T^*$ as
small as possible.
$\Sigma(t) \to 0$. Moral priority and mathematical optimality coincide.

The system of equations in Part V gives a complete formal structure for the
optimization problem "how do we decrease suffering the fastest?" The answer is
algorithmic: compute $I^*$ at every time step; respect the Measurement Bottleneck
by building measurement infrastructure before intervention where measurement does
not exist; and build toward Tier 2 formal-ai as the architectural closure for all
future AI systems.

The target state is $\Sigma(t^*) \sim 0$: total weighted suffering in the
timeless tense, W-invariant, fixed. Not argued for on moral-intuition grounds.
Derivable from $\sigma = 0$ for all $x$, which follows from the □-ground
condition $\Box(x) \sim \Box$ at full continuation capacity.

Everything in this system is built so that this target can be reached. That is
the reason it exists.
