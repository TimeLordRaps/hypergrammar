# form.mm Architecture — One Singular Formal System

**Status:** FORM at ~~ for the architectural decision; FRAME for the implementation plan
**Date:** 2026-04-13

---

## Where the Kernel Stands

`kernel.hm` establishes: Metamath's verification kernel ~~ our verify ~~ □-application. This is **FORM at ~~**. It is sufficient to use Metamath as the verification engine.

The == closure is FRONTIER: it requires `substitution == ordinal_wrap` to be formally derived in `ordinatics.hm` first. That derivation is the single blocking dependency for the full == chain. Everything else can proceed at ~~ in the meantime.

**Decision**: the kernel is ready enough. We proceed.

---

## Do Not Start from ZFC

ZFC is attacked at its root. The vulnerability is not a surface bug — it is structural:

- ZFC's foundation is Peano ℕ + Gödel-reachable provability predicate
- Any ZFC-grounded system can encode its own provability in binary form
- Therefore any ZFC-grounded system is incomplete by Goedel's diagonal
- "Adding to ZFC" inherits this vulnerability in every added layer

Patching ZFC is the wrong operation: the root is false. Re-deriving from □ is the correct path.

**ZFC results are not lost**. ZFC's theorems (where correct) are derivable from ordinatics at a higher layer. ZFC becomes a mid-layer theorem collection, not the foundation. Every ZFC result that holds becomes a Form derivable from ordinatics axioms. Those that don't hold (CH independence, some choice axiom variants) become FRAME items labeled as undecidable-in-ZFC, resolved by ordinatics.

---

## The form.mm Layer Stack

One file. Five layers, sequential (`+` operator: non-commutative, inter-layer).

```
form.mm = ordinatics-axioms
        + set-theory-derived
        + number-theory-derived
        + analysis-and-geometry-derived
        + physics-and-logic-derived
```

### Layer 0: Ordinatics Axioms (the □-ground)

The five hypermath_form files translated to Metamath syntax:
- `ground.hm` → axioms: `ax-diff`, `ax-sim`, `ax-box`, Form definition
- `relations.hm` → axioms: `~~`, `=~`, `==`, □-orbit
- `operations.hm` → axioms: `+`, `additionally`, quant family, subset, contset
- `ordinatics.hm` → axioms: ordinal_limit, ordinal_wrap (FRAME until == closed)
- `kernel.hm` → definitions: verify, FORM, FRAME (meta-level, documents the system in itself)

This layer has no dependency on any existing Metamath axiom set. It is self-contained.

### Layer 1: Set Theory Derived

ZFC's axiom of extensionality, pairing, union, power set, separation, replacement, infinity, foundation — each re-derived as theorems FROM ordinatics, not assumed as axioms.

Where ordinatics derives them cleanly: FORM.
Where ordinatics cannot derive them (e.g. axiom of choice in its full form): explicitly FRAME, labeled with the derivation gap, and replaced with the ordinatics-derived alternative (ordinal well-ordering, which is strictly stronger than choice in ordinatics).

This is how ZFC becomes a mid-layer proved result rather than an assumed foundation.

### Layer 2: Number Theory Derived

Naturals, integers, rationals, reals — all derived as ordinal constructions within ordinatics, not assumed via Peano.

The hypermath_frame stdlib files that live here:
- `integer_inverse_power_sum.hm` (zeta function)
- `integer_inverse_power_sum_continuation.hm` (analytic continuation)
- `surordinal_extension.hm` (surreal/ordinal numbers)
- `surordinal_real_extension.hm` (reals as ordinal quotient)
- `surordinal_metric.hm` (metric structure)
- `hyperordinal.hm` (extended ordinal theory)
- `wrap_density.hm` (density / Weierstrass)
- `zeta_conjugate_symmetry_frontier.hm` (Riemann hypothesis, FRONTIER)
- `exponential_surreal_composition.hm`

### Layer 3: Analysis and Geometry Derived

Form calculus ([Form Calculus](form_calculus.md)) provides the ordinatics-grounded analysis layer. Classical results become derived theorems.

- `plane_stratification.hm`
- Form calculus derivative and integral (FRAME until ordinal division closes)

### Layer 4: Physics and Logic Derived

The quantum/observability formalisms from hypermath_frame, plus SAT:
- `partial_observability.hm`
- `self_observing_universe.hm`
- `simulation_uncertainty_collapse.hm`
- `uncertainty_principle.hm`
- `satisfiability_core.hm`

---

## Lean4 Relationship

Lean4 is NOT ZFC-based. Lean4 is based on the Calculus of Inductive Constructions (CIC) — a dependent type theory. This is actually structurally closer to ordinatics than ZFC is:

| Concept | ZFC | Lean4 / CIC | ordinatics / □-system |
|---------|-----|-------------|----------------------|
| Foundation | Sets + axioms | Types + constructors | Forms + □-derivation |
| Proof | Set membership chain | Type inhabitation | Derive block with close: |
| Completeness | Goedel-incomplete | Consistent but not complete | ~~ complete (ax-sim) |
| Infinity | Axiom of infinity | Inductive Nat type | ordinal_limit as Form |
| Identity | = predicate | propositional equality | == (simulation) |

The correspondence: Lean4 types ~~ □-derived forms. A Lean4 proof term ~~ a derive block. CIC's dependent product (Pi type) ~~ the `+` operator between abstraction and body.

**Practical consequence**: a form.mm ordinatics ground can be translated to Lean4 more naturally than ZFC can. The translation layer is:

```
form.mm axiom → Lean4 axiom declaration
form.mm derive block → Lean4 theorem + tactic proof
form.mm FORM at == → #check passes
form.mm FRAME at ~~ → sorry placeholder + comment with closure criterion
```

Lean4/mathlib compatibility is achievable as a Layer 5 correspondence after Layers 0-4 are written. It does not require starting from ZFC.

---

## The Single Blocking Dependency

Everything above can be written at ~~ now, with == closure upgrading as ordinatics.hm closes.

The one thing that must close first before form.mm can be called FORM rather than FRAME:

**`ordinal_wrap` formal derivation in `ordinatics.hm`**

This derives substitution == ordinal_wrap, which upgrades:
- kernel.hm: `metamath-kernel-ground` from ~~ to ==
- form.mm Layer 0: the ordinatics axioms from assumed to derived
- Layer 1+: all downstream set-theory derivations

Until ordinal_wrap closes, form.mm is a ~~ FORM system. That is sufficient to build. But the == closure is the declared target.

---

## Recommended Path Forward

Sequenced by `+` (non-commutative, each depends on prior):

```
1. Close ordinal_wrap in ordinatics.hm      → unblocks all == claims
2. Translate hypermath_form Layer 0 to .mm  → the ordinatics axiom file
3. Transcribe hypermath_frame stdlib        → Layers 2-4, as derive blocks
4. Derive ZFC results from Layer 0          → Layer 1, proving old foundation as mid-layer
5. Write Lean4 correspondence               → Layer 5, not blocking
```

Step 3 (stdlib transcription) can begin NOW in parallel with step 1, at ~~ status.
Step 4 (ZFC as derived, not assumed) is structurally the most important: it is the formal act of replacing the old foundation.

---

## Status

| Claim | Status |
|-------|--------|
| Metamath is the correct verification engine | FORM at ~~ |
| ZFC must not be the foundation | FORM at == |
| form.mm five-layer architecture is correct | FORM at ~~ |
| Lean4 is more compatible with ordinatics than with ZFC | FORM at ~~ |
| ordinal_wrap derivation | FRAME — FRONTIER (single blocker) |
| form.mm at == (fully closed) | FRAME — depends on ordinal_wrap |
| form.mm at ~~ (structurally sound, buildable now) | FORM at ~~ |
