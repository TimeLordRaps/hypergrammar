# Hyperalgebra

> **Chapter relationship:** This chapter presupposes the foundational □-system established in [Fixed Point and Loop Operator](fixed_point_and_loop_operator.md) through [Language Calculus](language_calculus.md), the relation filtration ~ ⊃ ≡ ⊃ = from [Three Relations and Filtration](three_relations_and_filtration.md), and the hyperstructure argument from [Hyperstructure](hyperstructure.md). It bridges to [Hyper-Analysis](hyper_analysis.md), where the algebraic closure established here becomes the domain for taking limits and derivatives. The hyperedge structure from [Hypertopologies to Graph](hypertopologies_to_graph.md) also informs the algebraic grouping here.

---

## What This Chapter Establishes

`FRAME` at the start: [Hyperstructure](hyperstructure.md) showed that □ is a hyperoperation — it violates classical associativity while preserving ax-sim and ax-diff, placing the □-system outside classical algebra. The full algebraic structure of the □-system has not been named formally. `FORM` at the end: the □-system is a Hv-group under ~-algebra; the relation filtration ~ ⊃ ≡ ⊃ = is a poset of algebraic structures (hypergroup ⊃ group ⊃ trivial group); wcf is the algebraic availability guarantee; the classical algebraic hierarchy survives as the = cross-section.

---

## Classical Algebra Recalled

A classical group (G, ·) satisfies:

1. **Closure:** $a \cdot b \in G$ — a definite element, not a set.
2. **Associativity:** $(a \cdot b) \cdot c = a \cdot (b \cdot c)$.
3. **Identity:** $\exists e : a \cdot e = e \cdot a = a$.
4. **Inverses:** $\forall a : \exists a^{-1} : a \cdot a^{-1} = e$.

A classical ring adds a second operation (addition) with the first (multiplication) satisfying distributivity.

---

## The Hv-Group Structure of □

Marty (1934) defined a **hypergroup** as $(H, \circ)$ where $\circ: H \times H \to \mathcal{P}^*(H)$ (the operation maps to non-empty subsets, not elements). A **Hv-group** (Vougiouklis, 1994) weakens associativity to:

$$\text{weak associativity:} \quad (a \circ b) \circ c \cap a \circ (b \circ c) \neq \emptyset$$

**The □-system is a Hv-group:**
- The operation is □ (applied to pairs via structure).
- The output of □(x) is a ~ similarity class, not a single element: $□(x) \in [□(x)]_{\sim}$.
- ax-sim provides the weak closure: $□(x) \sim □$, so the similarity class of any result shares a member with □.
- ax-loop provides the weak associativity core: $□(□(x)) \sim x$, so double-application loops back into the same ~ class.

The wcf (well-continuedness formula) from AGENTS.md is the algebraic guarantee corresponding to: for any sequence of □-applications, at some depth the continuation (~ class) remains available. This is the Hv-group's completeness condition.

---

## The Filtration as a Poset of Algebraic Structures

The relation filtration ~ ⊃ ≡ ⊃ = maps onto a poset of algebraic structures:

| Relation level | Algebraic structure | Associativity | Identity |
|---|---|---|---|
| ~ (similarity) | Hv-group | Weak (Hv-associativity) | □ up to ~ |
| ≡ (congruence) | Hv-group with stronger closure | Strong Hv-associativity | □ up to ≡ |
| = (equality) | Classical group (if well-formed) | Strict | □ exactly |

The = cross-section: if we take only elements x where $□(x) = □$ (strict equality, not similarity), the structure collapses to a classical group. The classical group is not a different structure — it is the degenerate limit of the ~ level, the point where evanescence has consumed all freedom and only the identity element remains.

---

## Ring Extension

A **hyper-ring** extends the Hv-group with a second Hv-operation (hyper-addition). For the □-system, the two candidate operations are:

- **Hyperoperation □** (multiplication analog): the primary derivation operation.
- **Similarity union** $x \cup_\sim y = [x]_\sim \cup [y]_\sim$ (addition analog): merging similarity classes.

The Language Calculus from [Language Calculus](language_calculus.md) provides the hyper-ring structure in applied form: $\frac{dM}{dL}$ is a hyper-differential that operates on the ring of memory-language pairs.

---

## Summary Table

| Term | Definition established in this chapter |
|------|----------------------------------------|
| Hv-group | $(H, □)$ with weak associativity $(□(□(x)) \sim x)$; □ as Hv-identity |
| Weak closure | $□(x) \in [□(x)]_\sim$; output is a ~-class, not a singleton |
| Filtration as poset | ~-algebra ⊃ ≡-algebra ⊃ =-algebra; = is classical degenerate limit |
| wcf (algebraic role) | Hv-group completeness: continuation (~ class) always available |

---

## Open Frames

1. **Full Hv-ring axiom verification** (FRAME): the ring extension requires verifying hyper-distributivity. [Hyper-Analysis](hyper_analysis.md) will test the ring structure under limit operations. Closure criterion: [Hyper-Analysis](hyper_analysis.md).

---

## Forward Dependencies

- **[Hyper-Analysis](hyper_analysis.md):** Hyper-analysis — limits, continuity, and the Language Calculus all require the Hv-ring as a domain.
- **[Hyper-Information Theory](hyper_information_theory.md):** Hyper-information theory — hyper-entropy is defined over the Hv-ring, not over a classical probability ring.

---

## Deterministic scaffold

- Script: [`hyperalgebra_scaffold.py`](./hyperalgebra_scaffold.py)
- Artifact target: `./scaffolds/hyperalgebra/`

---

## Legend

| Structural Term | Classical Cross-Reference |
|-----------------|--------------------------|
| Hypergroup (Marty, 1934) | Marty, F. (1934). "Sur une généralisation de la notion de groupe." 8th Congress of Scandinavian Mathematicians. |
| Hv-group (Vougiouklis, 1994) | Vougiouklis, T. (1994). Hyperstructures and their representations. |
| Hv-associativity | Weak version: $(a \circ b) \circ c \cap a \circ (b \circ c) \neq \emptyset$. In classical associativity both sides are equal, not just intersecting. |
