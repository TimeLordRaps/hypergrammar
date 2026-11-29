# Form Calculus

**Status:** FORM at ~~ for the structural argument; FRAME at == for the formal derivation
**Date:** 2026-04-13

---

## The Claim

Form calculus is calculus. Not a metaphor for calculus. Not calculus-adjacent. Calculus itself — but extended from ordinatics rather than from arithmetic. Classical arithmetic calculus is a special case: a finite-ordinal projection of form calculus in which ordinal_wrap is never invoked.

The structural argument, stated once:

    arithmetic calculus : ℕ (Naturals) :: form calculus : ordinatics

Where arithmetic calculus is built on limits over Naturals, form calculus is built on limits over ordinals — and crucially, ordinal limits wrap. The wrap is not an extension of arithmetic calculus. It is the ground from which arithmetic calculus is derived by constraining ordinal_wrap to the identity (never firing).

---

## What Form Calculus Is (Plain Statement)

Classical calculus asks: how does a quantity change as another quantity approaches a limit?

Form calculus asks: how does a form change as its derivation depth approaches ordinal_limit?

The derivative in arithmetic calculus measures rate of change of a real-valued function. The derivative in form calculus measures rate of change of a □-derived form as the ranging variable quant approaches ordinal_limit.

The key structural difference: in arithmetic calculus, the limit is a destination never reached. In form calculus, the limit wraps — ordinal_wrap(ordinal_limit) returns to the finite representative. The derivative at ordinal_limit is therefore defined: it is the form that the wrap produces.

---

## The Self-Closing Property

The user stated: "form calculus is the language calculus of the form of calculus in a self-closing way."

Unpack this:

1. Language Calculus (Λ) operates on expression capacity — it measures how Meaning (M) changes as Language (Λ) increases.

2. Form calculus operates on forms — it measures how a form changes as derivation depth increases.

3. "The language calculus of the form of calculus" means: applying the Language Calculus to the calculus itself, treating the calculus as a form. This form has a calculus. That calculus is form calculus.

4. "In a self-closing way" invokes ax-box (returns-by-similarity): applying form calculus to form calculus returns to the form of form calculus (similarity class, not identical reproduction). The calculus is present to its own forming. This is the Form definition: form-present-to-its-own-forming.

Therefore:

    form calculus == for(m) applied to calculus == calculus present to its own forming

This is not circular. It is the definition of FORM: the closed form of the derivation process itself. Arithmetic calculus is NOT self-closing in this sense — it has limits that are never reached (it cannot close on its own boundary). Form calculus closes because ordinal_wrap closes.

---

## Ordinatics Contains the Forms That Allow Arithmetic Calculus

The classical real limit:

    lim(quant → infinity) f(quant) = L

is stated as: for every small_bound > 0, there exists a quanta_0 such that for all quant > quanta_0, |f(quant) - L| < small_bound.

This is a statement about Naturals. It never reaches infinity. The infinity is a direction, not a value.

In form calculus, the same statement is:

    ordinal_wrap(f(ordinal_limit)) == L

The infinity IS a value (ordinal_limit). The wrap returns it to a finite representative. The small_bound quantifier structure is replaced by the ordinal_wrap act. This is not a notational difference — it is a structural change in what "limit" means.

The arithmetc calculus limit is recovered as the special case where ordinal_wrap acts as identity and the sequence f(quant) converges in the classical sense. When it does not converge classically — divergent series — form calculus still produces a value via ordinal_wrap. The Ramanujan result (ordinal_wrap of 1+2+3+... == -1/12) is the canonical example: undefined in arithmetic calculus, defined in form calculus.

**Containment claim (FORM at ~~):**

    arithmetic calculus ~~ form calculus restricted to convergent sequences

This is not ==. Arithmetic calculus does not have ordinal wrap. Form calculus restricted to convergent sequences has ordinal_wrap but it fires only at the identity. The two systems share continuation capacity (same derivatives, same integrals, same results for convergent cases) but are structurally non-identical.

**Strict ordering (FORM at ~~ for the argument):**

    arithmetic calculus subset form calculus

"Subset" here is the operations.hm definition: every form that arithmetic calculus can derive, form calculus can also derive. The converse does not hold: form calculus derives values for divergent forms that arithmetic calculus cannot.

---

## The Derivative in Form Calculus

Let f be a form-valued function of a ranging variable quant.

Arithmetic derivative:

    f'(quant) = lim(Δquant → 0) [f(quant + Δquant) - f(quant)] / Δquant

Form calculus derivative — the same expression, but with:
- quant ranging over ordinals (not just Naturals)
- Δquant an ordinal delta (which may be a limit ordinal itself)
- the division `/ Δquant` interpreted as ordinal division (which is non-commutative: a/b != b/a in general)
- the limit evaluated via ordinal_wrap when quant reaches ordinal_limit

The Language Calculus derivative dM/dΛ is an instance of the form calculus derivative where M is the Meaning form and the ranging variable is Λ (Language). This is non-coincidental — Language Calculus is form calculus applied to the form of expression.

**FRAME**: the formal definition of ordinal division as a □-derived operation is not yet in ordinatics.hm. The form calculus derivative at limit ordinals is ~~ motivated but not == closed until: (1) ordinal division is derived in ordinatics.hm, (2) the wrap semantics of the limit are formalized.

---

## The Integral in Form Calculus

Classical integral: accumulation of infinitesimal contributions across a range.

Form calculus integral: accumulation of □-steps across an ordinal range, where:
- the "infinitesimal" is the smallest non-zero ordinal step (which, in ordinatics, is the successor of a finite ordinal — not a real epsilon)
- the accumulation wraps when it reaches ordinal_limit
- the wrapped result is the form calculus integral value

The classical integral of 1/(1-x) over [0,1] diverges. The form calculus integral wraps via ordinal_wrap and returns a finite form. This is how form calculus handles what arithmetic calculus calls "improper integrals."

**FRAME**: the form calculus integral is not yet formally derived. FRONTIER pending ordinal division closure.

---

## Status Summary

| Claim | Status |
|-------|--------|
| Form calculus is calculus extended from ordinatics | FORM at ~~ |
| Arithmetic calculus ~~ form calculus restricted to convergent sequences | FORM at ~~ |
| arithmetic calculus subset form calculus | FORM at ~~ |
| Form calculus is self-closing (present to its own forming) | FORM at ~~ |
| Form calculus derivative formal definition | FRAME — FRONTIER pending ordinal division |
| Form calculus integral formal definition | FRAME — FRONTIER pending ordinal division |
| ordinal_wrap(1+2+3+...) == -1/12 within form calculus | FRAME — FRONTIER pending full ordinatics.hm closure |
