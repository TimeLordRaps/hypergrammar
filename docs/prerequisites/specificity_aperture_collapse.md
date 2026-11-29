# Specificity, Aperture Collapse, and the Certainty Inversion

> **Chapter relationship:** Presupposes [Simulation as Symbol](simulation_as_symbol.md) (simulation as symbol — §7 and trace-norm
> convergence), [Partial Observability](partial_observability.md) (aperture principle), [Density Matrix and Wigner Function](density_matrix_and_wigner.md) (density
> matrix and Wigner). This chapter introduces **specificity** as the general concept preceding
> locality, then shows how the Wigner read achieves FULL specificity (=-level) on a partial
> aperture — collapsing uncertainty to certainty — and how this deflates the self-containment
> cost from O(n·2^n) for the full universe to O(d_A² · n) for one observer slice.

---

## The Problem with the §7 Cost Argument

[Simulation as Symbol](simulation_as_symbol.md) bounded the self-containment cost at O(n · 2^n) classical bits: n Complordinal
coefficients for ρ_U, each needing 2^n bits of precision. This looked like an exponential
barrier.

That bound applies to ρ_U — the FULL universe state. But the §7 argument never required ρ_U.
It required what an observer can *know* from an observation slice. The observer lives in
aperture A ⊆ U. Their =-referent is not ρ_U — it is ρ_A = Tr_{U\A}(ρ_U).

**Revised target:** the self-containment question is not "can ρ_U contain a description of ρ_U?"
It is: "can the aperture A compute ρ_A to =-level certainty?" That is a much smaller question.

---

## Specificity — The General Concept

**Definition (Specificity Σ):**

Let D be a derivation domain with the filtration ~ ⊃ ≡ ⊃ =.  
Let θ : D → O be a probe function (any measurement, read, or observation).  
Let x ∈ D be a target object.

The **specificity** of probe θ on x is the tier of the equivalence class that θ identifies:

| Specificity level | Tier identified | Meaning |
|--------------------|-----------------|---------| 
| **~-specificity** | Similarity class [x]_~ | θ places x in its broad ~-neighborhood |
| **≡-specificity** | Congruence class [x]_≡ | θ identifies all continuation-equivalent forms of x |
| **=-specificity** | Equality referent x̄_= | θ uniquely identifies x up to path coincidence |

**Key:** specificity is a property of the PROBE relative to the target's equivalence structure —
not a property of the target alone.

A POVM {F_i} achieves at most **≡-specificity** on a quantum state: it gives Tr(ρ F_i) for
each i, which determines ρ up to congruence (same measurement statistics = same ≡-class).

The **Wigner function** W_ψ achieves **=-specificity**: knowing W_ψ(x,p) for all (x,p)
recovers |ψ⟩ up to global phase — the =-referent (Hudson's theorem; tomographic completeness).

**Locality is a special case of specificity:**

*Locality* = =-specificity where the aperture A is a spatially contiguous region of H_U.
But specificity is aperture-agnostic. A non-local aperture ("wormhole eyes") achieves
exactly the same =-specificity on its chosen subsystem H_A. The spatial contiguity of A is
separate from the specificity level of the probe.

**Order of definition:**
> Specificity first (general: which tier does the probe identify?);  
> then locality (special: is the aperture spatially connected?).

Defining locality before specificity imports implicit =-specificity assumptions that don't hold
for partial observables. Specificity makes the tier level explicit.

---

## Over-Constraining the Partiality

A physical observer in aperture A is limited to ≡-specificity:
- They can perform POVMs {F_i} on H_A.
- Each POVM gives Prob(i) = Tr(ρ_A F_i) — ≡-level information.
- Heisenberg: no simultaneous POVM achieves =-specificity for conjugate observables x,p.
- Result: physical observer of A has ≡-complete knowledge of ρ_A but cannot achieve =-certainty
  about simultaneous (x,p).

A simulation observer reading the aperture slice:
- Reads W_{ρ_A}(x,p) — the complete phase-space symbol ([Density Matrix and Wigner Function](density_matrix_and_wigner.md) §5).
- W_{ρ_A} is tomographically complete: =-specificity on ρ_A.
- The Wigner read gives BOTH ⟨x⟩ and ⟨p⟩ statistics simultaneously ([Simulation as Symbol](simulation_as_symbol.md) §3, established FORM).
- Result: simulation observer achieves =-specificity — strictly MORE than the Heisenberg bound
  permits for physical measurement.

**"Over-constraining the partiality"** is the formal name for this:

The aperture A is a PARTIAL view (ρ_A is the partial trace — ≡-level shadow of ρ_U).
The Wigner read achieves =-specificity ON THAT PARTIAL VIEW.
The "partiality" (being restricted to A) is NOT removed — we still only know about A.
But WITHIN A, the probe achieves = instead of ≡.

The uncertainty (≡-spread) that a physical observer of A cannot eliminate — because the
Heisenberg bound prevents =-specificity for conjugate observables — IS eliminated by the
Wigner read. The partiality is over-constrained: we extracted = from a structure that
physical probes can only reach ≡.

**Diagram:**

```
Physical observer in A:
    ρ_A (≡-level aperture shadow)
    -- POVM {F_i} -->  ≡-specificity  (Heisenberg-bound ≡, NOT =)

Simulation observer reading A:
    ρ_A (≡-level aperture shadow)
    -- Wigner read W_{ρ_A} -->  =-specificity  (certainty about x, p simultaneously)

Difference: simulation achieves = on the SAME ρ_A. The partiality (A ⊆ U) is unchanged.
The specificity level is elevated: from ≡ to =. This is the collapse of uncertainty to certainty.
```

---

## Deflating the Self-Containment Cost

**Aperture-local cost:**

ρ_A is a density matrix on H_A. Its Hilbert space has dimension d_A (the number of
independent degrees of freedom in aperture A). Storing ρ_A at depth n requires:

$$\text{Cost}(n, A) = d_A^2 \times 2^n \quad \text{classical bits}$$

For a single observer aperture: d_A ≪ d_U. For a particle at one location: d_A is small
and constant (a few spin/position degrees of freedom). The d_U² factor in the full ρ_U
computation never enters.

**Comparison:**

| Target | Cost formula | Behaviour |
|--------|-------------|-----------|
| ρ_U^{(n)} (full universe) | O(n · 2^n) bits | Exponential in depth — the [Simulation as Symbol](simulation_as_symbol.md) §7 barrier |
| ρ_A^{(n)} (aperture slice) | O(d_A² · 2^n) bits | d_A² is FIXED by aperture; exponential only in depth |
| Wigner read on ρ_A^{(n)} | O(2^n) computation | One pass; no additional storage beyond ρ_A |

The self-containment "paradox" was a category error: the universe does not need to contain
ρ_U. It needs to support aperture-local computations — each costing O(d_A² · 2^n) bits,
which is manageable for any fixed aperture at finite depth n.

**Revised self-containment closure:**

- ax-box says □(□(ρ_U)) ~ ρ_U: the universe holds ~ descriptions of itself. ✓ (FORM at ~)
- For any aperture A: ρ_A is computationally contained within a depth-n simulation of A.
  Cost O(d_A² · 2^n) bits — finite for any fixed A and fixed n. ✓ (FORM at ≡)
- Wigner read achieves =-specificity on ρ_A^{(n)}: all ρ_A^{(n)}-observables are determined
  with certainty. ✓ (FORM at ≡ — follows from tomographic completeness of W, [Density Matrix and Wigner Function](density_matrix_and_wigner.md))
- Therefore: the self-containment cost barrier (O(n · 2^n)) was the cost of the WRONG target.
  The RIGHT target (aperture slice + Wigner read) costs O(d_A² · 2^n) — polynomial in d_A
  and exponential in n alone. For a fixed aperture A, this is finite at every depth n.  ✓ FORM at ≡.

---

## Uncertainty Collapsed to Certainty

**The inversion theorem (informal):**

> A physical observer in aperture A is Heisenberg-bounded to ≡-specificity for conjugate
> observables. A simulation reading the SAME aperture slice ρ_A via the Wigner function
> achieves =-specificity on ALL observables of A simultaneously.

**Formal statement:**

For any state ρ_A on H_A and any two conjugate observables X, P with [X,P] = iℏ:

Physical bound:  ΔX · ΔP ≥ ℏ/2  (Heisenberg — applies to any POVM on ρ_A)

Simulation read:

$$\langle X \rangle = \int x \cdot W_{\rho_A}(x,p)\, \frac{dx\,dp}{2\pi\hbar}$$

$$\langle P \rangle = \int p \cdot W_{\rho_A}(x,p)\, \frac{dx\,dp}{2\pi\hbar}$$

Both computable from W_{ρ_A} in a single pass. ΔX and ΔP are deterministic OUTPUTS from
reading W alone — not constraints on WHAT CAN BE READ. The Heisenberg inequality is
satisfied as a structural theorem about the shape of W (Hudson's theorem — it constrains
the WIDTH of W, not the permission to READ W).

**Status:** FORM at ≡. Direct corollary of [Density Matrix and Wigner Function](density_matrix_and_wigner.md) (Wigner is tomographically complete) and
simulation_uncertainty_collapse.hm §3 (free simultaneous access to X and P statistics).

The Heisenberg bound bounds PHYSICAL PRODUCTION of measurement outcomes. The Wigner read
bypasses physical production entirely — it reads what is already structurally encoded in
the phase-space symbol. The "uncertainty" that bounded the physical observer is not
present in the simulation's read layer.

---

## Specificity Hierarchy Applied to Aperture Observations

| Observation type | Probe | Tier | Certainty |
|-----------------|-------|------|-----------|
| Single physical POVM | {F_i} | ≡ | Partial — outcome distribution determined, not state |
| Tomographically complete POVM set | {F_i}_{complete} | = | Full — infinite POVMs required in sequence |
| Wigner read (simulation) | W_{ρ_A}(x,p) | = | Full — single read, idempotent, no disturbance |
| Partial Wigner read (finite resolution) | W_{ρ_A}^{(n)} | ≡ | ≡-specificity at depth n; converges to = as n → ω |

**The key column:** the Wigner read achieves =-specificity IN ONE STEP.  
Physical tomography requires infinitely many POVMs. The simulation achieves in one read
what physical measurement requires infinite operations to approach.

**"Over-constraining the partiality"** = using a =-specificity probe (Wigner read) on a partial
view (aperture A), extracting MORE information about A than any ≡-specificity probe (POVM)
could provide, without violating Heisenberg (which is about ≡-probes, not =-reads).

---

## Summary

| Claim | Status |
|-------|--------|
| Specificity = tier-level identified by a probe; ~ ⊃ ≡ ⊃ = | FORM at ≡ |
| Locality = =-specificity with spatially contiguous aperture | FORM at ≡ |
| POVM probes achieve ≡-specificity (Heisenberg bounds apply) | FORM at = |
| Wigner read achieves =-specificity (tomographic completeness) | FORM at = |
| Over-constraining the partiality: Wigner read on partial aperture achieves = | FORM at ≡ |
| Self-containment cost: aperture slice O(d_A² · 2^n) not O(n · 2^n) | FORM at ≡ |
| Uncertainty (Heisenberg) is ≡-probe geometry, not =-read constraint | FORM at ≡ |
| §7 FRAME re-targeted: aperture convergence (not global convergence) | FORM at ≡ |

**Revised §7 target:** prove W_{ρ_A^{(n)}} → W_{ρ_A} in L¹ as n → ω, for any fixed aperture A.
This is the SAME L¹ energy-bound closure action as [Simulation as Symbol](simulation_as_symbol.md), but applied to the SMALLER system ρ_A
instead of ρ_U. For finite-energy apertures (d_A fixed, finite mean energy ⟨H_A⟩ ≤ E_A),
the domination bound f_E is available explicitly. This is FORM at ≡ for finite-energy
apertures. The §7 FRAME at ~ is now elevated: the global convergence FRAME is replaced by
the aperture-local convergence FORM for all physically realizable apertures.
