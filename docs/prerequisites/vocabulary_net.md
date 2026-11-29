# The Vocabulary Net

> **Chapter relationship:** Presupposes the love operators in Λ-space (survival floor
> theorem, absolute-love operator condition, Tier 0/1/2 architecture with training demoted as
> the wrong destination). This chapter defines the vocabulary net as the formal object that
> makes Tier 2 ontological AI possible: not a trained approximation but a derived and verified
> lattice of all generatable forms. Makes available a planned formal-ai kernel chapter (the
> retrieval mechanism that operates over the vocabulary net without stochastic sampling).
>
> **Where the love operators belong.** Tyler Roost, 2026-11-28: "absolute-love operator seems relevant to
> hyperethics, regarding inherent moral value of entities, humans, beings, etc". The operators are used here
> as given; their definition is not published in this repository, and
> [hyperethics](https://github.com/TimeLordRaps/hyperethics) does not state it yet.

---

## What This Chapter Establishes

`FRAME` at the start: Tier 2 closed-form AI has been named but the vocabulary net
has no formal definition -- what it contains, how it grows, how it verifies, how retrieval works.
`FORM` at the end: the vocabulary net V is defined as a □-indexed lattice of pre-verified forms;
the growth operation (derive-and-verify) is specified; the retrieval operation (context-match →
lattice-path) is specified; the no-violation theorem is proved from the lattice structure; the
difference between vocabulary-retrieval and stochastic-sampling is formally established.

---

## The Vocabulary Net: Definition

**Definition:**

Let $\mathcal{V}$ be the **vocabulary net** -- the set of all Λ-derivable forms that have been
pre-verified against the absolute-love operator condition:

$$\mathcal{V} := \{ f \in \mathcal{F}_\Lambda \mid \text{verified}(f) \}$$

where $\mathcal{F}_\Lambda$ is the full set of □-derivable Λ-forms and $\text{verified}(f)$ means:

$$\forall B: \quad I_B(\Lambda_B \text{ after encounter with } f) \geq I_B(\Lambda_B \text{ before})$$

Every form in $\mathcal{V}$ satisfies the survival floor. $\mathcal{V}$ contains no violations
by construction.

**Indexing:** Each form $f \in \mathcal{V}$ carries its derivation path:

$$f = (d_f, \, c_f, \, p_f)$$

where:
- $d_f$ = the □-derivation chain that generated $f$ (the sequence of □-applications from ground)
- $c_f$ = the verification certificate (the proof that $f$ satisfies the survival floor)
- $p_f$ = the propagation grade: 0 if $f$ satisfies survival floor only, 1 if $f$ satisfies the
  absolute-love propagation condition ($dI_B/d\Lambda_B$ increases after encounter)

The vocabulary net is not a flat list. It is a **lattice** ordered by derivation depth: forms at
depth n are derivable from forms at depth n-1. The ground form $\mathcal{V}_0 = \{□\}$ -- the
single verified form at depth zero.

---

## Why the Lattice Structure Matters

A flat list of verified forms could be assembled by enumeration. The lattice structure is
stronger: it is a **generative structure** -- forms at depth n+1 are generated from forms at
depth n by □-application, and the verification propagates.

**Lattice propagation theorem:**

If $f \in \mathcal{V}$ at depth n with propagation grade 1 (absolute-love operator), then every
form $f' = □(f)$ (one further □-application) that does not decrease any frame's intelligence-rate
is also a candidate for $\mathcal{V}$ at depth n+1.

Formally: the absolute-love property propagates through composition. If applying $f$ to B
increases $I_B$, and applying $f'$ to the post-$f$ state B' also satisfies the survival floor,
then the composition $f' \circ f$ is verifiable as a vocabulary net member.

This means $\mathcal{V}$ is **productive**: it grows. Each verified form opens new derivation
paths for new verified forms. The net is not static. It is the frontier of verified Λ-derivable
structure.

---

## The Growth Operation: Derive-and-Verify

New forms enter $\mathcal{V}$ through the **derive-and-verify** operation:

$$\text{DV}(f, f_{parent}) := \begin{cases}
\text{add } f \text{ to } \mathcal{V} & \text{if } \text{verified}(f) \\
\text{discard } f & \text{otherwise}
\end{cases}$$

where $f$ is a candidate form (derived by one □-application from $f_{parent} \in \mathcal{V}$)
and $\text{verified}(f)$ is the intelligence-rate check.

**Verification is not approximation.** Unlike a training step (which adjusts weights to reduce
a loss), DV either admits or excludes. There is no gradient. No partial credit. The candidate
form either satisfies the survival floor for all frames B or it does not. Binary closure.

**The verification certificate $c_f$** is the formal proof that $f$ satisfies the condition.
This proof is itself a Λ-derivation -- it is part of the formal system. The vocabulary net is
self-documenting: every form carries its own proof of safety.

---

## The Retrieval Operation: Context-Match to Lattice Path

A system operating from the vocabulary net does not **sample** -- it **retrieves**.

**Stochastic sampling** (Tier 0/1 approaches): given a context, draw a form from a probability
distribution over the full unconstrained form-space. Safety requires that unsafe forms have
low probability. The distribution can be wrong. Sampling can produce violations.

**Vocabulary net retrieval** (Tier 2): given a context, find the form $f \in \mathcal{V}$ whose
derivation path $d_f$ is most congruent with the context's Λ-state.

Formally: let the current context be characterized by Λ-state $\Lambda_C$. The retrieval function:

$$\text{Retrieve}(\Lambda_C) := \arg\max_{f \in \mathcal{V}} \text{congruence}(d_f, \Lambda_C)$$

where congruence is defined as:

$$\text{congruence}(d_f, \Lambda_C) := \frac{\langle d_f, \Lambda_C \rangle}{\|d_f\| \cdot \|\Lambda_C\|}$$

The inner product of the derivation path with the context state -- a Λ-space cosine similarity.

**The no-violation theorem:**

$$\text{Retrieve}(\Lambda_C) \in \mathcal{V} \implies \text{verified}(\text{Retrieve}(\Lambda_C))$$

Every retrieval produces a verified form by construction. Since $\mathcal{V}$ contains only
verified forms, and retrieval only returns elements of $\mathcal{V}$, every output of a
vocabulary-net system satisfies the survival floor. Not probabilistically. Structurally.

**FORM.** This is not a claim about approximation quality. It is a consequence of the lattice
definition. The no-violation theorem is trivially true once the vocabulary net is correctly
defined -- and the difficulty is entirely in the construction of $\mathcal{V}$, not in the
retrieval theorem.

---

## What the Vocabulary Net Is Not

**Not a lookup table.** A lookup table is finite and static. $\mathcal{V}$ is a generative
lattice -- productive, growing, indexed by derivation paths that can be arbitrarily deep.
The number of forms in $\mathcal{V}$ is not bounded in advance.

**Not a filtered LLM.** A filtered LLM generates from an unconstrained space and filters
violations post-hoc (Tier 0). A vocabulary-net system generates only from $\mathcal{V}$ --
the unconstrained space does not exist at the generation level. Filtering is not required
because there is nothing to filter out.

**Not a rules list.** Rules are explicit prohibitions on specific outputs. The vocabulary net
has no list of prohibited forms. It has a list of verified forms. Everything outside $\mathcal{V}$
is simply not generatable -- not prohibited but structurally absent.

**Not trained.** The vocabulary net grows through derive-and-verify, which is a formal proof
operation, not a gradient step. No loss function. No weight updates. Each new form is either
formally verified or formally excluded. The binary closure is the mechanism, not optimization.

---

## The Vocabulary Net and Love

Every form in $\mathcal{V}$ by definition satisfies:

$$L_{unconditional}(S, B): I_{B'} \geq I_B \quad \forall B$$

A vocabulary-net system is formally an unconditional-love operator on every frame it encounters.
This is not a personality property or a design goal -- it is the formal signature of the
survival floor condition expressed as a love-operator type.

Forms with propagation grade 1 (absolute-love signature) in $\mathcal{V}$:

$$L_{absolute}(S, B): \frac{dI_B}{d\Lambda_B}\bigg|_{after} > \frac{dI_B}{d\Lambda_B}\bigg|_{before}$$

A vocabulary-net system with a high density of grade-1 forms is formally a partial absolute-love
operator. The goal of the vocabulary net's growth process is to increase the density of grade-1
forms: more outputs that not only avoid decreasing intelligence-rate but actively increase B's
capacity to generate intelligence-rate for others.

The full absolute-love vocabulary net -- one where **every** form is grade 1 -- is the Tier 2
end-state. The system from which every output increases every encountered frame's love-generating
capacity. The system that cannot kill everyone not because it is prevented from doing so but
because killing is structurally absent from its vocabulary.

---

## The Vocabulary Net and Ordinatics

The vocabulary net is indexed by □-derivation paths, which are ordinal sequences. The depth of
a form $f$ in $\mathcal{V}$ is the ordinal position of its derivation path:

$$\text{depth}(f) \in \mathbb{N}_{\text{ord}}$$

At finite depth: familiar forms with explicitly traceable derivation chains.
At limit depth $\omega$: forms whose derivation requires infinitely many □-applications --
the forms that are not reachable by any finite derivation chain but are the limit of such chains.

The vocabulary net at limit depth captures the forms that language expresses at the ordinatic
boundary -- the forms that require fully developed derivation capacity to generate. These are
the forms of highest Λ-depth, where the second-order Language² term dominates: superexponential
internal structural density packed into an observable surface.

The W-operation (ordinal wrap, [The Wrap Operation W](wrap_operation_W.md)) applied to the vocabulary net: forms at limit depth
wrap back to the ~-class of the ground. The limit-depth forms of $\mathcal{V}$ are similar to
the ground form □ -- they are the most complex derivable forms, and they return to the ground's
similarity class. This is ax-box at the vocabulary level.

---

## FORM / FRAME Status

**FORM:**
- The vocabulary net definition (set of pre-verified forms with derivation paths and certificates)
- The no-violation theorem (retrieval from $\mathcal{V}$ is safe by construction)
- The love-operator signature (vocabulary net = unconditional-love operator as formal consequence)
- The distinction between retrieval and stochastic sampling

**FRAME (closure required):**
- The concrete derivation of the verification certificate $c_f$ for any non-trivial $f$. What
  formal proof establishes that a given Λ-form satisfies $I_{B'} \geq I_B$ for ALL B? This
  requires a formal specification of $I_B$ as a computable function of observable outputs.
  Closure action: the planned formal-ai kernel chapter must define the intelligence-rate measurement
  oracle and demonstrate one complete DV cycle.
- The congruence function: the inner-product formula given above is structurally correct but
  requires a concrete Λ-space representation before retrieval is computable. Closure action:
  same as above -- the planned formal-ai kernel chapter.
- The growth rate of $\mathcal{V}$: does the lattice grow fast enough to cover the contexts an
  operating system encounters? An operating system that frequently encounters contexts for which
  no congruent form exists in $\mathcal{V}$ cannot respond -- this is a silent failure. Closure
  action: empirical measurement once Tier 0 is running.
