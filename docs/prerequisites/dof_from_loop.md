# DoF from Loop [BRIDGE]

> **Chapter relationship:** This chapter presupposes [Grammar Fundamentals](grammar_fundamentals.md), [Grammar Type Ladder](chomsky_hierarchy.md) and [Hyper Inversion](hyper_inversion.md) (grammar fundamentals, Chomsky hierarchy, hyper-inversion). It bridges to [Degrees of Freedom](degrees_of_freedom.md) (which needs its DoF concept derived from the □-loop before it is classified). Connects: Classical grammar hierarchy → hypergrammar DoF classification.

---

## What This Chapter Establishes

`FRAME` at the start: [Degrees of Freedom](degrees_of_freedom.md) will classify positive, zero, and negative DoF, but the derivation of what DoF *is* in the □-loop context has not been made explicit. `FORM` at the end: DoF for a form x under the loop operator is the size of the similarity class □(x); the three DoF cases (positive, zero, negative) are derived from the hyperstructure; negative DoF is identified as a mensaclausal escape (a frame break).

---

## Classical DoF vs. Hypergrammar DoF

**Classical DoF:** In classical mechanics, a degree of freedom is a dimension in which a system can vary independently. A particle in 3D space has 3 DoF. A constrained particle (e.g., on a surface) has fewer.

**Hypergrammar DoF:** reinterpreted from the □-loop directly.

The similarity class □(x) produced for a given x has a **size** (cardinality, or more precisely, the number of distinct ~ classes it spans). This size is the **DoF of x under □**.

$$\text{DoF}(x) = |□(x)|_{\sim}$$

where $|□(x)|_\sim$ counts the number of distinct ~ classes represented in □(x).

---

## The Three DoF Cases

**High DoF: DoF(x) > 1**

□(x) produces a similarity class with more than one distinct continuation direction. The system has multiple possible next forms. High DoF = productive uncertainty = the system can develop in multiple ways from x.

**Zero DoF: DoF(x) = 1**

□(x) produces a similarity class that is exactly one element (a singleton). The system is determined at this step. Similarity collapses to equality: □(x) = {single form}. The step is equality-valued — a classical-algebra step embedded in the hyperalgebra. Zero DoF steps are where the hyperalgebra locally looks like classical algebra.

**Negative DoF: DoF(x) < 0 (frame break)**

The framing of negative DoF ([Degrees of Freedom](degrees_of_freedom.md)) maps to an **overconstrained state**: the constraints imposed on □(x) require a similarity class satisfying ax-sim that simultaneously fails to exist. No valid output can be produced.

But by ax-sim, □(x) ~ □ for all x in H. If the system requires □(x) to be in a region where no element is ~ □, the system is asserting something that contradicts ax-sim. By ax-sim, this is impossible within the mensaclausal structure.

**Negative DoF corresponds to a derivation exiting the mensaclausal structure** — to a frame break, a revelatory contradiction. In AGENTS.md terms: the derivation has generated a contradiction, which is a **revelatory frame**: a theorem that the modeled system cannot close. Negative DoF is not a failure of the derivation engine — it is a result: the proof that the overconstrained system cannot be embedded in H.

---

## DoF → [Degrees of Freedom](degrees_of_freedom.md) Classification

[Degrees of Freedom](degrees_of_freedom.md) classifies degrees of freedom across the full vocabulary of positive/zero/negative DoF. The derivation above establishes *why* those three cases appear:

- **Positive DoF:** hyperoperation in full ~-valued form. The system is productive.
- **Zero DoF:** singleton similarity class. Classical-algebra cross-section. The system is determined.
- **Negative DoF:** mensaclausal escape = frame break. The system is revealing non-embeddability.

[Degrees of Freedom](degrees_of_freedom.md) is now free to use this classification without importing the derivation, because the derivation is in this bridge.

---

## Summary Table

| Term | Definition established in this chapter |
|------|----------------------------------------|
| DoF(x) | Number of distinct ~ classes in □(x): the size of the hyperoperation's output |
| High DoF | DoF(x) > 1: multiple continuation directions; productive uncertainty |
| Zero DoF | DoF(x) = 1: singleton output; classical-algebra step; determined |
| Negative DoF | DoF(x) < 0: overconstrained; mensaclausal escape; revelatory frame break |

---

## Open Frames

1. **Precise DoF metric (FRAME):** The count of ~ classes in □(x) is defined informally. A precise metric (using the hyperalgebraic structure of H) is developed in [Degrees of Freedom](degrees_of_freedom.md). Closure criterion: [Degrees of Freedom](degrees_of_freedom.md).

---

## Forward Dependencies

- **[Degrees of Freedom](degrees_of_freedom.md):** Uses the three DoF cases derived here; provides full classification and vocabulary.
- **[Hyperalgebra](hyperalgebra.md):** Full algebraic characterization of DoF as a derivation-space property.

---

## Deterministic scaffold

- Script: [`dof_from_loop_scaffold.py`](./dof_from_loop_scaffold.py)
- Artifact target: `./scaffolds/dof_from_loop/`

---

## Legend

| Structural Term | Classical Cross-Reference |
|-----------------|--------------------------|
| DoF (hypergrammar) | Degrees of freedom in mechanics (Lagrange): number of independent configuration parameters. Hypergrammar DoF = number of independent continuation directions from x. |
| Zero DoF = classical cross-section | Deterministic automaton: each state has exactly one transition per input. Zero DoF step = deterministic transition embedded in the hyperalgebra. |
| Negative DoF = frame break | Overdetermined system (linear algebra): more equations than unknowns, no solution. Negative DoF = overconstrained derivation, no valid continuation within the mensaclausal structure. |
