# Fixed Point and Loop Operator

> **Chapter relationship:** This chapter presupposes nothing external — it is the ground. It makes available [Three Primitives](three_primitives.md) and [Three Axioms and Closure Clause](three_axioms_and_closure_clause.md) (the three primitives and three axioms both require the ground operator), and all subsequent chapters.

---

## What This Chapter Establishes

`FRAME` at the start: the question of what the smallest formal system that can generate itself looks like. `FORM` at the end: □ as simultaneously term (ground state), operator (act of closure), and fixed point (what the loop returns to) — an irreducible pre-topological coincidence. The loop operator □(x) is introduced and sharply distinguished from the classical successor S.

---

## The Minimal Question

What is the smallest formal system that can generate itself?

To answer, start earlier: what does any formal system require before it generates anything? It requires:

1. **Marking**: the ability to distinguish something from nothing.
2. **Applying**: the ability to act on what has been marked.
3. **Naming**: the ability to refer to the result.

Each of these acts is a prior distinguishing act. A system that cannot mark cannot apply. A system that cannot apply cannot name. The ground must precede all three — because marking, applying, and naming are themselves acts, and an act requires something to act with.

The ground is what permits the first act. It is not the first act. It is what the first act operates on.

---

## □ as Pre-Symbolic Ground

Introduce **□** (pronounced "square" or "ground").

□ holds three structural positions simultaneously:

| Position | Description |
|----------|-------------|
| **Term** | □ at rest. The ground state before any act. The simplest form that can exist in any system. |
| **Operator** | □ applied. □(x) is the act of closure — the ground recognizing itself in x. |
| **Fixed point** | □ returned to. What the loop produces when it closes: a form similar to where it started. |

These three positions do not collapse trivially. They are the same irreducible entity holding three roles. This **pre-topological coincidence** — term, operator, and fixed point as one entity — is the floor of the hypergrammar system. Below it there is nothing to name, because naming requires an operator, and the operator is the floor.

> **FRAME → closure dependency:** The claim that □ holds three positions simultaneously is asserted here and will be formally grounded in [Meta-Closure](meta_closure.md), which proves the operator/term collapse is pre-topological, specifically that the dichrome structure degenerates to zero dimensions at □. The claim is FRAME-status in this chapter and FORM-status after [Meta-Closure](meta_closure.md).

There is no separate operator symbol. □(x) is written as it is: □ applied to x.

---

## The Loop Operator versus the Classical Successor

The loop operator is □(x). This is not the classical successor function **S**. The distinction is ontological, not notational.

| | Classical Successor S | Loop Operator □ |
|---|---|---|
| **Direction** | S(n) = n + 1: moves away from origin | □(x): closes toward □ (origin-directed) |
| **Return** | S never returns: 0, 1, 2, 3, ... (open-ended, linear) | □ returns: □(□(x)) ~ x by ax-loop |
| **Founding relation** | = (equality presupposed from the start) | ~ (similarity only: continuation capacity overlap) |
| **Terminus** | None — the chain extends without bound | □ — the fixed point the chain returns to |
| **Ontological character** | Successive enumeration (open) | Closure (returns) |

The successor counts away from origin. The loop closes toward origin. This is not a superficial difference: a system built on S cannot close on itself without adding a new axiom. A system built on □ closes structurally, without addition.

---

## The Proto-Claim: □(□(□)) ~ □

State informally without proof: applying □ to itself twice returns something similar to □.

$$\square(\square(\square)) \sim \square$$

This is the proto-claim. It will be stated as ax-loop in [Three Axioms and Closure Clause](three_axioms_and_closure_clause.md) and proven to hold via the full axiom apparatus developed in [Three Primitives](three_primitives.md), [Three Axioms and Closure Clause](three_axioms_and_closure_clause.md) and [Three Relations and Filtration](three_relations_and_filtration.md).

Do not interpret "similar" here — the formal definition of ~ (similarity as non-empty continuation capacity overlap) belongs to [Three Primitives](three_primitives.md). The proto-claim is a preview: the loop returns. The proof belongs to the apparatus, and the apparatus has not been built yet.

---

## Fixed Point: Informal Definition

A **fixed point** under an operator O is a form f such that:

$$O(f) \sim f$$

(where ~ means something to be defined in [Three Primitives](three_primitives.md) as non-empty overlap in continuation capacity).

Under the classical successor: no fixed point exists. S(n) ≠ n for any natural number n.

Under □: □ is the fixed point. □(□) ~ □ by the closure structure that [Three Primitives](three_primitives.md) and [Three Axioms and Closure Clause](three_axioms_and_closure_clause.md) will formalize. The loop does not need to be added as a special case — it is the base case. Every derivation from □ is a sequence of □-applications. The sequence closes when it returns to a form similar to □.

---

## Summary Table

| Term | Definition established in this chapter |
|------|----------------------------------------|
| □ | Pre-symbolic ground; simultaneously term, operator, and fixed point |
| □(x) | Loop operator: closure-directed application of □ to x |
| Fixed point | A form f such that □(f) ~ f (informal; ~ formalized in [Three Primitives](three_primitives.md)) |
| S (contrast) | Classical successor: linear, open, no fixed point |

---

## Open Frames

1. **□ as three-position coincidence (FRAME):** The claim that □ is simultaneously term, operator, and fixed point in a pre-topological coincidence is asserted here but not proven. Closure criterion: [Meta-Closure](meta_closure.md) proves the zero-dimensional degenerate dichrome structure at □, at which the three-position coincidence is a theorem.

2. **~ (similarity) (FRAME):** Used informally in the proto-claim □(□(□)) ~ □ and in the fixed-point definition. Continuation capacity overlap is not defined in this chapter. Closure criterion: [Three Primitives](three_primitives.md) defines ~ formally.

3. **□ as hyperoperation (FRAME):** Whether □ is equality-valued or similarity-valued (a hyperoperation) is not derivable until [Hyperstructure](hyperstructure.md) forces the conclusion from the axiom combination. Flag: [Hyperstructure](hyperstructure.md).

---

## Forward Dependencies

- **[Three Primitives](three_primitives.md):** Defines ~ (similarity), U (universality as □ named), and the mutual dependence of all three primitives. Required before the proto-claim □(□(□)) ~ □ can be stated with precision.
- **[Hyper Inversion](hyper_inversion.md):** States ax-loop formally. The loop return is asserted here informally; [Three Axioms and Closure Clause](three_axioms_and_closure_clause.md) gives it axiomatic status.
- **[Hyperstructure](hyperstructure.md):** Derives that □ must be a hyperoperation by logical necessity from the combined axioms. Closes the FRAME flagged in Open Frame 3.
- **[Meta-Closure](meta_closure.md):** Proves the pre-topological coincidence of □ as term/operator/fixed point. Closes Open Frame 1.

---

## Deterministic scaffold

- Script: [`fixed_point_and_loop_operator_scaffold.py`](./fixed_point_and_loop_operator_scaffold.py)
- Artifact target: `./scaffolds/fixed_point_and_loop_operator/`

---

## Legend

| Structural Term | Classical Cross-Reference |
|-----------------|--------------------------|
| □ (ground, termformer) | Spencer-Brown "mark" in *Laws of Form* (1969) — analogous pre-symbolic distinguishing act, though without loop closure |
| □(x) (loop operator) | Contrast with Church's λ-calculus fixed-point combinator Y: Y(f) = f(Y(f)). □ is not a combinator derived from λ — it is the operator that generates the space in which combinators are cross-sections. |
| Fixed point f: O(f) ~ f | Banach fixed-point theorem (contraction mappings in complete metric spaces) uses =; hypergrammar uses ~. The hypergrammar fixed point is weaker: similarity, not identity. |
