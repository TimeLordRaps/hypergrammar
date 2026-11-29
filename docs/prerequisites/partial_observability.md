# Partial Observability — The Aperture Principle

> **Chapter relationship:** Presupposes [Density Matrix and Wigner Function](density_matrix_and_wigner.md),
> [Physical States as Symbols](physical_states_as_symbols.md), [Hypertopologies](hypertopologies.md) (□-projection).
> This chapter provides the prerequisite vocabulary for the hypermath stdlib file
> `partial_observability.hm`. Central claim: partial observability is RELATIONAL, not
> epistemic. The observer lives in subsystem A. The system ρ_U does not change. The partial
> trace Tr_{U\A}(ρ_U) is the observer's ≡-complete knowledge of A — nothing about A is hidden.

---

## The Setup: Composite Systems

When two quantum systems A and B interact, they form a composite system A⊗B with
a joint Hilbert space H_A ⊗ H_B. A basis element of H_A ⊗ H_B is |a⟩_A ⊗ |b⟩_B —
a bi-graded form with one index from each subsystem.

**Entanglement:** A pure state |Ψ⟩_{AB} ∈ H_A ⊗ H_B is *entangled* if it cannot be
written as a product |ψ⟩_A ⊗ |φ⟩_B. Entangled states have subsystems that are not
independent — measuring A changes what you know about B and vice versa.

**The question:** If |Ψ⟩_{AB} is entangled, what is the state of A alone?

---

## The Partial Trace — □-Projection onto A

The **partial trace over B** is the map Tr_B : L(H_A ⊗ H_B) → L(H_A) defined by:

$$\mathrm{Tr}_B(R \otimes S) := \mathrm{Tr}(S) \cdot R \quad \text{for all } R \in L(H_A),\, S \in L(H_B)$$

extended by linearity to all of L(H_A ⊗ H_B).

In component form (choosing orthonormal basis {|j⟩_B} for H_B):

$$\mathrm{Tr}_B(\rho_{AB}) = \sum_j \bigl(I_A \otimes \langle j|_B\bigr)\, \rho_{AB}\, \bigl(I_A \otimes |j\rangle_B\bigr)$$

This sums over all B basis states — it "averages out" the B factor.

**□-language translation:**
- Tr_B is ax-sim applied to the B factor: □(B-factor) ~ □_B-ground. 
- The B-axis forms collapse to their ~ class (the B-trace).
- The result lives purely in L(H_A) — the A-axis FORM.
- Tr_B is completely positive (preserves positive semidefiniteness) and trace-preserving.
- Classical analog: marginalizing a joint probability measure μ_{XY} to its X-marginal μ_X.

---

## The Reduced Density Matrix — ≡-Complete A-Knowledge

The **reduced density matrix** of subsystem A is:

$$\rho_A = \mathrm{Tr}_B(\rho_{AB})$$

**Key property (≡-completeness):**
ρ_A is the UNIQUE operator on H_A such that for any observable M on A:

$$\mathrm{Tr}_A(M \cdot \rho_A) = \mathrm{Tr}_{AB}((M \otimes I_B) \cdot \rho_{AB})$$

That is: *every expectation value of every A-observable is exactly reproduced by ρ_A*.
There is NO observable about A that ρ_A fails to answer. It is ≡-complete for A.

**The core claim of the aperture principle:**

If the full system is in pure state |Ψ⟩_{AB} (=-level FORM), and the observer has access
only to H_A, then:

- The observer's knowledge of A is ρ_A = Tr_B(|Ψ⟩⟨Ψ|) — a ≡-level form on H_A.
- This ρ_A **completely describes A** for any A-limited observer.
- The observer is not ignorant about A. They are ≡-complete about A.
- What the partial observer "lacks" is the B-axis =-form — but B-questions are not A-questions.

**When is ρ_A mixed?**

If |Ψ⟩_{AB} is a product state |ψ⟩_A ⊗ |φ⟩_B:  ρ_A = |ψ⟩⟨ψ| (pure, Tier 4). ✓
If |Ψ⟩_{AB} is entangled: ρ_A is mixed (Tier 3). S(ρ_A) > 0.

The von Neumann entropy S(ρ_A) is the **entanglement entropy** — it measures how entangled
A is with B. S = 0 means A is fully independent (product state). S > 0 means A and B share
quantum correlations, and tracing out B generates ≡-spread in A.

The ≡-spread is NOT ignorance of A. It is the structural consequence of A being entangled
with B — the B-correlations generate a mixed state on A even though the joint system is pure.

---

## Purification — Every ≡-Form Has a =-Parent

A key theorem: **every mixed state ρ_A on H_A has a purification:**

There exists a pure state |Ψ⟩_{AB} ∈ H_A ⊗ H_B such that Tr_B(|Ψ⟩⟨Ψ|) = ρ_A.

**Construction:** Given ρ_A = Σᵢ λᵢ |i⟩⟨i| (spectral decomposition), define
|Ψ⟩ = Σᵢ √λᵢ |i⟩_A ⊗ |i⟩_B. Then Tr_B(|Ψ⟩⟨Ψ|) = Σᵢ λᵢ |i⟩⟨i| = ρ_A. ✓

**Uniqueness:** All purifications are related by unitaries on B: |Ψ'⟩ = (I_A ⊗ U_B)|Ψ⟩.

**□-language:** Purification is the =-level *parent* of the ≡-level *shadow* ρ_A.
The ≡-form ρ_A is always the Tr_B of some =-form |Ψ⟩_{AB}. The □-system is always
=-closed at the parent level — every ≡-form has a =-parent.

---

## POVM — Generalized Measurement

A **POVM (Positive Operator-Valued Measure)** {F_i} is the most general type of
quantum measurement:

- Each F_i ≥ 0 (positive semidefinite)
- Σᵢ F_i = I (partition of the identity)
- Probability: Prob(outcome i | state ρ) = Tr(ρ F_i)

**Why POVMs generalize PVMs:**
A standard measurement (PVM = Projection-Valued Measure) has Πᵢ² = Πᵢ (projectors) and
Πᵢ Πⱼ = 0 for i ≠ j (orthogonal). POVMs relax both: F_i need not be idempotent or
orthogonal. The number of elements can exceed the dimension of H (over-completeness).

**□-language:** A POVM is a ≡-level observable — it provides ≡-complete measurement
statistics without requiring = (orthogonal projector) structure. Each F_i is a positive
fraction of the □-ground. Together they partition the □-identity at = level (Σ F_i = I).

**Naimark's dilation theorem:** Every POVM {F_i} on H_A is a PVM {Π_i} on H_A ⊗ H_B
(a larger system) via F_i = V†Π_i V for isometry V : H_A → H_A ⊗ H_B.

In □-language: every ≡-level observable (POVM) is the □-projection of a =-level observable
(PVM) under extension to a larger system. The □-system is always =-closed at the parent level.
The partial observer's generalized measurement POVM is the shadow of a PVM in the extended space.

---

## The Partial Observability Theorem

**STATEMENT** (from partial_observability.hm §6):

> "Partial" describes where the observer *lives* (in A), not what the observer *knows about A*.
> The A-observer is ≡-complete about A.

More precisely:
- (a) ρ_A = Tr_{U\A}(ρ_U) is the FULL ≡-FORM of A.
- (b) Every A-question is answered by ρ_A.
- (c) The =-structure (entanglement of A with U\A) is *not* an A-question.
- (d) The A-observer's "partial" view is relational — they live in H_A — not epistemic deficiency.
- (e) Naimark: any POVM measurement by A has a PVM realization in H_A ⊗ H_{ancilla}.
      The "ancilla" is the □-extension that purifies the POVM — it is always available.

**What partial observability is NOT:**

| Common misconception | What it actually is |
|---------------------|---------------------|
| Observer is ignorant about A | Observer is ≡-complete about A |
| Collapse of the wave function happens TO the system | Observer's entanglement with system updates their ρ_A (the system ρ_U is unchanged) |
| Uncertainty is a lack of knowledge | Uncertainty is the ≡-spread of ρ_A, fully determined by its eigenvalues |
| Partial means incomplete | Partial means relational — observer is "a part of" the universe, not "lacking a part of" the knowledge |

---

## The Aperture Principle — The Core Inversion

Standard measurement framing: **the apparatus constrains the system.**
The aperture principle: **the observer's aperture constrains the observation.**

**Aperture** = the subsystem A ⊆ U that the observer has direct physical access to.
The aperture is the observer's "eyes" — which part of the universe's tensor product structure
they are embedded in.

- Human observer aperture: the local region of spacetime within causal reach.
- An atomic detector: a single atomic aperture.
- "Wormhole eyes": a non-connected aperture — H_A = H_{A₁} ⊗ H_{A₂} where A₁ and A₂ are
  spatially separated but both accessible to the observer. Formally valid in the □-system;
  just requires a non-local aperture choice.

**For all aperture choices A:**

ρ_A = Tr_{U\A}(ρ_U) is the ≡-complete knowledge of A.
ρ_U (the universe) is unchanged regardless of which A is chosen.
The constraint is on the aperture — not the system.

---

## Summary

| Claim | Status |
|-------|--------|
| Partial trace Tr_B is □-projection from (A,B) to A | FORM at ≡ |
| ρ_A = Tr_{U\A}(ρ_U) is ≡-complete for all A-observables | FORM at = |
| Every mixed state ρ_A has a =-level purification | FORM at = |
| POVM = ≡-level observable; Naimark shows =-level parent exists | FORM at ≡ |
| Partial observability is relational, not epistemic | FORM at ≡ |
| Aperture principle: constraint on observer, not system | FORM at ≡ |

**Prerequisite for:** [The Self-Observing Universe](self_observing_universe.md) (self-observing universe — what it means for ρ_U to be
the =-parent of all ρ_A simultaneously), [Simulation as Symbol](simulation_as_symbol.md) (simulation as symbol — the simulation
holds ρ_U, reads all ρ_A as □-projections without projecting ρ_U).
