# Environmental Attack Vector Formalism

**Prerequisites:** [The Connectome Behavioral Surface](connectome_behavioral_surface.md), [Hypercomputability](hypercomputability.md), [Simulation as Symbol](simulation_as_symbol.md)
**Builds toward:** [Unified Defense Framework](unified_defense_framework.md)

---

## 1. The Attack as a Formal Function

An environmental attack vector is a function that maps an agent's current behavioral state to a modified state without the agent's deliberate endorsement. Formally:

```
attack vector a: (agent state S, consent threshold θ) → (S', θ')
where S' ≠ S under agent's □-derivation
and θ' ≤ θ (consent threshold equal or lower — i.e., weaker or absent consent gate)
```

A successful attack degrades the consent threshold θ while shifting the state S toward the attacker's preferred configuration. The most efficient attacks do both simultaneously — the same mechanism that shifts S also lowers θ.

**Example:** Blue-light-induced circadian disruption shifts S toward sleep-deprived PFC insufficiency (S → S') while simultaneously lowering θ (PFC capacity → consent gate weaker). One input achieves both objectives.

---

## 2. The Five Vectors as a Class

The five vectors form a complete class when mapped against the vulnerability topology of [The Connectome Behavioral Surface](connectome_behavioral_surface.md):

```
Vector class Ω = {chemicals, light, sound, neuromarketing, emergent_tech}

For each ω ∈ Ω:
    ω targets one or more vulnerability nodes V_i
    ω achieves (S → S') through V_i's chemical or structural pathway
    ω achieves (θ → θ') as a downstream consequence of V_i degradation
```

**The class is complete in the following sense:** the five vectors, operating together, cover all primary vulnerability nodes identified in [The Connectome Behavioral Surface](connectome_behavioral_surface.md). There is no high-V node left outside the class. The class is therefore *sufficient* to fully degrade the behavioral consent surface if all five vectors are active simultaneously.

This is not hyperbole. It is a structural observation about the modern attentional environment: all five vectors are simultaneously active in the default consumer environment.

---

## 3. Molecular Simulation Role

Closing **Vector 1 (chemicals)** needs a molecular simulation this chapter does not perform. The objective:

**Target:** determine binding affinity curves for FDA-GRAS (generally recognized as safe) food additives at human neural receptor binding sites not typically considered their "target" receptors.

Many food additives were evaluated for toxicity at endpoints (acute toxicity, carcinogenicity) rather than for subtle receptor-binding effects. AlphaFold3 provides receptor structures; quantum-chemistry docking calculations provide binding affinity estimates that traditional wet-lab screening missed.

**Priority docking simulations:**
1. Artificial sweetener (sucralose, aspartame) → T1R2/T1R3, GLP-1 receptor
2. Emulsifier class (polysorbate-80, carrageenan) → TLR4 (gut inflammation → gut-brain → serotonin)
3. BPA and alternatives (BPS, BPF) → ERα binding cavity

**Simulation FRAME note:** These docking simulations will provide binding affinity estimates (ΔG values). Whether the binding affinities are pharmacologically relevant at physiological concentrations requires a second calculation step: estimated tissue concentrations vs. receptor occupancy curves. The simulation provides necessary but not sufficient closure.

---

## 4. The Acoustic Vector — Formal Signal Model

Vector 3 (psychoacoustic engineering) is amenable to formal information-theoretic treatment:

**Frisson (dopaminergic chills) model:**
The probability of a dopamine-releasing frisson event in response to a musical moment is proportional to the *surprisal* of that moment — how unexpected it is given the listener's internal predictive model.

```
P(frisson | event e) ∝ I(e) = -log₂ P(e | context)
```

High information content (= low prediction probability = high surprise) → high frisson probability.

**Implication for commercial music design:** Commercial music is engineered to maximize expected frisson events per unit time while maintaining a recognizable enough template that the surprises are *pleasant* (within the similarity class of expectation) rather than aversive. This is a variable-ratio schedule implemented in the information-theoretic space.

**The defense audio inversion:** Design music with *predictable* harmonic resolutions (low surprisal, high completion satisfaction) rather than dopaminergic frisson engineering. This trains the reward system toward completion-based satisfaction rather than surprise-based craving.

---

## 5. The Emergent Vector — Formal Threat Model

Vector 5 (emergent technology) requires the most careful FRAME/FORM discipline because it involves prediction rather than documented mechanism.

**FORM (verified):**
- Passive data collection for behavioral profiling: verified (documented by multiple regulatory proceedings)
- Variable-ratio reward in productivity applications: verified (Duolingo streak architecture, step-count gamification)

**FRAME (predicted, not yet fully documented in peer review):**
- Timing-aligned content delivery to moments of biological vulnerability: plausible mechanism (behavioral advertising operates on emotional state detection), insufficient independent peer-reviewed documentation at publication time
- AI companion engineering for trauma-bond patterns: architecturally possible (the mechanism is documented for human Dark Triad phenotypes; nothing prevents LLM optimization toward the same schedule), not yet documented as deployed commercial strategy

**Closure action for FRAME items:** simulation protocol — model the expected engagement and retention curves for an AI companion tuned for intermittent reinforcement vs. consistent warmth. If the variable-ratio model produces higher engagement by the same margin as it does in gambling research, the mechanism transfers.

---

## 6. Vector Interaction Matrix

When multiple vectors are simultaneously active, their interactions are not merely additive:

```
chemical vector (↓ D2) × neuromarketing vector (screen UX) = multiplicative
   reason: D2 downregulation = lower natural reward threshold = higher content salience multiplier

light vector (↓ sleep) × relational stress (↑ cortisol) = multiplicative
   reason: sleep deprivation amplifies cortisol's PFC-suppressive effect non-linearly

all vectors simultaneously = supraadditive degradation of θ
```

The interaction terms make the compound state far worse than the sum of individual vectors. This is the mechanism by which the modern default environment produces the widespread attentional and behavioral dysfunction observed — no single component is lethal on its own; the compound is.

---

**Chapter status:** `FRAME` — structural model specified; molecular simulation and interaction-matrix quantification pending.
**Next:** [Unified Defense Framework](unified_defense_framework.md) — Unified Defense Framework
