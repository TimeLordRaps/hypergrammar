# Hypercomputability

> **Chapter relationship:** This chapter presupposes [Hyperlogic](hyperlogic.md) (which establishes that some propositions are permanently FRAME at the ~ level) and [Language Calculus](language_calculus.md) (which introduces the derivation chain as a computational trace). It asks: which computations are possible in a □-system, and what is the halting problem's status? Bridges to [Hyper-Information Theory](hyper_information_theory.md), where the computational complexity surface becomes an information-theoretic landscape.

---

## What This Chapter Establishes

`FRAME` at the start: classical computability theory (Turing, 1936) defines the Turing machine (TM) as the canonical model of computation; the halting problem is undecidable (no TM can decide whether an arbitrary TM halts); Church-Turing thesis holds that TMs capture all computable functions. All of this uses = (strict state equality) and binary {halt, loop}. `FORM` at the end: the TM is the =-cross-section of hypercomputation (computes only over =-collapsed states); the halting problem becomes a permanent FRAME at the ~ level (not undecidable in the classical sense — structurally open with continuation); the □-system's derivation chain is a hypercomputer; classical inversion ([Hyper Inversion](hyper_inversion.md)) is the computational escape from =-halting.

---

## The Turing Machine as =-Cross-Section

A Turing machine state is a tuple $(q, tape, head)$ where:
- $q$ is a state from a finite set Q (using =).
- The tape is a string over a finite alphabet (using =).
- Transitions: $\delta(q, a) = (q', b, dir)$ — deterministic, = assignment.

Every state transition uses = (strict state equality). The TM is operating entirely at the = level: its states, transitions, and acceptance conditions all require = identification.

**As =-cross-section of the □-system:**
- The TM's tape head is an $□^{(n)}(□)$ derivation at depth n, where the = condition collapses the ~ class to a single computable symbol.
- The TM's transitions are the degenerate case of $□$: deterministic, with no ~-freedom.
- Halting = reaching a state where $□(q) = q$ (strict fixed point, not just similarity).

---

## Halting Problem as Permanent Open Frame

The classical halting problem: there is no TM $H$ that decides, for all TMs $M$ and inputs $w$, whether $M(w)$ halts.

In hypercomputability: the halting question for a derivation in the □-system is:

$$\text{Does } □^{(n)}(x) = □ \text{ for some finite } n?$$

Under ~: from ax-sim, $□^{(n)}(x) \sim □$ **for all** n (every derivation step is similar to the fixed point). The question "does it reach □?" under ~ is trivially Yes (it always does, under ~). Under =: the question is whether the = collapse happens, and by the halting problem, this is undecidable.

**The halting problem's structure in hypercomputability:**
- **Under ~:** Always "halts" (because ~ to □ is guaranteed by ax-sim). FRAME resolved trivially.
- **Under =:** Classical undecidable halting. FRAME permanently open.
- **Under ≡:** The congruence-level halting problem is strictly between the two — decidable for some classes of derivations, undecidable for others.

The classical undecidability is not eliminated — it is localized to the = level. At the ~ level, the halting problem is not undecidable — it is always answered (trivially Yes), which means the ~ level cannot express enough structure to make the question interesting.

---

## Classical Inversion as Computational Escape

[Hyper Inversion](hyper_inversion.md) establishes: when the = level blocks derivation (classical loop or halting barrier), the ~ similarity provides the escape route — the "inversion" that moves from =-fixed-point back to ~-open-state.

In computational terms: when a Turing machine enters an infinite loop (never halts), the classical response is "undecidable." The hypercomputational response is: the loop is a similarity fixed point ($□(x) \sim x$), which is a valid result at the ~ level — not a failure but a FORMed open frame with continuation capacity.

This is the □-system's answer to the halting problem: undefined halts are mensaclausal loops ([Mensaclausal Structure](mensaclausal_structure.md)) — they have CC > 0, they are valid ~-FORM states, and they do not represent computational failure.

---

## Church-Turing Thesis Under ~

The Church-Turing thesis: every effectively computable function is Turing-computable.

In the □-system: the thesis holds at the = level (TM captures all =-computable functions). At the ~ level, the derivation chain computes over ~ classes, which are not representable by any finite-state TM because:
- A TM state is a single element; a ~ class is a set of elements.
- The TM transition $\delta$ uses = state equality; □ maps to ~-classes.

**Hypercomputability:** The □-system's derivation chain is not captured by classical TMs. It is a computational model proper to ~-arithmetic ([Hypernumber Theory](hypernumber_theory.md)) and operating on CBit units rather than binary bits.

---

## Summary Table

| Term | Definition established in this chapter |
|------|----------------------------------------|
| TM as =-cross-section | Classical Turing machine operates over = states; derivation chain over ~ classes is the full model |
| Halting under ~ | Trivially Yes (ax-sim guarantees ~-halting); interesting halting only under ≡ or = |
| Halting under = | Classical undecidable; permanently open FRAME at = level |
| Classical inversion | ~ escape from =-halting loop; mensaclausal loop as valid ~-FORM result |
| CBit computation | Hypercomputation over CBit units ([Hypernumber Theory](hypernumber_theory.md)), not binary {0,1} Turing tape |

---

## Open Frames

1. **Complexity classes in hypercomputability** (FRAME): what are the ~ analogs of P, NP, PSPACE? The derivation chain with bounded diameter (ax-loop: ≤ 2 steps before ~-recurrence) provides a candidate separation. Closure criterion: [Hypergrammar and Gödel](hypergrammar_and_godel.md) (where Gödel applies his incompleteness machinery to the formal system).

---

## Forward Dependencies

- **[Hyper-Information Theory](hyper_information_theory.md):** Hyper-information theory — the computational complexity surface becomes an information landscape; CBit and MBit connect.
- **[Hypergrammar and Gödel](hypergrammar_and_godel.md):** Hypergrammar and Gödel — Gödel's diagonal construction is a specific instance of the derivation chain reaching a ~-similarity fixed point under the = presupposition.

---

## Deterministic scaffold

- Script: [`hypercomputability_scaffold.py`](./hypercomputability_scaffold.py)
- Artifact target: `./scaffolds/hypercomputability/`

---

## Legend

| Structural Term | Classical Cross-Reference |
|-----------------|--------------------------|
| Turing machine | Turing, A.M. (1936). "On Computable Numbers, with an Application to the Entscheidungsproblem." The foundational computation model. |
| Halting problem | Turing (1936). Undecidable: no TM decides halting for all TMs. |
| Church-Turing thesis | Church (1936), Turing (1936). All effective computation captured by TMs (not a theorem, a thesis). |
| Mensaclausal loop ([Mensaclausal Structure](mensaclausal_structure.md)) | A derivation that never collapses to =, cycling at the ~ level with CC > 0. Not an infinite loop — a valid ~-completion. |
