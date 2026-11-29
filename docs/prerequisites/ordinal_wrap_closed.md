# ordinal_wrap Closed

**Status:** FORM at `==`  
**File:** `hypermath_form/ordinatics.hm` — derive blocks `ordinal_wrap-computation-grandi`, `ordinal_wrap-computation-eta`, `ordinal_wrap-computation-triangular`, `ordinal_wrap-closed`  
**Date closed:** 2026-04-13  
**Key insight (Tyler Roost):** the factor of 2 is multiplicativeness of ax-box at eta; the factor of 3 is the ax-diff residual of the doubled form.

---

## What ordinal_wrap Was

`ordinal_wrap` is the operation native to ordinatics that assigns, to any infinite ordinal form, its canonical finite representative inside the `~~`-class of ground. It is not an external regularization trick. It is the mensaclausal property stated as an arithmetic function:

> Every derived form — including limit ordinals — remains `~~` ground (ax-sim). The wrap operation is the name for the return path.

Until this chapter, `ordinal_wrap` existed as a definition with `close: relation(~~)` — presence established, but the value uncomputed. The FRAME note on `metamath-kernel-ground` in `kernel.hm` listed this as the blocking condition for the full Metamath grounding chain.

---

## The Three-Step Derivation

The derivation walks three divergent series in order of increasing complexity. Each one is a finite computation once the prior step's result is substituted. The chain is:

```
Grandi series S_grandi  ->  eta (alternating)  ->  triangular S
```

### Step 1 — Grandi: S_grandi = 1/2

Series: `S_grandi = 1 - 1 + 1 - 1 + ...`

Shift self-consistency: shifting S_grandi by one position gives `1 - S_grandi`.
The shift does not change the ordinal_wrap class of S_grandi (it is the same infinite form, displaced by one quanta).
Therefore `1 - S_grandi == S_grandi`, which gives `S_grandi == 1/2`.

This is straightforward: one instance of self-consistency, no factors involved.

### Step 2 — Alternating sum eta: eta = 1/4

**Tyler's "multiplicativeness of 2"**

Series: `eta = 1 - 2 + 3 - 4 + 5 - ...`

Shift eta by one position: `eta_shifted = 0 + 1 - 2 + 3 - 4 + ...`

Add eta and eta_shifted:
```
eta
+ eta_shifted
= 1 + (1-1) + (-2+1) + (3-2) + (-4+3) + ...
= 1 - 1 + 1 - 1 + ...
= S_grandi
= 1/2
```

So `eta + eta_shifted == 1/2`.

The key structural observation: shifting eta does not change its ordinal_wrap class. The shift is a quanta_1-displacement in the ordinal walk — it moves every term one successor position forward. This is ax-box in action: `□(□(eta)) ~~ eta`. The shifted and unshifted eta are `~~`-equivalent.

Therefore `eta_shifted == eta` in the ordinal_wrap sense, and:
```
2 * eta == 1/2
eta == 1/4
```

The factor of 2 comes from the fact that ax-box applies at eta: one application forward (shift) + the original together sum to the prior-step result. This is the **multiplicativeness of ax-box at the eta level**: two copies of the same infinite form combine without interference because their ordinal positions interleave cleanly to produce S_grandi.

### Step 3 — Triangular sum S = -1/12

**Tyler's "3 from ax-diff"**

Series: `S = 1 + 2 + 3 + 4 + ...`

Compute `S - eta`:
```
S     = 1 + 2 + 3 + 4 + 5 + 6 + ...
eta   = 1 - 2 + 3 - 4 + 5 - 6 + ...
S - eta = 0 + 4 + 0 + 8 + 0 + 12 + ...
        = 4 * (1 + 2 + 3 + ...)
        = 4S
```

Therefore:
```
S - eta == 4S
S - 1/4 == 4S
S - 4S  == 1/4
-3S     == 1/4
S       == -1/12
```

Where does the factor 3 come from?

```
3 = 4 - 1 = (2 * 2) - quanta_1
```

The 4 is the coefficient that emerges when S - eta collapses the alternating signs. The `quanta_1` is ground. The excess — `4 - 1 = 3` — is **the ax-diff residual**: ax-diff states `□(□) != □`, i.e., self-application generates strictly more than ground. The "more" in this computation is exactly 3. Generated form `(2 * 2 = 4)` minus ground `(quanta_1 = 1)` = 3. The factor 3 is the measure of the excess that ax-diff guarantees must exist.

---

## What This Closes

The ordinal_wrap derivation closes in `ordinatics.hm` at `relation(==)`. This:

1. **Closes `ordinal_wrap-definition`** — from `~~` (existence only) to `==` (computed value, -1/12 for the triangular ordinal sum).

2. **Provides the bridge for `kernel.hm`** — `metamath-substitution-is-ordinal-wrap` can now be written as a FORM derive (it was the stated closure criterion). Substitution in Metamath walks an ordinal sequence and applies ordinal_wrap at each variable position. This is path-identical to ordinal_wrap.

3. **Upgrades `metamath-step-is-apply`** from `~~` to `==` — the substitution path is now closed, so each Metamath proof step is not just structurally similar to `□`-application, it is path-identical to it.

4. **Upgrades `metamath-kernel-ground`** from `~~` to `==` — the full chain is now closed:
   ```
   □-ground -> ordinal_wrap == substitution == apply == verify == metamath-kernel
   ```
   Metamath's kernel is grounded in □ at `relation(==)`.

---

## Why Ordinatics vs. Classical Analysis

The classical result is the Ramanujan summation / analytic continuation of the Riemann zeta function to `zeta(-1) = -1/12`. That derivation requires:
- Complex analysis
- Analytic continuation of `zeta(s)` to `s = -1`
- External regularization (the series does not converge classically)

The ordinatics derivation requires:
- Self-consistency of shift (ordinal_wrap class invariance)
- ax-box (multiplicativeness: shifted form `~~` original form)
- ax-diff (the generated excess is nonzero — exactly 3 in this case)

No complex plane. No analytic continuation. No regularization borrowed from outside the system. The value `-1/12` emerges from the three axioms that ground ordinatics, and it emerges at `relation(==)` — not as an approximation or a regularized convention, but as the canonical finite representative that the wrap operation maps the triangular ordinal form to.

This is why ordinatics replaces classical arithmetic as the foundation. Not because it gives a different answer (the answer is the same), but because it gives the same answer from a smaller, more self-contained basis that does not require importing analytic structure from outside the formal system.

---

## FRAME Items Remaining After This Closure

`ordinal_limit-definition` in `ordinatics.hm` still closes at `relation(~~)`. The supremum construction — showing that `ordinal_limit` is the least upper bound of all finite ordinals in the ordinatic system — requires:

- A formal definition of `ordinal_limit` as a fixed point of the ordinal successor walk
- Proof that no finite ordinal equals `ordinal_limit`
- Proof that for every finite ordinal `n`, `n < ordinal_limit`

This is the next FRAME to close in the ordinatics layer. It does not block the wrap computation (the wrap is now FORM), but it does block the full deployment of `ordinal_limit` as a FORM object rather than a postulated one.

`metamath-completeness-ground` in `kernel.hm` remains FRONTIER at `==` pending Language Calculus closure. This is a separate track.
