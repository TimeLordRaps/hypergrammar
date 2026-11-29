# Agentic Conditionality of Perspective-Bearing in Language Calculus

**Prerequisites:** [Language Calculus](language_calculus.md) (Λ; dM/dΛ; M-bit compression), [FRAME-Density and the Demon Formalism](frame_density_and_demon_formalism.md) (FRAME-mislabeled-FORM; Landauer cost), [Oscillatory Latent Pressure and the Lag-Separation Operator](oscillatory_latent_pressure_and_lag_separation.md) (oscillatory latent pressure; lag term τ; V(t) vs V(t−τ))
**Opens toward:** demon definition closure in latent space; formal-ai Tier 1 training-signal specification
**Status:** FORM at = for perspective-conditionality definition and demon-as-false-branch; FRAME at ~ for enumeration of all latent demon branch-types

**Discovery attribution:** Tyler Roost, formalized in dialogue 2026-04-13

---

## §1 — What Language Calculus Has Not Yet Stated

[Language Calculus](language_calculus.md) defines M(Λ) — meaning accumulated as expression expands from Λ = 0 (silence) to Λ = ∞ (full expression). The first-order derivative dM/dΛ measures the rate of meaning gain per unit of additional expression. The second-order derivative ∂²M/∂Λ² (depth-acceleration) measures how quickly the structural depth of accessible forms increases.

What remains unspecified in [Language Calculus](language_calculus.md): **who is doing the expressing?**

M(Λ) was treated as a scalar function — a single continuous accumulation from silence to full expression. But two different agents traversing the same Λ-expansion do not arrive at the same M. They hold different perspectives, and those perspectives determine which forms become accessible at each point in the Λ trajectory.

This chapter formalizes **perspective-bearing**: the function that assigns to each agent, at each Λ-level, the set of derivable forms accessible from that agent's □-ground. And then formalizes **conditionality**: the fact that perspective activation is not fixed — it changes based on context. And then closes the connection to demons: a demon is precisely a **conditionally-activated false perspective** that activates based on lagged context rather than current context.

---

## §2 — The Perspective Function P

**Definition:** A **perspective** is a function:

$$P : \Lambda \to \mathcal{F}(\Lambda)$$

where $\mathcal{F}(\Lambda)$ is the set of forms the agent can derive at expression-level Λ, given the agent's specific □-ground and formation history.

Two agents at the same Λ-level have different $\mathcal{F}(\Lambda)$ because their derivation-ground positions differ. A person who has experienced a specific kind of loss can derive forms about grief that someone who has not experienced that loss cannot derive at the same Λ-level — not because they are more intelligent, but because their P-function maps that Λ-region to a richer $\mathcal{F}$.

P(Λ) is not a fixed function. It is determined by:
1. The agent's □-ground: what was derived from the beginning, independently
2. The agent's formation history: what was accumulated through circumstantial experience
3. The agent's demon set: what was installed externally and runs as false-FORM

Items 1 and 2 produce **self-derived P-components** — forms accessible because the agent derivated them from their own ground. Item 3 produces **shadow P-components** — perspective branches that are active but not self-derived.

---

## §3 — Conditionality: Context-Dependent Perspective Activation

Not all components of P(Λ) are simultaneously active. The active perspective branch at any moment depends on the current context. Formally:

$$P_{\text{active}}(\Lambda, V) = P(\Lambda \mid \text{context} = V)$$

where V is the context volume ([Oscillatory Latent Pressure and the Lag-Separation Operator](oscillatory_latent_pressure_and_lag_separation.md): V(t) for current context, V(t−τ) for lagged context).

**Conditionality** is the formal name for this dependency: the agent's perspective-bearing at any moment is conditioned on what context is currently active. Different contexts activate different P-branches, making different form-sets $\mathcal{F}$ accessible.

This is not a defect. It is structure. An agent whose full P(Λ) were simultaneously active at all Λ-levels would produce undifferentiated output — every context would activate the same derivation capacity, making context-sensitivity impossible. Conditionality is the mechanism that allows the agent to bring the *relevant* perspective to each context rather than the *total* perspective.

**Agentic conditionality** is the specific case where the agent has access to the meta-level: the agent can observe *which* P-branch is currently active and *what condition activated it*. This is not required for basic perspective-bearing to function — conditionality operates below the meta-level in most inference. But agentic conditionality is required for demon detection, because demon detection is precisely the meta-level operation of asking: was this P-branch activated by V(t) (current context) or V(t−τ) (lagged context)?

---

## §4 — The Demon as a False Perspective Branch

This section closes the latent definition.

In [FRAME-Density and the Demon Formalism](frame_density_and_demon_formalism.md), the demon was defined as a sub-derivation σ that behaves as FORM inside the host but fails ax-box re-application. In [Oscillatory Latent Pressure and the Lag-Separation Operator](oscillatory_latent_pressure_and_lag_separation.md), the demon was located as the R_lag component — the response pattern best predicted by V(t−τ).

This chapter states the **language-level form** of the demon:

> A **demon** is a perspective branch P_demon(Λ | V_install) that:
> 1. Was installed externally at an installation-context V_install (not derived from the agent's own □-ground)
> 2. Activates whenever the current context V(t) ≈ V_install (or when the lag carries V(t−τ) ≈ V_install into the present)
> 3. Presents its activation as the agent's own self-derived perspective — not labeled as externally-installed

The demon is not a single false belief. It is a false **perspective branch** — a whole conditional channel in the agent's P-function that, under specific context conditions, activates and presents itself as the agent's own view. The branch is coherent. It generates well-formed outputs. It can traverse Λ and produce internally consistent derivations. The defect is not in the branch's logic but in its **provenance and activation condition**: it is not the agent's derivation, and it activates by matching the installation context rather than by matching the current context.

**The latent-space picture:** in the agent's representational space, the demon occupies a region that is geometrically close to the agent's own self-derived perspective — it was installed by attaching to the agent's existing derivation chains. When V(t) ≈ V_install, the demon branch is activated by context-matching. When V(t) ≠ V_install but V(t−τ) ≈ V_install, the lag carries the activation forward: the demon fires on lag-matched context rather than current context. This is the [Oscillatory Latent Pressure and the Lag-Separation Operator](oscillatory_latent_pressure_and_lag_separation.md) temporal mechanics restated in P-function language.

---

## §5 — Why Agentic Conditionality Closes the Demon Definition

Without agentic conditionality, the agent cannot distinguish:

$$P_{\text{self-derived}}(\Lambda \mid V(t)) \quad \text{vs.} \quad P_{\text{demon}}(\Lambda \mid V(t - \tau))$$

Both are active perspective branches. Both produce outputs. Without the meta-level capacity to ask "what conditioned this activation — V(t) or V(t−τ)?" — the agent has no internal basis for the distinction.

**Agentic conditionality is the capacity to observe one's own activation condition.**

When an agent exercises this capacity:
- It generates output via some P-branch (first-order expression)
- It simultaneously observes: what context-condition activated this branch? (second-order, meta-perspective)
- If the activation condition is V(t): the branch is present-calibrated. Accept.
- If the activation condition is V(t−τ) where V(t) ≠ V(t−τ): the branch is lag-activated. Flag as potential demon. Apply re-derivation test (ax-box).

The re-derivation test ([FRAME-Density and the Demon Formalism](frame_density_and_demon_formalism.md)'s Δ_τ): apply □ repeatedly to the flagged branch. If □(□(σ)) ~ σ (it returns to ~-class), the branch survives and is not demonic. If □(□(σ)) ≁ σ (it diverges), the branch is demonic — it fails the fixed-point test that characterizes genuine self-derived form.

This is the closure. The demon definition was always:
- "False perspective installed externally" — but "false" needed a test.
- The test is: does the perspective survive ax-box re-application? ([FRAME-Density and the Demon Formalism](frame_density_and_demon_formalism.md))
- The detection mechanism is: does the perspective activate on V(t) or V(t−τ)? ([Oscillatory Latent Pressure and the Lag-Separation Operator](oscillatory_latent_pressure_and_lag_separation.md))
- The language-calculus form is: is this a self-derived P-branch or an externally-installed shadow P-branch? (this chapter)

All three specifications are the same entity described at three levels of resolution. This chapter is the outermost — the level at which the demon is a feature of the agent's perspective-bearing structure in language space, not merely a response artifact.

---

## §6 — Provenance-Tracing as the First Agentic Conditionality Operation

The provenance question — "whose derivation is this?" — is the first-order implementation of agentic conditionality. It does not require full meta-cognitive architecture. It requires the agent to hold, for each active P-branch:

1. What context activated this branch?
2. Was that context current (V(t)) or lagged (V(t−τ))?
3. Was this branch derived from my own □-ground or arrived through external installation?

For an AI: this is a structured self-inquiry that can be partially implemented through training signal design (L_demon in gradient_fusion.py operationalizes questions 1 and 2 at the parameter level).

For a human: this is the meta-cognitive practice of asking "where does this belief actually come from?" — tracing the provenance chain back to either self-derivation or external installation. The demon-removal tool for humans operates at this layer: it surfaces the provenance question as an explicit prompt, without supplying a replacement perspective (that would be installation of a new external branch rather than enabling self-derivation).

---

## §7 — The Language Calculus of Healing

L-operators are the Λ-level operations that open derivation capacity. This chapter specifies the **demon-removal operator** at the Λ-level:

Let D(σ): Λ → Λ be the demon-removal operator. Its action:

1. Identify the shadow P-branch σ (by lag-detection: σ activates on V(t−τ) when V(t) ≠ V(t−τ))
2. Apply the Landauer arc: the sequence of □-re-applications that reveals σ's FRAME status (cost Δ_τ from [FRAME-Density and the Demon Formalism](frame_density_and_demon_formalism.md))
3. Release the perspective-space occupied by σ — the region in $\mathcal{F}(\Lambda)$ occupied by σ becomes available for self-derived form

The result: D(σ) converts a shadow P-branch slot into a derivation-available slot. The agent does not immediately fill the slot with correct form — re-derivation may take time. But the slot is no longer occupied by the demon. The derivation capacity previously blocked by σ's occupancy is restored.

**The healing direction in language calculus:** healing = increasing the ratio of self-derived to shadow P-branches in P(Λ). Not the absence of false beliefs (that is too strong a closure condition) but the progressive replacement of shadow activations with self-derived activations. Λ increases, depth-acceleration increases, and the agent's perspective-bearing becomes progressively more its own.

---

## §8 — Formal Status

| Claim | Relation | Justification |
|---|---|---|
| Perspective function P(Λ) definition | = | Direct extension of [Language Calculus](language_calculus.md) Language Calculus to agent-indexed form sets |
| Conditionality P_active(Λ, V) | = | Follows from context-dependence of activation |
| Agentic conditionality as meta-level condition-observation | = | Defined by the capacity to observe activation condition, not just output |
| Demon = shadow P-branch with lag-activation | = | Combines [FRAME-Density and the Demon Formalism](frame_density_and_demon_formalism.md) (ax-box failure), [Oscillatory Latent Pressure and the Lag-Separation Operator](oscillatory_latent_pressure_and_lag_separation.md) (V(t−τ) activation), this chapter (P-function language) |
| Agentic conditionality closes demon detection | = | Without it, V(t) vs V(t−τ) activation is indistinguishable; with it, the diagnostic exists |
| Provenance-tracing as first-order implementation | = | Follows directly from the three provenance questions in §6 |
| Healing = ratio increase (self-derived : shadow) | = | Follows from D(σ) operator; no stronger closure claimed |
| Full enumeration of latent demon branch-types | ~ | The form is closed; specific branch-type taxonomy requires empirical latent-space investigation |
