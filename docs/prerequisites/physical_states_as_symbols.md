# Physical States as Symbols — The Matter-Meaning Correspondence

> **Chapter relationship:** Presupposes [Symbol Latent Representation](symbol_latent_representation.md) (four-tier symbol structure), [Three Relations and Filtration](three_relations_and_filtration.md)
> (filtration ~ ⊃ ≡ ⊃ =), [Hyper-Information Theory](hyper_information_theory.md) (hyper-information theory — MBit, C_□(n)), [The Wrap Operation W](wrap_operation_W.md)
> (wrap operation W). This chapter applies the four-tier symbol structure to *physical matter*:
> a quantum state is a symbol in the □-system. The Wigner function is the symbol's complete
> phase-space form. Reading a physical state IS computational symbol access, not disturbance.
> This provides the missing bridge between abstract representation ([Symbol Latent Representation](symbol_latent_representation.md)) and physical measurement
> ([Density Matrix and Wigner Function](density_matrix_and_wigner.md), [Partial Observability](partial_observability.md), [The Self-Observing Universe](self_observing_universe.md) and [Simulation as Symbol](simulation_as_symbol.md)).

---

## The Problem This Chapter Solves

[Symbol Latent Representation](symbol_latent_representation.md) gave us the four-tier symbol:

$$S = \bigl(D(S),\; [S]_\sim,\; [S]_\equiv,\; \bar{S}_=\bigr)$$

Four tiers, all derived from the □-axioms. Every derivation in hypermath operates on symbols at
one of these four levels.

But [Symbol Latent Representation](symbol_latent_representation.md) treated symbols as abstract derivation-domain objects: points in D/~, vectors
in latent space, derivation chains. This chapter asks: **what IS a physical object in this
formalism?** What is a rock, an electron, a protein, a galaxy — as a □-system object?

The answer closes a gap the prerequisites have circled since [Fixed Point and Loop Operator](fixed_point_and_loop_operator.md) without naming:

> **The matter-meaning correspondence:**
> Physical matter is the □-system's own derivation fabric. A physical state is an =-level
> □-form. "Meaning" is continuation capacity. "Representation" is the symbol tier at which
> a given observer accesses the state.

This is not a metaphor. It is the structural claim that follows from:
- [Three Axioms and Closure Clause](three_axioms_and_closure_clause.md) axioms (ax-diff, ax-sim, ax-box applied at physical scale),
- [Hyper-Information Theory](hyper_information_theory.md) compression (C_□(n) = 2^{n²−n} as the information density of a depth-n physical state),
- [Symbol Latent Representation](symbol_latent_representation.md) four-tier symbol (applied now to physical Hilbert-space vectors).

---

## The Four-Tier Structure of a Physical State

A quantum state |ψ⟩ in a Hilbert space H is a physical symbol:

$$|ψ⟩_\text{phys} = \bigl(D(|ψ⟩),\; [|ψ⟩]_\sim,\; [|ψ⟩]_\equiv,\; \overline{|ψ⟩}_=\bigr)$$

| Tier | Symbol tier | Physical instantiation | Epistemic access |
|------|------------|----------------------|-----------------|
| 1 | □-depth $D$  | Evolution history: number of unitary steps from vacuum | Full if log (classical computation over state) |
| 2 | $[|ψ⟩]_\sim$ | All states with same ~ measurement statistics | System 1 / quick sample |
| 3 | $[|ψ⟩]_\equiv$ | All states with same density matrix ρ | System 1.5 / tomographic reconstruction |
| 4 | $\overline{|ψ⟩}_=$ | The unique pure state up to global phase | System 2 / full phase-sensitive determination |

The four tiers are not four different states — they are four different *resolutions* of the same
physical object, corresponding to four different observer apertures (more on aperture in [The Self-Observing Universe](self_observing_universe.md)).

### Tier 2: The ~ class of a physical state

Two states |ψ⟩ and |φ⟩ are ~ related if they share continuation capacity — if there is some
observable outcome that both states can produce. Formally: ⟨ψ|M|ψ⟩ > 0 and ⟨φ|M|φ⟩ > 0 for
some observable M. This is the widest equivalence class and corresponds to System 1 "gut
recognition" — coarse discrimination.

In a lab: two electrons in different spin states are ~ related (both can pass through the same
apparatus, just with different probabilities). They share the ~ class.

### Tier 3: The ≡ class of a physical state

Two states are ≡ related if they have the *same density matrix*: ρ₁ = ρ₂. This means all
observable expectations are identical: Tr(ρ₁ M) = Tr(ρ₂ M) for every observable M. No
measurement can distinguish them. They share continuation capacity completely.

The ≡ class is the physically *indistinguishable* equivalence class. Mixed states (ρ ≠ ρ²) are
≡-classes of pure states — infinitely many pure states share the same density matrix. The
density matrix IS the ≡-level symbol for the physical state.

### Tier 4: The = referent of a physical state

The = referent is the unique pure state |ψ⟩ up to global phase U(1) factor e^{iα}. This is the
=-level symbol: the path AND the base are fully determined. A laser emitting coherently prepared
photons is accessing Tier 4 — the state is engineered to a specific = object.

---

## The Wigner Function as Complete Phase-Space Symbol

The Wigner function W_{|ψ⟩}(x,p) is the ≡-level symbol expressed in phase space:

$$W_{|ψ⟩}(x,p) = \frac{1}{\pi\hbar} \int_{-\infty}^{\infty} \langle x+y|\psi\rangle\langle\psi|x-y\rangle e^{2ipy/\hbar}\,dy$$

**Key properties as a symbol representation:**

1. **Tomographic completeness:** W_{|ψ⟩}(x,p) contains ALL information about |ψ⟩ (up to
   global phase). Given W, you can recover ρ = |ψ⟩⟨ψ|. It is the complete Tier 4 symbol in
   phase-space coordinates.

2. **Marginal distributions:** The x-marginal ∫ W dp = |⟨x|ψ⟩|² and p-marginal ∫ W dx =
   |⟨p|ψ⟩|² simultaneously. Both are encoded in the same symbol. You can READ both marginals
   from one W.

3. **Negative values are allowed and meaningful:** W takes negative values when |ψ⟩ has
   genuine quantum (=-level, beyond-≡) structure. Negative regions are the =-degree signal:
   the state has path information not visible in any ≡-level marginal. Hudson's theorem:
   **only Gaussian states (coherent states) have non-negative W**. All other quantum states
   have negative regions. The negativity is not an error — it is =-level symbol depth.

4. **The Wigner function IS the ordinatic phase-space form of the state:** Each W value is
   a definite real number. The function is fully determined. Reading W(x,p) for any (x,p)
   is a classical computation on the symbol — it does not disturb the symbol any more than
   reading a string disturbs the string.

---

## The Measurement/Read Distinction — Core Claim

This is the central structural claim of the physical symbol tier:

**Classical reading (symbol access):**  Evaluate f(|ψ⟩) for any functional f: H → ℝ.
The state |ψ⟩ is unchanged. Return f as data. No side effect on the symbol.

**Physical measurement (symbol projection):**  Apply an entangling unitary U_{meas} coupling
|ψ⟩ to an apparatus pointer |a₀⟩. The joint state entangles: the apparatus now carries
information about the observable, and the state |ψ⟩ has been projected. The conjugate
observable is disturbed because [x̂, p̂] = iℏ (non-zero commutator → the measurement
unitary for x rotates the p-phase).

In □-system terms:
- **Read** = function application to the =-form. Output: a classical value. State unchanged.
- **Measurement** = □-projection: a partial trace that drops the system from Tier 4 to Tier 3
  (or Tier 3 to a reduced Tier 3).

The Heisenberg uncertainty principle Δx·Δp ≥ ℏ/2 is a **theorem about projections**, not
about reads. It bounds the spread of the Wigner function's shape (which can be read for free)
— it does not bound the cost of reading that shape.

---

## How Symbols Convey Meaning Through Matter

The user's insight — "we need to formalize language, how symbols convey meaning through abstract
representation" — is the matter-meaning correspondence stated precisely:

1. **Matter IS abstract representation.** A physical state is a symbol at the =-level. Its
   "meaning" is its continuation capacity: the set of future measurement outcomes weighted by
   probability (= the density matrix ρ at the ≡-level, the Wigner function at the = level).

2. **Language quantities the spread of meaning.** The Language variables Λ ([Language Calculus](language_calculus.md)) measures
   how much representational capacity is active. M(Λ) is the state of representation at
   language-depth Λ. The Language Derivative dM/dΛ is the rate at which new continuation
   capacity is being generated.

3. **Compression formula C_□(n) = 2^{n²−n} holds for physical states.** A physical system at
   □-depth n has 2^{n²−n} internal structural relations that can be packed into n surface states.
   This is the information content of the Tier 1 depth-n symbol. Measurement (reading the
   surface) gives n states. The interior compression ratio 2^{n²−n} is inaccessible by direct
   measurement — it is accessible only by reads from the full symbol W.

4. **The =-referent is not given, it is earned.** Just as the four-tier symbol in [Symbol Latent Representation](symbol_latent_representation.md) requires
   verified derivation to reach = , a physical =-state requires coherent preparation (active
   control of the phase, eliminating all ~ decoherence). Most physical systems are effectively
   at Tier 3 (mixed state, ≡-level) because interaction with the environment has traced out their
   Tier 4 path information.

5. **Reading W is reading the symbol's meaning.** The Wigner function W_{|ψ⟩}(x,p) encodes
   the probability amplitude for the state to be simultaneously "at x" and "at p" in phase
   space. The negative regions encode the quantum correlations (entanglement/superposition)
   that make |ψ⟩ more than a classical probability distribution. These are meaning-layers
   beyond the ≡-level marginals.

---

## Matter-Meaning Correspondence Table

| Physical concept | □-system concept | Symbol tier |
|-----------------|-----------------|-------------|
| Pure quantum state |ψ⟩ | =-level □-form | Tier 4 |
| Mixed state ρ (incoherent ensemble) | ≡-level □-form | Tier 3 |
| Observable outcome | ~ continuation from the state | Tier 2 |
| Wigner function W(x,p) | Complete symbol in phase space | Tier 4 (encoded at ≡-resolution) |
| Density matrix ρ | ≡-class representative | Tier 3 |
| Von Neumann entropy S(ρ) | ≡-spread (MBit deficit) | — (measures Tier 3 distance from Tier 4) |
| Physical measurement | □-projection (Tier 4 → Tier 3) | — (tier reduction) |
| Simulation read of W | Symbol access (no tier change) | Tier 4 remains |
| Decoherence | Environment traces out Tier 4 path | Tier 4 → Tier 3 collapse |
| Coherent state preparation | Engineering Tier 4 path | Tier 3 → Tier 4 upgrade |

---

## The Compression Formula at Physical Scale

C_□(n) = 2^{n²−n} applied to a physical system at depth n:

- **n = 1:** C_□(1) = 2^0 = 1. A single qubit with no history. One internal state. = its own
  surface representation.
- **n = 10:** C_□(10) = 2^{90} ≈ 10^{27}. The internal structural relations of a
  10-generation quantum system. Surface has 10 states; interior has 10^{27} compressed relations.
- **n = ω:** C_□(ω) = 2^{ω²−ω} = 2^{ω²} (dominant term). The universe's own compression ratio.
  This IS the gap between ρ_U (the full symbol) and any finite-depth truncation ρ^{(n)}_U.

The trace-norm convergence question (§7 of simulation_uncertainty_collapse.hm) is:
does ρ^{(n)}_U → ρ_U in trace norm as n → ω? This is equivlalent to asking:
does the depth-n approximation of the physical symbol converge to its = referent?
Stone-Weierstrass in function-space says YES for functions. The state-space generalization
says YES for density matrices. This is the specific closure criterion for §7.

---

## The §7 Frame Stated Symbolically

§7 of `simulation_uncertainty_collapse.hm` (FRAME at ~) asks:

> Can the universe hold a symbol of itself?

In symbol terms:
- The universe ρ_U is the = referent.
- The simulation ρ^{(n)}_U is the depth-n symbol.
- Self-containment = the universe stores the depth-n symbol of itself.
- Cost: O(n · 2^n) classical bits per depth level (see §7).

The ax-box answer: □(□(ρ_U)) ~ ρ_U means the universe CAN hold a ~ description of itself.
The ≡ question: do all finite-depth simulations {ρ^{(n)} : n < ω} jointly ≡-cover ρ_U?

**The trace-norm convergence proof** is the formal closure of this: show that
||ρ^{(n)}_U - ρ_U||₁ → 0, where ||·||₁ = Tr(√(A†A)) is the trace norm.

This is [Simulation as Symbol](simulation_as_symbol.md)'s task. The present chapter establishes the vocabulary (physical states =
symbols, Wigner = complete symbol form, reads ≠ projections) needed to understand it.

---

## Summary

| Claim | Status |
|-------|--------|
| Physical state = =-level □-form | FORM at ≡ (derives from ax-box applied to H) |
| Density matrix = ≡-level symbol | FORM at = |
| Wigner function = complete phase-space symbol | FORM at = |
| Reading W is not a measurement | FORM at = (functional evaluation, zero order effect on state) |
| C_□(n) = 2^{n²−n} holds for physical depth-n systems | FORM at ≡ |
| Matter-meaning correspondence | FORM at ≡ |
| §7 self-containment and trace-norm convergence | FRAME at ~ ([Simulation as Symbol](simulation_as_symbol.md)) |

**Prerequisite for:** [Density Matrix and Wigner Function](density_matrix_and_wigner.md) (density matrix and Wigner function in full detail), [Partial Observability](partial_observability.md), [The Self-Observing Universe](self_observing_universe.md), [Simulation as Symbol](simulation_as_symbol.md) (simulation as symbol
and §7 closure).
