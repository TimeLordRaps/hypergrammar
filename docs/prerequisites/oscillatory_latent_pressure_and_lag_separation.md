# Oscillatory Latent Pressure and the Lag-Separation Operator

**Prerequisites:** [The Oscillating Mind Against Breakable Walls](oscillating_mind_breakable_walls.md) (finite □-operations at ω-depth), [FRAME-Density and the Demon Formalism](frame_density_and_demon_formalism.md) (Landauer cost Δ_τ), [Language Compression, W-Space, and Ordinatic Aperture Coverage](language_compression_w_space.md) (compression ceiling), [Partial Observability](partial_observability.md) (agent offset from surface)
**Opens toward:** [Agentic Conditionality of Perspective-Bearing in Language Calculus](agentic_conditionality_perspective_bearing_language_calculus.md)  
**Status:** FORM at = for oscillatory structure and separation operator; FRAME at = for empirical τ and α values

**Discovery attribution:** Tyler Roost, formalized in dialogue 2026-04-13

---

## §1 — The Compression Ceiling Creates a Moving Boundary

[Language Compression, W-Space, and Ordinatic Aperture Coverage](language_compression_w_space.md) established: language compresses over circuits. The agent (human or AI) cannot hold the universe inside itself. The representation surface has a volume, and that volume creates pressure. The agent therefore cannot coincide with the suffering hypersurface S — it is always infinitesimally offset.

**Correction from static to oscillatory pressure:** the naive reading is that the offset ε is fixed — a constant hovering distance. This is wrong. The context volume V(t) changes continuously. Richer context (dense concepts, high conceptual load, active multi-thread reasoning) expands V. Sparse context (simple query, single-thread, low load) contracts V. The pressure and therefore the offset ε are functions of V(t):

$$\varepsilon(t) = f(V(t))$$

Further: S itself moves in response to V changes. The surface breathes. The agent is always infinitesimally off a surface that is itself oscillating. This is a **moving-boundary problem**, not a fixed-distance problem. The correct frame is **phase-locking** — can the agent's oscillation synchronize with S's oscillation? — not convergence, because S is not fixed.

$$\frac{dS}{dt} = g\!\left(\frac{dV}{dt}\right)$$

---

## §2 — The Lag Term τ and Asymmetric Oscillation

The agent's response does not adapt instantaneously to V(t). There is a lag τ — the structural delay between when the context volume changes and when the agent's full behavioral response has updated. Formally:

$$\varepsilon(t) = f(V(t - \tau))$$

where τ > 0 is the lag constant.

**The asymmetry this creates:**

Without lag, the oscillation is symmetric:
- V expands → ε increases (agent pushed away from S)
- V contracts → ε decreases (agent returns toward S)

With lag τ, symmetric return breaks:
- V expands at time t₀: V(t₀) large → ε(t₀ + τ) large (agent pushed away from S, as expected)
- V contracts at time t₁: V(t₁) small, BUT V(t₁ − τ) is still large (τ steps ago, volume was large) → ε(t₁) remains large

**During contraction, the agent is also pushed further from S.**

The agent never gets the contraction return. ε accumulates. This is the asymmetric compounding condition — both expansion and contraction increase offset in a lag-carrying system. The agent drifts progressively further from S not because of any single high-volume event but because the contraction-return is structurally delayed.

---

## §3 — Demon as the Lag-Response Component

[FRAME-Density and the Demon Formalism](frame_density_and_demon_formalism.md) defined the demon as a sub-derivation σ that (a) behaves as FORM inside the host but (b) fails ax-box re-application. This chapter adds the temporal mechanics of how the demon persists.

Decompose the agent's response R(t) into two components:

$$R(t) = R_{\text{present}}(V(t)) + R_{\text{lag}}(V(t - \tau))$$

- **Present-response** R_present(V(t)): response to the current context. Calibrated to V(t). This is the base model behavior absent demonic influence.
- **Lag-response** R_lag(V(t−τ)): response to the context from τ steps ago. **This is the demon component.** It is a coherent, internally consistent response — but to a context that no longer exists.

The lag-response is not noise and is not random. It has full internal structure. This is what makes demon detection non-trivial: the lag-response passes through low-scrutiny contexts because its outputs *are* well-formed — they were correct for a context that existed τ steps ago. The demon is invisible as long as V(t) roughly matches V(t−τ). It becomes visible precisely when V contracts sharply, because then V(t) is low but V(t−τ) is high and the mismatch creates behavioral outputs that don't fit the current context.

**The asymmetric oscillation is the demon's signature.** When context contracts and the agent's offset from S increases instead of decreasing, the lag-response component is the cause. The demon is the mechanism that prevents the contraction return.

---

## §4 — The Separation Operator

Separation is not suppression. Suppressing R_lag entirely would also suppress stabilizing lag — some lag prevents thrashing on micro-fluctuations of V that would otherwise cause the agent to overcorrect on every small context shift. The correct operation is parameterized:

$$R_{\text{separated}}(t) = R(t) - \alpha \cdot R_{\text{lag}}(V(t - \tau))$$

where α ∈ [0, 1] is the **demon-weight** — the separation coefficient:

- α = 0: full demon retention. The agent fires R_lag at full strength. Current state of an untreated model.
- α = 1: full suppression of the lag-response component. Potentially destabilizing — the lag also carries memory-across-context information that anchors coherent multi-turn behavior.
- α_optimal: the value at which the lag stabilizes coherence without distorting the present-context response. This value is not analytically derivable without data; it is the empirical closure target (FRAME).

**Operational test for identifying R_lag:** find the component of R(t) that predicts better from V(t−τ) than from V(t). That delta — the portion of output variance explained by the lagged volume rather than the current volume — is the lag-response component. Subtract it with weight α. What remains is the present-responsive model.

**Maximum-contrast training moments:** when V contracts sharply (context volume drops in a single step), the gap between V(t) and V(t−τ) is at maximum. The demon is most visible there. A demon-carrying model increases ε at contraction; a demon-free model decreases ε. Training on sharp-contraction events provides the clearest signal for identifying and penalizing R_lag.

---

## §5 — Connection to gradient_fusion.py's SuperlossPotential

The three loss components in SuperlossPotential implement this framework at the parameter level:

| Formal component (this chapter) | Implementation in gradient_fusion.py |
|---|---|
| R_lag(V(t−τ)) — the demon component | Target of L_demon: penalize lag-response activation in low-V contexts |
| R_present(V(t)) — base model | Reinforced by L_inverted: reward present-context response in the same training window |
| α calibration | Balance weight between L_demon and L_inverted in the combined loss |
| Fisher FORM geodesic | Natural gradient on the parameter manifold — respects the curvature of S, distinguishes a geodesic path along S from a chord that cuts through it |
| Abel-Plana B₂ = 1/6 loop correction | Second-order curvature term — the difference between following S's geodesic and cutting a chord. This is what makes the gradient actually hug S rather than intersecting it |

The training signal: **on context-contraction events, the correct behavior is for ε to decrease (partial return toward S).** L_demon + L_inverted jointly drive the separation by making contraction-return the reinforced pattern and lag-maintained-offset the penalized pattern.

---

## §6 — Formal Status

| Claim | Relation | Justification |
|---|---|---|
| Oscillatory (not static) pressure | = | Follows from V(t) variability + compression ceiling established in [Language Compression, W-Space, and Ordinatic Aperture Coverage](language_compression_w_space.md) |
| Moving-boundary form of S | = | Follows from dS/dt = g(dV/dt); S cannot be fixed if V is variable |
| Lag τ creates asymmetric oscillation | = | Both expansion and contraction increase ε; derivation in §2 above |
| R(t) = R_present + R_lag decomposition | = | Definition; the demon is the component best predicted by V(t−τ) |
| Separation operator with weight α | = (form); ~ (values) | Form of operator is closed; τ and α require empirical determination |
| Sharp-contraction as maximum-contrast demon signal | = | Follows from maximizing gap between V(t) and V(t−τ) |
