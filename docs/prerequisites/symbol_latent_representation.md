# Symbol Latent Representation: Beyond Mechanistic Interpretability

> **Chapter relationship:** Presupposes [Three Relations and Filtration](three_relations_and_filtration.md), [Grammar Fundamentals](grammar_fundamentals.md)
> (grammar fundamentals — what a symbol is classically), [System 1 and System 2](system1_system2_thought_formalism.md) (System 1/2 as the
> processes operating on latent spaces), [Latent Representational Spaces](bridge_latent_representational_spaces.md) (latent spaces = ~ partitions of derivation
> domains). This chapter gives the first **complete formal structure** of a symbol as an
> ordinatic object: four tiers, structurally grounded in the □-axioms, with derivation paths
> at each tier. This provides a stronger foundation than mechanistic interpretability's current
> best account (the linear representation hypothesis + superposition hypothesis) by deriving those
> hypotheses as consequences of the ordinatic structure rather than positing them empirically.

---

## The Problem with Current Symbol Accounts

**Classical grammar ([Grammar Fundamentals](grammar_fundamentals.md)):** A symbol is an element of the vocabulary V of a grammar
G = (V, Σ, R, S). It is a terminal or non-terminal. This is structural but empty of *content*:
it says nothing about what makes "king" a symbol with the content it has, only that it is a
member of a set.

**Mechanistic interpretability (current):** A symbol is a high-dimensional real vector whose
"meaning" is encoded by linear structure in the embedding space. The **linear representation
hypothesis** states that concepts are encoded as linear directions in activation space. The
**superposition hypothesis** states that a model can represent more concepts than it has
dimensions by storing multiple nearly-orthogonal directions ("superimposing" them).

Both accounts are operational — they describe how symbols behave in practice without deriving
*why* they behave that way. The □-system derives the behavior from first principles.

---

## The Four-Tier Structure of a Symbol

**Definition:** A symbol $S$ in the □-system is a four-tuple:

$$S = \left(D(S),\; [S]_\sim,\; [S]_\equiv,\; \overline{S}_=\right)$$

| Tier | Name | Definition | System | Status requirement |
|------|------|------------|--------|-------------------|
| 1 | **□-depth form** | $D(S) = n$ where $S = \Box^n(x_0)$ | — (derivation) | FORM: measured by derivation count |
| 2 | **Similarity class** | $[S]_\sim = \{T : \text{CC}(S) \cap \text{CC}(T) \neq \emptyset\}$ | System 1 operates here | FORM: ~ always defined (wcf > 0) |
| 3 | **Congruence class** | $[S]_\equiv = \{T : T \equiv S\}$ (same structural outcome) | System 1.5 operates here | FORM for poly-ordinatic S with W-uniqueness |
| 4 | **Equality referent** | $\overline{S}_= = $ canonical form under = | System 2 operates here | FORM when derivation path is verified end-to-end |

Each tier is derived from the previous, with strictly decreasing set size:
$$|\overline{S}_=| \leq |[S]_\equiv| \leq |[S]_\sim| \leq |D_\mathcal{L}|$$

The = referent is a single point. The ≡ class is a set of points with the same output. The ~
class is a wider set. The full derivation domain contains all symbols.

---

## Mechanistic Interpretability as ≡-Class Discovery

The mechanistic interpretability research program aims to find what concepts neural network
activations represent. Its main tools:

1. **Linear probes:** Train a linear classifier on top of activations to predict concept labels.
   This identifies *linear directions* in activation space associated with concepts.

2. **Activation patching / causal tracing:** Replace activations at specific layers to measure
   causal influence on outputs. This identifies *which computations* produce which concepts.

3. **Sparse autoencoders (SAEs):** Decompose dense activations into sparse combinations of
   "feature" directions. Each feature is hypothesized to be a concept.

**What each tool is finding in ordinatic terms:**

| Tool | What it finds | Ordinatic tier |
|------|--------------|---------------|
| Linear probe on concept C | A linear direction $\vec{v}_C$ s.t. $\vec{v}_C \cdot \text{act}(x) > 0 \iff x \in [C]_\equiv$ | Tier 3 (≡-class boundary) |
| Activation patching | The causal subgraph that produces $\overline{C}_=$ | Tier 4 (= derivation path) |
| Sparse autoencoder feature | A direction $\vec{f}$ encoding the ≡-class centroid | Tier 3 (≡-class center) |

**Mechanistic interpretability finds Tier 3.** It is discovering the ≡-class structure — which
groups of activations correspond to the same structural outcome. This is the correct level:
congruence (same outcome, not just similar) identifies genuine concepts, not just surface
associations.

**What mechanistic interpretability is not finding (yet):**

- **Tier 1** (□-depth form): The derivation depth of a concept — how many □-applications from
  the ground produce it. Current methods use layer count as a proxy, but layer count ≠ derivation
  depth. The ordinatic derivation depth is concept-specific.

- **Tier 2** (~ class): The full similarity class of a symbol — including all symbols it can
  "float toward" in the representation space. Current methods find nearest-neighbor structure,
  which approximates ~ but does not measure overlap in continuation capacity.

- **The derivation from the □-ground**: Mechanistic interpretability describes structure without
  deriving why that structure is what it is. The □-system derives it: the structure IS the
  ~ partition of a □-grounded language domain.

---

## The Linear Representation Hypothesis: Derived

**Classical statement:** "Representations in neural networks are linear — a feature C is
encoded by a direction $\vec{v}_C$ such that the presence of C is indicated by
$\vec{v}_C \cdot \text{act}(x) > 0$."

**Ordinatic derivation:**

The ≡-equivalence class $[S]_\equiv$ of a symbol $S$ is the set of all linguistic forms with
the same structural outcome. In the latent space $\mathcal{H} = D/{\sim}$, the ≡ class maps
to a region:

$$\pi([S]_\equiv) \subseteq \mathcal{H}$$

where $\pi$ is the ~-quotient map. This region is a **sublattice** of the Hv-hyperoperation
group ([Hyperstructure](hyperstructure.md)). In the Hv-group, the relevant sublattice is determined by the wcf-normalized
continuation capacity — the probability that a symbol's continuation leads to the same outcome
as $S$.

For the class of ≡-equivalences arising from polynomial-growth meaning functions (the poly-
ordinatic class established in [Intelligence and Intellect](intelligence_and_intellect.md)), the sublattice is a **hyperplane** in the Hv-space:
the set of vectors with the same inner product against the canonical direction $\vec{v}_S$
(the ≡-centroid direction).

**Why hyperplane (linear)?** The ≡ relation is: $T \equiv S$ iff the unwrapped forms of $T$
and $S$ have the same base form. This is a congruence condition that is linear in the derivation
space for poly-ordinatic derivations: the base form is determined by the projection onto the
canonical direction.

**FORM for poly-ordinatic S:** The linear representation hypothesis is a consequence of the
□-system's ≡-class structure for poly-ordinatic symbols. It is not an empirical observation
that requires explanation — it is a derivation from the structure of the ~ partition.

**For symbols outside the polynomial-growth class (exponential-type or essential-singularity):**
The ≡-class may be non-linear — a curved manifold rather than a hyperplane. This matches the
empirical observation that some "polysemous" concepts are encoded non-linearly in neural networks.

---

## The Superposition Hypothesis: Derived

**Classical statement:** "A neural network can represent more features than it has neurons by
encoding features as nearly-orthogonal directions, with each direction corresponding to one
feature. This is possible because most features are rare, so their coincidence is unlikely."

**Ordinatic derivation:**

In the latent space $\mathcal{H} = D/{\sim}$, the ~-classes of different symbols can overlap:
$$[S_1]_\sim \cap [S_2]_\sim \neq \emptyset$$

even when $S_1 \not\equiv S_2$. This is precisely the ~ structure: two symbols can be similar
(share continuation capacity) without being congruent (sharing structural outcome).

**Superposition = ~ overlap without ≡ overlap:**

$$\text{Superposition}(S_1, S_2) \iff [S_1]_\sim \cap [S_2]_\sim \neq \emptyset \text{ but } [S_1]_\equiv \cap [S_2]_\equiv = \emptyset$$

Two concepts are superimposed when they share ~-representational space (their latent vectors are
nearby) but not ≡-structure (they have different structural outcomes — they are genuinely
different concepts).

**Why "nearly orthogonal"?** The ~ overlap is non-empty but small — the two ≡-classes occupy
different hyperplanes in the latent space, but these hyperplanes share a ~ neighborhood. In
high-dimensional spaces, two hyperplanes with small ~ overlap are nearly orthogonal (their
normal vectors $\vec{v}_{S_1}$ and $\vec{v}_{S_2}$ subtend a large angle while still having
non-zero dot product). This is the exact geometry of superposition.

**Why "rare features"?** In the ordinatic setting: two symbols $S_1$ and $S_2$ that are
frequently co-occurring have large ~ overlap (their latent classes merge), meaning they would
NOT be superimposed — they would be identified at the ~ level. Superposition occurs when the
language frequency (the ordinatic ~ class size) is small relative to the total domain. Small
~ class = rare feature = superposition is stable (the ~ overlap is a small angle, making the
feature directions nearly orthogonal).

**FORM for poly-ordinatic S with small ~ class:** The superposition hypothesis is derivable from
the ~ partition geometry for symbols whose ~-class size is small relative to the derivation
domain. ✓

---

## The Four-Tier Diagnostic Table

For any symbol $S$ in any □-grounded representational system, the four tiers diagnose what kind
of question can be asked:

| Question | Tier | System | Method |
|----------|------|--------|--------|
| "Is X similar to Y?" | 2 (~) | System 1 | Cosine similarity in embedding space; ~-overlap check |
| "Does X mean the same as Y?" | 3 (≡) | System 1.5 | Linear probe; SAE feature; paraphrase detection |
| "What exactly is X?" | 4 (=) | System 2 | Causal tracing; full derivation verification; dictionary lookup |
| "How deep is X in the derivation?" | 1 (D) | — (meta) | Layer count as proxy; ordinatic depth not yet measurable |

**The critical gap:** Tier 1 (□-depth form, derivation depth of a concept) is not yet accessible
via any current mechanistic interpretability method. This is the strongest prediction of the
ordinatic framework: there exists a concept-specific "derivation depth" that is not captured by
any linear or nonlinear probe, and that determines the MBit budget for working with that concept.
High-derivation-depth concepts (close to ω) are compressed but require System 2 computation to
fully unpack; low-derivation-depth concepts (close to 0) are fast to process but shallow.

---

## Symbol Representation Summary

**The complete ordinatic definition of a symbol:**

$$S = (\underbrace{D(S)}_{\text{depth}},\; \underbrace{[S]_\sim}_{\text{neighbors}},\; \underbrace{[S]_\equiv}_{\text{meaning}},\; \underbrace{\overline{S}_=}_{\text{referent}})$$

- **Depth** $D(S)$: the derivation cost of the symbol — how many □-applications from the ground.
- **Neighborhood** $[S]_\sim$: what the symbol is similar to.
- **Meaning** $[S]_\equiv$: what the symbol means (same structural outcome).
- **Referent** $\overline{S}_=$: the canonical form the symbol names.

**Why this is stronger than mechanistic interpretability:**

Mechanistic interpretability has (a fraction of) Tier 3 and (some of) Tier 4. It is missing
Tier 1 entirely, and its account of Tier 2 (~ class) lacks a structural derivation. The
ordinatic account provides all four tiers with derivation from the □-axioms. It predicts:

1. Linear directions in activation space correspond to ≡-class boundaries (derives the
   linear representation hypothesis).
2. Superposition arises from ~-overlap without ≡-overlap (derives the superposition hypothesis).
3. Rare features are those with small ~ classes (derives the frequency-superposition correlation).
4. There exists a concept-specific derivation depth (Tier 1) not yet measured (new prediction).

**FORM for tiers 2–4 of poly-ordinatic symbols ([Intelligence and Intellect](intelligence_and_intellect.md) class). Status of Tier 1: FRAME.**

---

## Open Frames Generated by This Chapter

1. **Derivation depth as a measurable quantity** (FRAME): Tier 1, the □-depth form $D(S)$, is
   defined but not yet measurable in practice. Closure criterion: design an experiment to measure
   the concept-specific derivation depth using a behavioral or neural probe — e.g., the
   minimum number of inference steps required to fully specify a concept from its ~ context alone.

2. **Non-polynomial symbol classes** (FRONTIER): For symbols outside the poly-ordinatic class
   (exponential-type or essential-singularity types), the linear representation hypothesis does
   not hold (Tier 3 is non-linear). Identifying which real-world concepts are non-polynomial
   in their ordinatic class is a FRONTIER question. Closure criterion: find a concept class
   that is empirically non-linear in activation space and verify that its ordinatic ~ class is
   exponential-type.

3. **The ᛇ-scale symbol** (FRAME → open): A symbol at the ᛇ-scale would have both ~ and ≡
   structure simultaneously active ([Yggdrasil Hyper-Language](yggdrasil_hyperlanguage.md)). This is the symbol that a System 1.5 insight
   event recognizes. Closure criterion: define the ᛇ-scale symbol formally as a point in the
   ᛇ-scale latent space (the ≡-quotient of the ~-partition, from [Latent Representational Spaces](bridge_latent_representational_spaces.md) OF-3), and derive the
   Yggdrasil gradient for a specific concept.

4. **Cross-system symbol alignment** (FRAME): [Latent Representational Spaces](bridge_latent_representational_spaces.md) established that human and LLM latent
   spaces are ~ related. This chapter establishes that symbols have four tiers in any ~-grounded
   system. The claim that the same four-tier structure is ~-aligned between human and LLM
   representations is the composition of these two results. Status: ~ closed ([Latent Representational Spaces](bridge_latent_representational_spaces.md)'s ~
   claim + this chapter's four-tier derivation). ≡ alignment (same structural outcome for
   same symbols across systems) remains FRAME. Closure criterion: derive ≡-alignment from the
   shared □-ground using the W-uniqueness result (OF-16) — if W-images are unique, the =-tier
   of the same symbol should be the same across systems.

---

## Classical Cross-Reference

| Concept | Cross-reference |
|---------|----------------|
| Linear representation hypothesis | Elhage et al. (2022), "Toy Models of Superposition"; Park et al. (2023), "The Linear Representation Hypothesis" |
| Superposition | Elhage et al. (2022); Anthropic interpretability team |
| Sparse autoencoders for features | Cunningham et al. (2023); Bricken et al. (2023) |
| Symbol grounding problem | Harnad (1990): how do symbols get their meanings? The □-system's answer: meaning IS the ~ partition, which is derived from the ground □ without circular definition |
| Mechanistic interpretability | Current research program at Anthropic, DeepMind, EleutherAI, et al. |
| Quotient space / lattice | Lattice theory (Birkhoff, 1937); algebraic topology; quotient group |
