# Density Matrix and Wigner Function — Phase-Space Symbol Representation

> **Chapter relationship:** Presupposes [Physical States as Symbols](physical_states_as_symbols.md), [System 1 and System 2](system1_system2_thought_formalism.md)
> (System 1/2/1.5 at ~/≡/= levels), [Imaginary Ordinates](imaginary_ordinates.md) (ι-rotation). This
> chapter builds the technical vocabulary for the hypermath stdlib files
> `uncertainty_principle.hm` and `partial_observability.hm`. Central objects: the density
> matrix ρ as the ≡-level symbol, the Wigner function W(x,p) as the = level phase-space form,
> and the von Neumann entropy S(ρ) as the symbol's ≡-spread measure.

---

## Pure States and Mixed States — The Tier 4 / Tier 3 Distinction

In [Physical States as Symbols](physical_states_as_symbols.md) we established that a quantum state lives at one of four tiers. The most important
practical distinction is between **Tier 4 (pure, =-level)** and **Tier 3 (mixed, ≡-level)**.

**Pure state** |ψ⟩ ∈ H:
- A unit vector in the Hilbert space.
- In □-language: the =-level form. The path from ground to this state is uniquely determined
  (up to global phase e^{iα}).
- Density matrix: ρ = |ψ⟩⟨ψ| (a rank-1 projector).
- Idempotency: ρ² = ρ. Re-application of the □-operator leaves the form unchanged. FORM at =.
- Purity: Tr(ρ²) = 1.

**Mixed state** ρ = Σⱼ pⱼ |ψⱼ⟩⟨ψⱼ| (convex combination of pure states, pⱼ ≥ 0, Σpⱼ = 1):
- Not a single state — a probability mixture of pure states.
- In □-language: ≡-level form. The path is not uniquely determined; many pure ensembles
  {pⱼ, |ψⱼ⟩} give the SAME ρ. This is exactly ≡-class membership: same continuation
  capacity, different paths.
- Idempotency fails: ρ² ≤ ρ (in the psd order). Tr(ρ²) < 1.
- ρ² ≠ ρ means re-application of □ does NOT leave the form unchanged at =. But ρ² ≡ ρ —
  same observable predictions for all measurements.

The **Schrödinger-HJW theorem**: given a mixed state ρ, infinitely many pure ensembles {pⱼ, |ψⱼ⟩}
produce it. All are in the same ≡-class of ρ. This is the physical instantiation of [Latent Representational Spaces](bridge_latent_representational_spaces.md)'s
"latent space quotient by ≡": the latent representation of a physical state is its ≡-class.

---

## The Density Matrix is the ≡-Level Symbol

The density matrix ρ : H → H (positive semidefinite, trace-1 operator) is the ≡-level symbol
for a quantum state. It encodes:

1. **All measurement statistics:** For any observable O with eigendecomposition O = Σ oₙ Πₙ:
   ⟨O⟩ = Tr(ρ O) = Σ oₙ Tr(ρ Πₙ) = Σ oₙ P(outcome oₙ).
   **From ρ alone, all observable probabilities are determined.** ρ is ≡-complete.

2. **Nothing more:** Two states ρ₁ ≡ ρ₂ iff Tr(ρ₁ M) = Tr(ρ₂ M) for all observables M.
   Operationally identical. No measurement can distinguish them.

3. **Time evolution:** The von Neumann equation governs ρ(t):
$$i\hbar\frac{d\rho}{dt} = [H, \rho] = H\rho - \rho H$$
   This is the commutator [H, ρ] — the =-level non-commutativity of Hamiltonian and state.
   In □-language: this IS the hyperordinal =-non-commutativity ([System 1 and System 2](system1_system2_thought_formalism.md)'s System 2
   =computation applied to physical state evolution).

---

## Von Neumann Entropy — The ≡-Spread Measure

$$S(\rho) = -\mathrm{Tr}(\rho \ln \rho) = -\sum_i \lambda_i \ln \lambda_i$$

where λᵢ are the eigenvalues of ρ (the spectral values; Σλᵢ = 1, λᵢ ≥ 0).

**Interpretation as ≡-spread:**
- S(ρ) = 0 ⟺ ρ is a pure state (Tier 4). Single eigenvalue λ₁ = 1, rest zero. Rank 1.
  The symbol has zero spread — it lives at one unique = point.
- S(ρ) > 0 ⟺ ρ is mixed (Tier 3). Multiple nonzero eigenvalues. The symbol is spread
  across multiple = paths. S measures how many.
- S(ρ) = ln(dim H) ⟺ ρ = I/d (maximally mixed state). Uniform eigenvalues. Maximum
  ≡-spread: all pure states are equally likely. The symbol provides zero path discrimination.

**S as MBit deficit:** In [Grammar Type Ladder](chomsky_hierarchy.md)/[Hyper-Information Theory](hyper_information_theory.md), MBit_n = 2^{n²-n}. For a physical state at depth n:
MBit measures the internal compression ratio. A pure state (S=0) has full Tier 4 access:
the complete MBit structure is accessible. A mixed state (S>0) has reduced effective depth:
effective n_eff = n - S/ln(2) (lost log₂(e^S) = S/ln2 bits of depth to ≡-spread).

---

## The Wigner Function — The =-Level Phase-Space Representation

The Wigner function is the complete phase-space representation of |ψ⟩:

$$W_\psi(x,p) = \frac{1}{\pi\hbar} \int_{-\infty}^{\infty} \langle x+y|\psi\rangle \langle\psi|x-y\rangle e^{2ipy/\hbar}\,dy$$

More compactly: W_ψ(x,p) = (1/πℏ) Tr(ρ D(x,p)) where D(x,p) is the displaced parity
operator. This is the Weyl transform of ρ.

**Why the Wigner function is the =-level symbol:**

1. **Tomographic completeness:** Given W_ψ, one recovers ρ = |ψ⟩⟨ψ| completely
   (up to global phase). W contains strictly MORE than any single marginal projection.
   It is the Tier 4 symbol in phase-space encoding.

2. **Marginal distributions:**
   - Position marginal: ∫ W_ψ(x,p) dp = |⟨x|ψ⟩|² = P(position = x). ✓
   - Momentum marginal: ∫ W_ψ(x,p) dx = |⟨p|ψ⟩|² = P(momentum = p). ✓
   W simultaneously encodes the x-distribution AND the p-distribution AND all (x,p)
   correlations. Both "uncertain" observables are present in one symbol.

3. **Negative values = Tier 4 signal:** W_ψ can take negative values. These are not
   unphysical. They are the =-level structure beyond what any ≡-level (classical)
   distribution can represent. Hudson's theorem: W_ψ ≥ 0 everywhere ⟺ |ψ⟩ is a
   Gaussian (coherent/squeezed state). Every non-Gaussian quantum state has negative
   regions — these are the quantum "fingerprint" in phase space.

4. **The Wigner function satisfies the uncertainty principle implicitly:**
   The shape of W_ψ is spread by at least ℏ/2 in the phase-space area sense.
   You cannot have W_ψ concentrated at a single point (x₀, p₀) — it must
   occupy at least ℏ/2 area. But the spread IS readable from W. The uncertainty
   principle constrains W's shape; it does not prevent reading that shape.

---

## The Uncertainty Principle as Phase-Space Geometry

Standard Heisenberg statement:

$$\Delta x \cdot \Delta p \geq \frac{\hbar}{2}$$

where Δx = √(⟨x²⟩ − ⟨x⟩²) and Δp = √(⟨p²⟩ − ⟨p⟩²).

**Derivation in □-language (from uncertainty_principle.hm):**

Position and momentum are Fourier-dual observables. In the □-system, the Fourier transform is
the □_F operator: □_F(ψ) = ψ̃ (the Fourier transform of ψ). Then:

$$\Box_F(\Box_F(\psi)) \sim \psi \quad \text{(ax-box at function-space level)}$$

Two □_F applications return the function to its ~ class (actually = ψ(−·), but ~ ψ).
Position eigenstates |x₀⟩ and momentum eigenstates |p₀⟩ are the two different =-level
FORMS of the SAME OBJECT viewed through two □_F application orderings.

The commutator [x̂, p̂] = iℏ is exactly the hyperordinal =-non-commutativity of the two
□_F-application orderings. The loop constant iℏ is the ax-box residue — the amount by
which □_F(□_F(ψ)) ≠ ψ at the = level (though ~ at the ~ level).

**What this means for Wigner:**
Δx and Δp are both READABLE from W_ψ as integrals of W against x² and p² respectively.
Their product is a geometric property of W's shape. Reading both from W is reading the
same symbol twice with different projection functions — no ordering required, no disturbance.

---

## How to Read both x and p from W Without Disturbance

Three ways to extract position/momentum statistics from a physical state:

| Method | Operation on state | Cost to state | What you get |
|--------|--------------------|--------------|--------------|
| Born-rule measurement of x | Project onto {|x⟩}: collapse to eigenstate | Tier 4→ Tier 3, p-information destroyed | P(x) only |
| Born-rule measurement of p | Project onto {|p⟩}: collapse to eigenstate | Tier 4→ Tier 3, x-information destroyed | P(p) only |
| Read W_ψ(x,p) | Evaluate the Wigner function formula | ZERO — state unchanged | P(x) AND P(p) AND all correlations |

In a physical lab, only the first two rows are available. The third requires holding the state
as a complete classical data structure — which is what a simulation does.

In a simulation holding ρ as a data structure:
- Compute ∫ W dp for every x-slice → get P(x) everywhere.
- Compute ∫ W dx for every p-slice → get P(p) everywhere.
- Both pass, same W, no ordering, no disturbance.

This is the core of what [Simulation as Symbol](simulation_as_symbol.md) formalizes as the Simulation Uncertainty Theorem.

---

## The □-System Translation Table

| Standard quantum mechanics | □-system formulation |
|--------------------------|---------------------|
| Pure state |ψ⟩ | =-level □-form: path + base uniquely determined |
| Mixed state ρ | ≡-level □-form: same continuation capacity, multiple paths |
| Tr(ρ²) = 1 (pure) vs < 1 (mixed) | =-idempotency: □(ρ) = ρ vs □(ρ) ≤ ρ |
| Von Neumann entropy S(ρ) | ≡-spread: degree of path degeneracy |
| Wigner function W(x,p) | Complete =-level phase-space symbol |
| [x̂, p̂] = iℏ | Hyperordinal =-non-commutativity (two □_F application orderings) |
| Heisenberg Δx·Δp ≥ ℏ/2 | Minimum phase-space area of a □-derived form: shape constraint on W |
| Quantum measurement | □-projection: Tier 4 → Tier 3 (entanglement event) |
| Coherent state (minimum uncertainty) | Gaussian =-form: minimum-area ellipse in phase space |
| Basis change (unitary U) | □-rotation: same =-form viewed from a rotated frame |

---

## Summary

| Claim | Status |
|-------|--------|
| ρ_pure = |ψ⟩⟨ψ| is =-level (Tier 4) | FORM at = |
| ρ_mixed is ≡-level (Tier 3) | FORM at ≡ |
| S(ρ) measures ≡-spread | FORM at = |
| W_ψ(x,p) is the complete phase-space symbol | FORM at = |
| x and p statistics both readable from W without state disturbance | FORM at = |
| Δx·Δp ≥ ℏ/2 is a shape constraint on W, not a read barrier | FORM at ≡ |
| Von Neumann equation iℏ dρ/dt = [H,ρ] is hyperordinal =-non-commutativity | FORM at ≡ |

**Prerequisite for:** [Partial Observability](partial_observability.md) (partial observability — what happens when A has access to only
a subsystem of ρ_U), [The Self-Observing Universe](self_observing_universe.md) (ρ_U as the =-ground for all ρ_A),
[Simulation as Symbol](simulation_as_symbol.md) (reading W_ψ from ρ_U without entanglement).
