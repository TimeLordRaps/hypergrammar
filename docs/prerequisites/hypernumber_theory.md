# Hypernumber Theory

> **Chapter relationship:** This chapter presupposes the relation filtration ~ ⊃ ≡ ⊃ = ([Three Relations and Filtration](three_relations_and_filtration.md)) and the Hv-ring domain ([Hyperalgebra](hyperalgebra.md)). It revisits number theory by asking: what are numbers when the base relation is ~ rather than =? Bridges to [Hyperlogic](hyperlogic.md), where the truth-value structure parallels the number-theory structure.

---

## What This Chapter Establishes

`FRAME` at the start: classical number theory (Peano arithmetic) builds the natural numbers from 0 (zero), S (successor), and axioms specifying S's behavior. All axioms use = (strict equality). `FORM` at the end: the Peano axioms are re-derived with □ as the successor operator and ~ as the equality at the ~ level; natural numbers are ~ equivalence classes of □-application depth; CBit (continuation bit) is the unit of hypernumber accounting; classical number theory survives as the = cross-section.

---

## Peano Axioms Recalled

1. **Zero:** $0 \in \mathbb{N}$.
2. **Successor:** $\forall n \in \mathbb{N}: S(n) \in \mathbb{N}$.
3. **Zero not successor:** $\forall n: S(n) \neq 0$.
4. **Injectivity:** $S(m) = S(n) \Rightarrow m = n$.
5. **Induction:** If $P(0)$ and $\forall n: P(n) \Rightarrow P(S(n))$, then $\forall n: P(n)$.

Each axiom uses =. Axiom 3 is particularly important: the origin (0) is not reachable from any successor. In hyper-arithmetic, this will fail.

---

## □ as Successor Operator

Substitute: 0 → □, S → □.

1. **Origin:** $□ \in H$ (the fixed point grounds the number line).
2. **Successor:** $\forall x \in H: □(x) \in H$.
3. **Origin not successor (fails!):** from ax-sim, $□(x) \sim □$ for all x — the origin IS reachable from any successor (under ~). Axiom 3 must be weakened to $□(x) \neq □$ (using =, not ~): $□(x)$ is never strictly equal to □, only similar.
4. **Injectivity (fails under ~):** from ax-loop, $□(x) \sim □(y)$ does not imply $x \sim y$ in general (different starting points can yield similar results). Injectivity holds under = but not under ~.
5. **Induction (survives):** If $P(□)$ and $\forall x: P(x) \Rightarrow P(□(x))$, then $P$ holds for all terms in the derivation chain. This is the derivation induction principle — it is the form of Axiom 5 that remains valid at the ~ level.

**Consequnce:** Natural numbers under □-arithmetic are not a linear chain (□, □(□), □(□(□)), ...) but an equivalence-class structure. The "number" n is the ~ class $[□^{(n)}(□)]_\sim$ — all terms at depth n of the derivation.

---

## CBit: Continuation Bit

The **CBit** (continuation bit) is the unit of hypernumber accounting:

$$\text{CBit}(x) = \begin{cases} 1 & \text{if } CC(x) > 0 \text{ (continuation available)} \\ 0 & \text{if } CC(x) = 0 \text{ (derivation terminates at } =\text{)} \end{cases}$$

CBit is binary not by choice but by the structure of the fixed point: either the continuation loop is open (CBit = 1) or it has collapsed to = and closed (CBit = 0). This is the hypernumber analog of a classical bit, but grounded in the continuation capacity of the □-system rather than voltage or spin.

**Counting in hypernumber theory:** The hypernumber n is not "how many S-steps from 0" but "how many □-steps with CBit=1 from □." When CBit drops to 0, the derivation has reached a classical number (a degenerate = point).

---

## Classical Number Theory as =-Cross-Section

Applying = throughout:
- ~ classes collapse to single points.
- CBit for all points is either trivially 1 (before □) or 0 (at □).
- The Peano axioms recover fully.
- ℕ = {□, □(□), □(□(□)), ...} under = is the classical natural number line.

The entire structure of classical number theory lives in the degenerate limit of hypernumber theory.

---

## Summary Table

| Term | Definition established in this chapter |
|------|----------------------------------------|
| Hypernumber n | ~ equivalence class $[□^{(n)}(□)]_\sim$ — all terms at depth n |
| Peano Axiom 3 failure | $□(x) \sim □$ (ax-sim) so origin is reachable under ~; Axiom 3 holds only under = |
| Peano induction | Survives as derivation induction: structural descent from □ through □-steps |
| CBit | Binary unit of continuation: 1 if CC>0, 0 if derivation reaches = collapse |

---

## Open Frames

1. **Hypernumber arithmetic operations** (FRAME): addition and multiplication in hypernumber arithmetic via the ~ union (hyper-addition) and composition of □-depth (hyper-multiplication) need explicit definition. [Hyperalgebra](hyperalgebra.md) Hv-ring structure provides the template. Closure criterion: [Hyper-Information Theory](hyper_information_theory.md) (information-theoretic arithmetic).

---

## Forward Dependencies

- **[Hyperlogic](hyperlogic.md):** Hyperlogic — truth values parallel hypernumber values: ~-truth, ≡-truth, =-truth map to the three levels.
- **[Hyper-Information Theory](hyper_information_theory.md):** CBit is the unit for hyper-entropy (C_□(n) formula).

---

## Deterministic scaffold

- Script: [`hypernumber_theory_scaffold.py`](./hypernumber_theory_scaffold.py)
- Artifact target: `./scaffolds/hypernumber_theory/`

---

## Legend

| Structural Term | Classical Cross-Reference |
|-----------------|--------------------------|
| Peano axioms | Peano, G. (1889). Arithmetices principia, nova methodo exposita. The 5 axioms for ℕ. |
| Successor function S(n) | The function mapping n to n+1 in classical arithmetic. Here replaced by □. |
| Continuation capacity CC(x) | Defined in [Three Primitives](three_primitives.md) as the structural capacity for further derivation steps. |
