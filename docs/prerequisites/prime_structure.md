# Prime Structure

**Status:** FRAME. The classical results below are imported, not derived; no prime derive exists in `ordinatics.hm`.  
**Chapter relationship:** This chapter presupposes Cardinals and In-Betweenness, which set up irreducibility as a property that recurs at every ordinal scale, and [Ordinatics](ordinatics.md), which defines the ordinal multiplication whose irreducibles are studied here. It is the "prime-number derive" that Cardinals and In-Betweenness opens.  
**Core claim:** a prime is an ordinal where the multiplicative loop cannot be split into two strictly smaller loops. In the finite ordinals, that irreducibility yields unique factorization. Past ω it does not, because ordinal multiplication is non-commutative.

---

## Definition

An ordinal α > 1 is **prime** if and only if α is not a product β · γ with β < α and γ < α.

The multiplication is the one in [Ordinatics](ordinatics.md), by transfinite recursion on the right factor:

- α · 0 = 0
- α · S(β) = (α · β) + α
- α · λ = sup{α · β : β < λ} for a limit λ

"Strictly smaller" is the whole content of the definition. A factorization only counts if both factors sit earlier in the derivation order than the product. This is the same "no in-between" shape as a cardinal, which admits no bijection from an earlier ordinal.

```
define prime-ordinal as FRAME:
    an ordinal alpha > 1 is a prime-ordinal
    if and only if
    there are no ordinals beta < alpha, gamma < alpha
        with beta * gamma = alpha
    close: relation(~~)
    -- ~~ closure: the definition is structurally present.
    -- FRAME at ==: no derive block in ordinatics.hm states or uses it yet.
```

---

## The Finite Layer

Restricted to the finite ordinals, the definition gives the ordinary primes 2, 3, 5, 7, 11, …

Two classical theorems hold there. Both are imported, not derived:

1. **Existence of factorization.** Every finite ordinal n > 1 is a product of primes. If n is not prime, it is a product of two smaller factors, and the argument repeats on each. It stops because there is no infinite descending chain of finite ordinals.
2. **Uniqueness of factorization** (the fundamental theorem of arithmetic). The primes in that product are determined by n, up to order. Order doesn't matter because finite multiplication is commutative.

There are infinitely many finite primes (Euclid): for any finite list of primes, their product plus one has a prime factor outside the list.

In this layer the bridge claim from Cardinals and In-Betweenness holds cleanly: primes are the atoms, and every finite ordinal is built from them in exactly one way.

---

## The Transfinite Layer

The same definition applies past ω. It classifies cleanly, but it no longer factorizes uniquely.

**Classification (Sierpiński, imported).** An ordinal α > 1 is prime exactly when it is one of:

- a finite prime;
- ω^(ω^β) for some ordinal β — this includes ω (β = 0) and ω^ω (β = 1);
- ω^β + 1 for some ordinal β ≥ 1 — for example ω + 1, ω² + 1, ω^ω + 1.

So ω, ω + 1, ω^ω, and ω² + 1 are prime. ω · 2 = ω + ω is not (factors ω and 2), and neither is ω² = ω · ω.

**Existence survives.** Every ordinal > 1 is a finite product of primes, by the same descent argument. Ordinals are well-founded, so the descent terminates.

**Uniqueness fails.** Two examples:

- ω = 2 · ω. The prime ω is also a product of the primes 2 and ω, because the right-hand ω absorbs any finite left factor (2 · ω = sup{2 · n} = ω).
- ω² = ω · ω = (ω + 1) · ω. That is two distinct prime factorizations of the same ordinal, since (ω + 1) · ω = sup{(ω + 1) · n} = sup{ω · n + 1} = ω².

The mechanism is the non-commutativity already named in [Ordinatics](ordinatics.md) ("2 · ω = ω but ω · 2 = ω + ω"). A limit on the right swallows the finite detail of the factor on its left. Unique factorization is therefore a property of the finite cross-section, where multiplication commutes, not of the ordinals as a whole. Past ω only existence survives.

---

## The Bridge, Stated Carefully

Cardinals and In-Betweenness states the analogy:

```
primes : finite ordinals :: cardinals : infinite ordinals
```

This chapter keeps it at `~~` and records where the two sides stop matching:

| | Primes | Infinite cardinals |
|---|---|---|
| Irreducible under | ordinal multiplication | bijection with an earlier ordinal |
| Witness of reducibility | β · γ = α with β, γ < α | a bijection from some β < κ onto κ |
| Atoms rebuild the domain? | yes, by products (uniquely only when finite) | no; cardinal multiplication is trivial for infinite cardinals, κ · λ = max(κ, λ) |

The shared structure is "no reduction to strictly earlier material." The operations doing the reducing are different. The analogy is therefore a similarity of shape (`~~`), not an identity (`==`). Anything built on it should cite it at that grade.

---

## Open Frames

1. **Prime derive in ordinatics.hm** (FRAME): write `prime-ordinal` as a derive block, then derive existence of factorization from well-foundedness. Closure criterion: the derive checks without importing the fundamental theorem of arithmetic.
2. **Finite uniqueness from □** (FRAME): derive the fundamental theorem of arithmetic inside ordinatics rather than importing it. This needs commutativity of finite ordinatic multiplication as a stated lemma first.
3. **Transfinite classification from □** (FRAME): derive the classification above rather than importing it. It needs the transfinite arithmetic that [Hyperordinality](hyperordinality.md) is meant to supply (Open Frame 3 of [Ordinatics](ordinatics.md)).
4. **Canonical transfinite factorization** (FRAME, left open): whether fixing an ordering convention on factors recovers a unique factorization past ω is not addressed here.
5. **Power-set extension** (FRONTIER, carried from Cardinals and In-Betweenness): not required by anything in this chapter.

---

## Legend

| Structural Term | Classical Cross-Reference |
|-----------------|--------------------------|
| Prime ordinal | Sierpiński, *Cardinal and Ordinal Numbers* (1958): an ordinal > 1 that is not a product of two smaller ordinals. |
| Fundamental theorem of arithmetic | Unique factorization of finite ordinals > 1 into primes (Euclid, Gauss). |
| Infinitude of primes | Euclid, *Elements* IX.20. |
| Cardinal multiplication | For infinite cardinals under choice, κ · λ = max(κ, λ). |
