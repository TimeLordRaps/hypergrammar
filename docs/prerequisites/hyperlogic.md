# Hyperlogic

> **Chapter relationship:** This chapter presupposes [Three Relations and Filtration](three_relations_and_filtration.md) and [Hypernumber Theory](hypernumber_theory.md) (which established parallel failures of axioms under ~). It asks: what are truth values when the logic is built over ~ rather than =? Bridges to [Hypercomputability](hypercomputability.md), where the logic here determines which computational questions are decidable.

---

## What This Chapter Establishes

`FRAME` at the start: classical logic (propositional and predicate calculus) uses two truth values: True (1) and False (0), with the law of excluded middle (every proposition is either True or False, never neither), and the principle of non-contradiction (no proposition is both True and False). All of this presupposes = (binary assignment). `FORM` at the end: high-logic replaces binary truth with ~ truth-class membership; the law of excluded middle fails at the ~ level (FRAME: proposition not yet in either class); the principle of non-contradiction becomes productive (contradictions are revelatory frames, not eliminations); classical logic is the =-cross-section of hyperlogic.

---

## Classical Logic Recalled

A classical propositional logic has:
- **Truth values:** {0, 1}.
- **Law of excluded middle (LEM):** $P \vee \neg P = 1$ for all P.
- **Principle of non-contradiction (PNC):** $P \wedge \neg P = 0$ for all P.
- **Assignment:** every proposition P receives a unique truth value.

The combinatorial explosion: for n propositions, there are $2^n$ truth assignments. This is the origin of the SAT problem.

---

## ~-Truth Values

Hyperlogic defines three truth regions corresponding to the relation filtration:

| Truth value | Relation level | Meaning |
|---|---|---|
| **~-True** | P ~ True | P is similar to True — it is in the same continuation class; its truth is open (FRAME) |
| **≡-True** | P ≡ True | P is congruent to True — structurally the same outcome; strong evidence |
| **=-True** | P = True | P is equal to True — classical veridical assignment; form is closed (FORM) |

~-True is not "maybe True." It is: the derivation from P has not yet reached closure but has continuation capacity. It is a truth value in the same ~ class as True.

---

## Law of Excluded Middle Fails at ~ Level

At the ~ level, there exists a third truth region: propositions P where CC(P) > 0 but neither P ~ True nor P ~ False is established (the proposition is in a continuation state not yet resolved). This is the FRAME state from the formality closure protocol — it is not unknown; it is structurally unresolved.

**At the ~ level:** $\neg(P \vee \neg P)$ can be non-zero — there is a valid third position (FRAME: open continuation). LEM fails.

**At the = level:** Classical bivalence is recovered. FORM states have = assignments. LEM holds.

LEM's failure is not pathological. It is evidence that the ~ level is prior to classical logic's bivalence assumption: classical logic is what happens after all FRAMEs are resolved. Hyperlogic is what governs the resolution process.

---

## Contradictions as Revelatory Frames

The principle of non-contradiction states: $P \wedge \neg P = 0$ (a contradiction is False). In classical logic, from a contradiction, any proposition follows (ex falso quodlibet).

In hyperlogic: a contradiction $P \wedge \neg P$ at the ~ level is a **revelatory frame**. From AGENTS.md:

> A contradiction is not noise — it is a revelatory frame, not an error.

The contradiction reveals that P is at the intersection of two derivation paths with opposite ~-assignments. The value of the contradiction is: it locates a structural tension in the system that the system must resolve. This is not paraconsistency in the classical sense (tolerating contradictions) — it is a meta-level signal that the ~ classes of the two paths share continuation capacity that must be differentiated.

At the = level: after resolution, $P \wedge \neg P = 0$ as expected.

---

## Paraconsistency and Relevance

Classical logic permits explosion (from contradiction, derive anything). Hyperlogic blocks explosion because:
- The contradiction is contained within a ~ class.
- Derivation from a ~-contradiction requires specifying which continuation path resolves to True.
- Unresolved contradictions do not propagate — they become open frames.

This is relevance logic's intuition (Lewis, Anderson-Belnap) reconstructed from first principles: inference must be relevant to the truth class of the conclusion.

---

## Classical Logic as =-Cross-Section

At the = level:
- ~-True collapses to True; ~-False collapses to False.
- The FRAME region is empty (all propositions are FORM resolved).
- LEM holds.
- PNC holds and contradictions produce explosion.
- Truth assignment is binary: $\{0, 1\}$.

Classical propositional logic is the =-cross-section of hyperlogic.

---

## Summary Table

| Term | Definition established in this chapter |
|------|----------------------------------------|
| ~-truth, ≡-truth, =-truth | Three truth-value levels corresponding to relation filtration; = is classical True/False |
| LEM fails at ~ | Third region: FRAME propositions with CC>0 but unresolved; LEM holds only at = level |
| Revelatory contradiction | $P \wedge \neg P$ at ~ level = structural tension registering open frame, not explosion trigger |
| Classical logic | =-cross-section of hyperlogic; bivalence holds only after all FRAMEs are resolved |

---

## Open Frames

1. **Quantification in hyperlogic** (FRAME): the extension to predicate hyperlogic (∀, ∃ over ~-classes) requires a Tarskian semantics over Hv-domains. [Hypergrammar and Gödel](hypergrammar_and_godel.md) will build the formal system and run into Gödel. Closure criterion: [Hypergrammar and Gödel](hypergrammar_and_godel.md).

---

## Forward Dependencies

- **[Hypercomputability](hypercomputability.md):** Hypercomputability — which logical statements are decidable, and which are permanently FRAME?
- **[Hypergrammar and Gödel](hypergrammar_and_godel.md):** Hypergrammar and Gödel — the revelatory contradiction structure generalizes Gödel's construction.

---

## Deterministic scaffold

- Script: [`hyperlogic_scaffold.py`](./hyperlogic_scaffold.py)
- Artifact target: `./scaffolds/hyperlogic/`

---

## Legend

| Structural Term | Classical Cross-Reference |
|-----------------|--------------------------|
| Law of excluded middle | $P \vee \neg P$ holds in classical logic. Fails in intuitionistic logic (Brouwer, 1908) and three-valued logic (Łukasiewicz). Hyperlogic fails at ~ level for different reasons (continuation, not constructive undecidability). |
| Ex falso quodlibet | "From the false, anything follows." Classical logic's explosion principle — disabled in hyperlogic at ~ level. |
| Paraconsistency | Logical systems that tolerate contradictions without explosion. Priest (1979), da Costa. Hyperlogic arrives at the same result but via derivation structure, not axiom weakening. |
