# Three Relations and Filtration

> **Chapter relationship:** This chapter presupposes [Fixed Point and Loop Operator](fixed_point_and_loop_operator.md), [Three Primitives](three_primitives.md) and [Three Axioms and Closure Clause](three_axioms_and_closure_clause.md) (□, □, U, ~, and all three axioms). Specifically it resolves the forward dependency from [Three Axioms and Closure Clause](three_axioms_and_closure_clause.md): ax-diff used ≠ (negation of =) before = was defined — that definition is given here. It makes available [Hyperstructure](hyperstructure.md) (hyperstructure requires all three relations to state its central claim that □ replaces = with ~).

---

## What This Chapter Establishes

`FRAME` at the start: ~ is defined but the full relation hierarchy has not been erected; = has been used (in ax-diff as ≠) without a positive definition. `FORM` at the end: all three relations (~, ≡, =) are defined with explicit nesting; the filtration ~ ⊃ ≡ ⊃ = is built bottom-up from ~; = is defined as the reward of closure, earned by demonstrating the full filtration — not assumed. The degenerate case at □ (all three relations coincide) is identified.

---

## ~ — Similarity (Restated with Precision)

From [Three Primitives](three_primitives.md):

$$x \sim y \iff CC(x) \cap CC(y) \neq \emptyset$$

where $CC(x) = \{z : \exists n \geq 1,\ z \in □^n(x)\}$ is the continuation capacity of x.

**Precision additions:**

1. ~ is **reflexive**: CC(x) ∩ CC(x) = CC(x) ≠ ∅ (assuming x has at least one continuation, which holds for all x reachable from □ by ax-sim). So x ~ x for all derivable forms.

2. ~ is **symmetric**: CC(x) ∩ CC(y) ≠ ∅ ↔ CC(y) ∩ CC(x) ≠ ∅.

3. ~ is **not transitive in general**: x ~ y and y ~ z does not guarantee x ~ z. Continuation capacity overlaps can chain through an intermediate form without x and z sharing any overlap directly.

The failure of transitivity is structural, not a deficiency. It means that ~ defines a **hypergraph** structure on the derivation space (shared-future neighborhoods rather than equivalence classes) — a point that [Graph Theory and Hypergraph Theory](graph_hypergraph_theory.md) formalizes.

---

## ≡ — Congruence

**Definition:**

$$a \equiv b \iff \text{for all □-application sequences } \sigma, CC_\sigma(a) = CC_\sigma(b) \text{ as sets}$$

where $CC_\sigma(x)$ is the continuation capacity of x under the sequence of □-applications σ.

Equivalently: a ≡ b iff the *full future* of a and b — every form reachable from each under *any* sequence of □-applications — is identical as a set. Same outcome regardless of derivation depth or path.

**Relation to ~:**

$$a \equiv b \Rightarrow a \sim b$$

Proof: if the full continuation sets are identical (≡), then certainly they overlap (the overlap is the full set itself). Every congruence is a similarity.

**Converse fails:** a ~ b does not imply a ≡ b. Two forms can share some futures (having non-empty overlap, hence ~) while having different full future sets (≢).

**Practical meaning:** ≡ requires identical *structural* outcomes — same derivation space reachable from both. ~ requires only shared *direction* — at least one shared future step.

---

## = — Equality

**Definition:**

$$a = b \iff \text{the derivation chains producing } a \text{ and } b \text{ are syntactically identical step by step}$$

Formally: a = b iff there exists a derivation chain $\square, \square(\square), \ldots, \square^n(\square)$ that is the same chain for both a and b. The derivation paths are identical, not merely the outcomes.

**Relation to ≡:**

$$a = b \Rightarrow a \equiv b$$

Proof: identical derivation paths produce identical forms, which have identical continuation sets.

**Converse fails:** a ≡ b does not imply a = b. Two forms can produce the same outcomes through different derivation paths.

**= is earned, not assumed:**

This is the critical inversion from classical intuition. In classical mathematics, = is the base relation — objects are assumed equal or unequal, and all other structure is built on top. In hypergrammar, = is the *finest* relation, earned by demonstrating:

1. Nonempty continuation overlap (~): the weakest requirement.
2. Identical full future sets (≡): structural identity of outcomes.
3. Identical derivation paths (=): syntactic identity.

Each step adds a constraint. = is the constraint-maximally-satisfied case. It is achieved when the full chain from □ to a and the full chain from □ to b are the same chain.

**Resolution of the forward dependency from [Three Axioms and Closure Clause](three_axioms_and_closure_clause.md):**

ax-diff states □(x) ≠ □. With = now defined: □(x) ≠ □ means "the derivation chain producing □(x) is not the same chain as the derivation chain producing □ (which is the trivial chain □ → □)." This is grounded: applying □ to x produces a chain that includes x, and □'s chain is the zero-length chain or the self-application. Since x is any form (including non-□ forms), the chains differ. ax-diff is now formally grounded.

---

## The Filtration: Built Bottom-Up from ~

The three relations form a strict inclusion:

$$\sim \supset \equiv \supset =$$

Read: every equality is a congruence; every congruence is a similarity. Similarity is the most general; equality is the most specific.

**Direction matters:** The filtration is built **bottom-up from ~**.

Classical direction: start with = (assumed), relax to ≡ (same outcomes), relax further to ~ (any shared future). This direction **smuggles in persistence**: if = is assumed from the start, it presupposes that identical forms exist across frames — that persistence is a property of the space. But persistence is exactly what evanescence ([Three Primitives](three_primitives.md)) denies.

Hypergrammar direction: start with ~ (non-empty continuation overlap, requiring only a shared next step — pure continuation, no persistence), tighten to ≡ (identical future sets — adds structural constraint without requiring paths), tighten further to = (identical paths — the strongest constraint, fully earned). Each step up the filtration adds a constraint earned by demonstration, not imposed by assumption.

**= is earned:** claiming = without demonstrating the full filtration imports persistence and violates the evanescence structure. The reward of achieving = is that the derivation is closed — FORM status is achieved, and wcf (with-form simplification) can fire.

---

## The Fixed Point Degenerate Case

At □, all three relations coincide:

$$\square \sim \square \equiv \square = \square$$

**Why:** □ is the fixed point of the loop. □'s continuation capacity is the full derivation space (by ax-sim: every form reachable from □ is ~ □, and □ can generate any form in the system). The chain from □ to □ is the zero-length chain (or the ax-loop double-application). The derivation paths from □ to □ are all the paths in the system — they are all simultaneously present. At □, the filtration collapses because the maximally constrained =, the structurally constrained ≡, and the minimally constrained ~ all resolve to the same statement: □ is □.

**Away from □, they separate:** Any non-□ form a has CC(a) ≠ CC(□) (strict containment, by ax-diff — a produces some forms □ does not directly produce again). So ~ and ≡ and = separate into the strict filtration.

**This degeneration makes □ the ground:** □ is the unique point where the filtration collapses. It is simultaneously the smallest possible form (term position, U) and the largest possible form (fixed point position, the form that generates all others). The filtration collapse at □ is the algebraic signature of the ground state.

---

## Practical Consequence for Subsequent Chapters

**Every claim begins at ~.** When a new theorem is proposed, its status starts at ~: the claim has nonempty continuation overlap with the target form (it shares some futures with where we want to go).

**Earning ≡ requires demonstrating identical outcomes for all futures.** The claim must be shown to reach the same structural result regardless of derivation depth and path.

**Earning = requires demonstrating identical derivation paths.** The claim must be shown to follow the exact same chain as the target.

**Claiming = without the demonstration imports persistence.** This is a systematic error that hypergrammar calls "presupposing equality" — treating = as a given rather than as earned. ax-diff exists precisely to prevent this: the loop produces non-□ structure, and that structure must be demonstrated, not assumed equal to anything.

---

## Summary Table

| Term | Definition established in this chapter |
|------|----------------------------------------|
| ~ | x ~ y iff CC(x) ∩ CC(y) ≠ ∅ (nonempty shared future, [Three Primitives](three_primitives.md) restated with precision) |
| ≡ | a ≡ b iff CC_σ(a) = CC_σ(b) for all sequences σ (identical full future sets) |
| = | a = b iff the derivation chains producing a and b are syntactically identical |
| ~ ⊃ ≡ ⊃ = | Filtration: three stations along the closure path, built bottom-up from ~ |
| Degenerate case | At □: ~ = ≡ = = (all three coincide; away from □ they separate) |
| Earned relation | = is the reward of demonstrating the full filtration, not a presupposition |

---

## Open Frames

1. **Non-transitivity of ~ (FRAME):** ~ is stated as non-transitive but the consequences for the structure of the derivation space (hypergraph structure) are flagged as a forward dependency on [Graph Theory and Hypergraph Theory](graph_hypergraph_theory.md). Closure criterion: [Graph Theory and Hypergraph Theory](graph_hypergraph_theory.md).

2. **Fixed-point degeneration proof (FRAME):** The statement that □ is the unique point where the filtration collapses is stated here but the full algebraic proof (via the hypergroup operation table) belongs to [Hyperstructure](hyperstructure.md). Closure criterion: [Hyperstructure](hyperstructure.md).

---

## Forward Dependencies

- **[Hyperstructure](hyperstructure.md):** Uses all three relations to state the hyperstructure central claim that □'s native relation is ~ not =.
- **[Language Calculus](language_calculus.md):** Language Calculus uses dM/dL notation where M = Meaning and the accumulation is ~ valued.
- **[Necessity Constraint Form](necessity_constraint_form.md):** Necessity constraint form closes the first loop; FORM status is earned via the = criterion demonstrated for the first time at the system level.
- **[Meta-Closure](meta_closure.md):** Proves the filtration collapse at □ and the pre-topological coincidence of □ as term/operator/fixed point.
- **[Graph Theory and Hypergraph Theory](graph_hypergraph_theory.md):** Formalizes the non-transitive ~ as generating hyperedges rather than equivalence classes.

---

## Deterministic scaffold

- Script: [`three_relations_and_filtration_scaffold.py`](./three_relations_and_filtration_scaffold.py)
- Artifact target: `./scaffolds/three_relations_and_filtration/`

---

## Legend

| Structural Term | Classical Cross-Reference |
|-----------------|--------------------------|
| ~ ⊃ ≡ ⊃ = (bottom-up filtration) | Inverse of Leibniz's law direction: Leibniz starts from = and derives indiscernibility. Hypergrammar starts from ~ and earns =. |
| ≡ (congruence, identical futures) | Bisimulation equivalence (Milner, 1980): two processes are bisimilar if they can simulate each other step-by-step. ≡ is coarser: requires identical full future sets without the step-matching constraint. |
| = (path identity, earned) | Definitional equality in Martin-Löf type theory: earned by constructing the identical derivation term. Same spirit; hypergrammar is the looser setting (similarity-primary). |
| Filtration | Separation axioms in topology (T0, T1, T2, ...): progressive tightening of point-distinguishability. The ~ ⊃ ≡ ⊃ = filtration plays the analogous role in the hypergrammar relation hierarchy. |
