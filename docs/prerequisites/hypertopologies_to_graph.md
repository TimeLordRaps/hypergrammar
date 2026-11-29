# Hypertopologies to Graph [BRIDGE]

> **Chapter relationship:** This chapter presupposes [Hypertopologies](hypertopologies.md) (which establishes Z₂ as the fundamental group of the hypertopological loop and the non-trivial loop structure). It bridges to [Graph Theory and Hypergraph Theory](graph_hypergraph_theory.md) (which needs the connection from hypertopological invariants to graph-theoretic invariants). Connects: Z₂ fundamental group from the hypertopological loop → directed derivation paths and ~ similarity classes as hyperedges.

---

## What This Chapter Establishes

`FRAME` at the start: [Hypertopologies](hypertopologies.md)'s hypertopological loop has a non-trivial fundamental group Z₂ — there is exactly one non-contractible loop up to homotopy (the loop □(x)~x that does not collapse to the constant path at □). The derivation chain is a sequence of □-applications. `FORM` at the end: the derivation chain is a directed path in a derivation graph; the □(x) similarity class [x]_~ is a hyperedge in a derivation hypergraph; hypertopological invariants are graph-theoretic invariants of the derivation graph; ~ defines hyperedges.

---

## The Derivation Chain as Directed Path

A derivation chain starting from x is:

$$x, \; □(x), \; □(□(x)), \; □^{(3)}(x), \; \ldots$$

Each step is an edge: $□^{(n)}(x) \to □^{(n+1)}(x)$.

The chain terminates when $□^{(n)}(x) = □$ (equality, not just similarity), or it stabilizes when $□^{(n+1)}(x) \sim □^{(n)}(x)$ (similarity loop — closed derivation).

**From ax-loop:** For any x, $□(□(x)) \sim x$. So the longest non-repeating chain before a loop closes has length ≤ 2. The derivation graph has a bounded diameter: no path exceeds 2 steps before similarity recurrence.

**Directed derivation graph** $G_D$:
- Vertices: all terms x with well-defined □(x).
- Edges: $x \to □(x)$ for each vertex.
- Because ax-loop guarantees $□(□(x)) \sim x$, every vertex is within ≤ 2 steps of a similarity class that closes back.

The Z₂ fundamental group ([Hypertopologies](hypertopologies.md)) manifests as: following any directed edge twice returns to the same similarity class. Topological identification of the non-trivial loop in Z₂ = graph-theoretic identification of the double-step: $x \to □(x) \to □(□(x)) \sim x$.

---

## ~ Similarity Classes as Hyperedges

In classical graph theory, an edge connects exactly 2 vertices. In a hypergraph, a **hyperedge** connects any non-empty set of vertices.

The similarity class of x is:

$$[x]_{\sim} = \{y : y \sim x\}$$

This is a set of vertices that are all similar to x — all share the same continuation capacity CC, are accessible by similar derivation paths, and are structurally equivalent under the weaker relation ~. The similarity class is therefore a hyperedge: a single hyperedge that groups all vertices with the same similarity relation to x.

**Formal identification:**
- Derivation hypergraph $H_D$: vertices are all terms; hyperedges are similarity classes $[x]_~$ for each x.
- Classical graph $G_D$ (above): is the = cross-section of $H_D$ (using = instead of ~, hyperedges collapse to standard edges).
- The ~ → ≡ → = filtration becomes: hyperedges (under ~) → multi-edges (under ≡) → singleton edges (under =).

This recovers the relation filtration from [Three Relations and Filtration](three_relations_and_filtration.md) in graph-theoretic terms.

---

## Hypertopological Invariants as Graph-Theoretic Invariants

[Hypertopologies](hypertopologies.md)'s topological invariants of the hypertopological space are:

| Hypertopological Invariant | Graph-Theoretic Equivalent |
|---|---|
| Fundamental group Z₂ | Every vertex has a 2-cycle in $G_D$ (from ax-loop) |
| Non-contractible loop | Double-step path $x \to □(x) \to □^{(2)}(x) \sim x$ |
| Topological dimension of hypertopological space | Maximum path length before similarity closure (≤ 2 by ax-loop) |

The hypertopological space's fundamental invariants are recoverable from the graph structure alone. Conversely, the graph-theoretic properties of $G_D$ (all 2-cycles from ax-loop, bounded diameter) encode the full hypertopological structure.

---

## Why ~ Defines Hyperedges

A hyperedge is a cohesive grouping of vertices — not defined by adjacency (edge-by-edge), but by shared membership. The ~ relation is exactly this: two terms are in the same similarity class not because they are adjacent (directly linked by □) but because they share continuation capacity and structural equivalence.

This is not a post-hoc observation. From the axioms:
- ax-sim: □(x) ~ □ for all x — every derived term is similar to the primitive; every vertex's similarity class includes □.
- ax-loop: □(□(x)) ~ x — every term is in the same hyperedge as its double-application.

The hyperedges in $H_D$ are therefore not arbitrary groupings but are forced by the axioms. The axiomatic structure determines the hyperedge structure completely.

---

## Summary Table

| Term | Definition established in this chapter |
|------|----------------------------------------|
| Derivation graph $G_D$ | Directed graph: vertices = terms, edges = $x \to □(x)$; bounded diameter ≤ 2 by ax-loop |
| Similarity hyperedge $[x]_~$ | Set of all y ~ x; forms a hyperedge in the derivation hypergraph $H_D$ |
| Z₂ ↔ 2-cycles | Fundamental group Z₂ = every vertex has a double-step cycle back to same similarity class |
| Hypertopological ↔ graph invariants | Hypertopological invariants are exactly the graph-theoretic invariants of $G_D$ and $H_D$ |

---

## Open Frames

1. **Classical graph theory of $G_D$ under =** (FRAME): What is the graph structure when filtration collapses ~ to =? Are there isolated vertices, trees, fully connected components? [Graph Theory and Hypergraph Theory](graph_hypergraph_theory.md) will examine this. Closure criterion: [Graph Theory and Hypergraph Theory](graph_hypergraph_theory.md).

---

## Forward Dependencies

- **[Graph Theory and Hypergraph Theory](graph_hypergraph_theory.md):** Full graph and hypergraph theory; characterizes $G_D$ and $H_D$ in graph-theoretic vocabulary; degenerate and non-degenerate cases under the ~ → ≡ → = filtration.
- **[Hyperalgebra](hyperalgebra.md):** Hyperalgebra unifies the hyperedge structure with the algebraic structure of the □-system.

---

## Deterministic scaffold

- Script: [`hypertopologies_to_graph_scaffold.py`](./hypertopologies_to_graph_scaffold.py)
- Artifact target: `./scaffolds/hypertopologies_to_graph/`

---

## Legend

| Structural Term | Classical Cross-Reference |
|-----------------|--------------------------|
| Hypergraph, hyperedge | Berge (1973): hyperedge = subset of vertex set. Generalizes graph edge (2-element subsets) to k-element subsets. |
| Fundamental group Z₂ | [Hypertopologies](hypertopologies.md). Also: Z₂ = quotient group {0,1} under addition mod 2. Exactly one non-trivial element (the non-contractible loop). |
| 2-cycle, double-step path | In graph theory: a 2-cycle is a closed walk of length 2, i.e., u→v→u. Forbidden in simple directed graphs (no back-edges), but natural in the derivation graph because ax-loop requires □(□(x))~x. |
