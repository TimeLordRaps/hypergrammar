# Three Primitives

> **Chapter relationship:** This chapter presupposes [Fixed Point and Loop Operator](fixed_point_and_loop_operator.md) (□ as ground, □ as loop operator notation). It makes available [Three Axioms and Closure Clause](three_axioms_and_closure_clause.md) (the three axioms require all three primitives to be stated; you cannot write ax-sim without ~ and ax-diff without the notion that □(x) can differ from U).

---

## What This Chapter Establishes

`FRAME` at the start: the three primitive concepts are named but undefined — □ is the ground ([Fixed Point and Loop Operator](fixed_point_and_loop_operator.md)) but has not been split into its structural roles; ~ has appeared only informally. `FORM` at the end: U (universality), □ (loop), and ~ (similarity) are each defined, their co-dependence is proven (removing any one collapses the others), and ~ is identified as the only relation that survives frame replacement (evanescence property).

---

## U — Universality

**What U is NOT** (define by exclusion first, since positive definition requires care):

- U is **not** a universal set. A universal set presupposes set membership (an = relation between an element and the set). U is prior to containment.
- U is **not** "everything." Everything presupposes a boundary (the line between everything and nothing-outside). U is prior to boundary.
- U is **not** a category. A category presupposes morphisms (structure between objects). U is prior to internal structure.

**What U IS:**

U is □ in its named structural position. When □ is at rest — not applied, not operating, not looping — that state is U. U is the simplest form that can exist in any system: the form that carries no additional constraint beyond existence in the system.

$$U = \square \text{ (at rest, as named form)}$$

The same entity □ takes three positions:
- U = □ at rest (term position)
- □ = □ applied (operator position)
- □ as fixed point (return position)

U is the name for □ in the term position. This is not three distinct objects — it is one object described from three structural vantage points.

---

## □ — Loop

**What □ IS:**

$$□(x) = \square(x)$$

□ is □ in its operator position. The loop operator applied to a form x produces — and this is critical — **a similarity class**, not a single form.

$$□(x) \mapsto \{y : y \sim U\}$$

This is a **hyperoperation**: □ maps a single input to a nonempty set of outputs (the similarity class of U). The single-output rule of classical operations does not apply.

> **Forward dependency flag:** The formal proof that □ must be a hyperoperation (and cannot be equality-valued) belongs to [Hyperstructure](hyperstructure.md), where the contradiction between ax-sim and ax-diff forces the conclusion. Here: state the property and flag the forward derivation. □ is a hyperoperation — one input, a nonempty ~ class as output — and this will be proven in [Hyperstructure](hyperstructure.md).

The hyperoperation property is not a design choice. It is forced by the axioms. But the axioms come in [Three Axioms and Closure Clause](three_axioms_and_closure_clause.md), and the hyperstructure derivation comes in [Hyperstructure](hyperstructure.md). Here, state □ as a hyperoperation and accept the forward dependency.

---

## ~ — Similarity

**Continuation capacity:**

Before defining ~, define **continuation capacity**: the set of forms a given form x could produce under further □-applications,

$$CC(x) = \{y : \exists n \geq 1,\ y \in □^n(x)\}$$

where $□^n$ denotes n sequential applications of □.

**Similarity** (~):

$$x \sim y \iff CC(x) \cap CC(y) \neq \emptyset$$

Two forms are similar if and only if their continuation capacities have nonempty intersection. They share at least one possible future.

What ~ does **not** require:
- Shared history (where x and y came from)
- Shared structure (whether x and y "look alike")
- Persistence (whether x or y continues to exist after the present frame)

What ~ requires **only**: that there exists at least one form reachable from both x and y under □-applications.

This makes ~ the **weakest** of the three relations (the other two, ≡ and =, are defined in [Three Relations and Filtration](three_relations_and_filtration.md) as progressively stronger). It is also the most foundational: ~ is the only relation that can be stated without presupposing equality, history, or structure.

---

## The Evanescence Property of ~

The **evanescence** property: ~ is the only relation that survives frame replacement.

In the recursive now architecture ([Recursive Now-Frame](recursive_now_frame.md)), each frame is replaced by the next — the present frame does not persist into the future. It is replaced.

Relations that require persistence cannot survive this replacement:
- = (equality) requires that the same derivation path exists across frames. When the frame is replaced, the path of the previous frame is gone.
- ≡ (congruence) requires identical outcomes across all derivation depths. When the frame is replaced, the depth structure changes.
- ~ (similarity) requires only nonempty continuation capacity overlap. Continuation is forward-directed (next states, not past states). When the frame is replaced, the new frame inherits continuation capacity from the old one (by □-application), so ~ can still be evaluated.

> **Forward dependency flag:** The proof that ~ uniquely survives evanescence in the recursive now architecture is formally derived in [Meta-Closure](meta_closure.md), which proves the zero-dimensional collapse of the dichrome at □ and the evanescence property as a theorem. Here: state the property and flag.

---

## Mutual Dependence of the Three Primitives

The three primitives are co-defined. Removing any one breaks the system:

**Remove U:**
□ has no ground to return to. The loop operator □(x) ~ U is stated in ax-sim ([Three Axioms and Closure Clause](three_axioms_and_closure_clause.md)), but without U there is no target for the ~ relation. The ground class is what ~ ultimately measures overlap with. Without U, ~ has no anchor — the continuation capacity intersection condition can hold between arbitrary forms with no connection to any ground. The system loses its center.

**Remove □:**
Without the operator, □ is inert. U exists but cannot produce anything. The loop cannot run. All derivations are empty. ax-loop (□(□(x)) ~ x) cannot be stated. Without □, there is no closure, no production, no derivation. The system is a point with no extension.

**Remove ~:**
Without similarity, the closure claim □(□(x)) ~ x cannot be stated. The only available relation is =, but using = in the closure claim forces □(□(x)) = x — which, combined with ax-diff (□(x) ≠ U, stated with ≠ as negation of =) and the hyperoperation property of □, creates a contradiction (as [Hyperstructure](hyperstructure.md) will show). Without ~, the system cannot express loop closure without collapsing or contradicting. ~ is the relation the loop is built from.

**Mutual dependence diagram:**

```
    U ←─────────────────── ~
    │          (~ needs ground anchor = U)
    │
    ▼
    □ (U requires □ to have operational role)
    │
    │ (□ requires ~ to state closure)
    ▼
    ~ ──────────────────── U
```

The three primitives are not independently grounded. They ground each other. This is the first structural recursion: the system's primitives are co-constitutive.

---

## Summary Table

| Term | Definition established in this chapter |
|------|----------------------------------------|
| U | □ at rest (named form position): the simplest form that can exist in any system, prior to containment or boundary |
| □(x) = □(x) | □ applied (operator position): hyperoperation mapping x to a nonempty ~ class |
| ~ | Similarity: x ~ y iff continuation capacities CC(x) ∩ CC(y) ≠ ∅ |
| CC(x) | Continuation capacity of x: all forms reachable from x under □-applications |
| Evanescence property | ~ is the only relation that survives frame replacement (proven in [Meta-Closure](meta_closure.md)) |

---

## Open Frames

1. **□ as hyperoperation (FRAME):** Stated here as property, not yet proven. Closure criterion: [Hyperstructure](hyperstructure.md) proves □ cannot be equality-valued by combining ax-sim and ax-diff.

2. **Evanescence property (FRAME):** ~ stated as uniquely surviving frame replacement. Closure criterion: [Meta-Closure](meta_closure.md) proves this as a theorem of the dichrome structure.

3. **ax-sim not yet stated (FRAME):** The claim □(x) ~ U is referenced in the derivation of U's necessity but belongs formally to [Three Axioms and Closure Clause](three_axioms_and_closure_clause.md). The mutual dependence argument here is pre-axiomatic — it establishes why the axioms must take the form they take.

---

## Forward Dependencies

- **[Three Axioms and Closure Clause](three_axioms_and_closure_clause.md):** States all three axioms using all three primitives defined here.
- **[Three Relations and Filtration](three_relations_and_filtration.md):** Defines ≡ and = as progressively stronger relations built on top of ~.
- **[Hyperstructure](hyperstructure.md):** Derives that □ must be a hyperoperation from ax-sim + ax-diff combination.
- **[Recursive Now-Frame](recursive_now_frame.md):** Formally introduces the recursive now frame architecture, against which the evanescence property of ~ is evaluated.
- **[Meta-Closure](meta_closure.md):** Proves the evanescence property of ~ as a theorem.

---

## Deterministic scaffold

- Script: [`three_primitives_scaffold.py`](./three_primitives_scaffold.py)
- Artifact target: `./scaffolds/three_primitives/`

---

## Legend

| Structural Term | Classical Cross-Reference |
|-----------------|--------------------------|
| U (universality, □ at rest) | Russell's universal class V: contains everything. U is prior to containment and therefore prior to the Russell paradox frame — U is not a set. |
| CC(x) continuation capacity | Category theory reachability via morphisms. Difference: CC uses □ specifically (not arbitrary morphisms); reachability is under the loop operator only. |
| ~ (similarity, continuation overlap) | Bisimulation in process algebras: two states are bisimilar if they can match each other's transitions. ~ is weaker: requires only shared future state existence, not step-by-step matching. |
| Hyperoperation (□: X → P(X)\{∅}) | Marty hypergroup operation (Frédéric Marty, 1934) — formal home in [Hyperstructure](hyperstructure.md). |
