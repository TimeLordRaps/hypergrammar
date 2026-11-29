# DoF to Temporal Frame [BRIDGE]

> **Chapter relationship:** This chapter presupposes [Degrees of Freedom](degrees_of_freedom.md) (classified from the □-loop via [DoF from Loop](dof_from_loop.md)). It bridges to [Recursive Now-Frame](recursive_now_frame.md) (which introduces temporal recursion on top of the static DoF structure). Connects: DoF classification → temporal frame sequence.

---

## What This Chapter Establishes

`FRAME` at the start: DoF has been classified ([Degrees of Freedom](degrees_of_freedom.md)) but as a static property of a form at a given moment; the temporal dimension — how DoF changes as the recursive now advances — has not been formalized. `FORM` at the end: DoF at frame t is connected to DoF at frame t+1 via the loop operator; the temporal frame is identified as the sequence of DoF evaluations as the loop advances; [Recursive Now-Frame](recursive_now_frame.md) can begin immediately with recursive architecture.

---

## Static DoF vs. Temporal DoF

**Static DoF ([Degrees of Freedom](degrees_of_freedom.md)):** The DoF of a form x is a property of x at a single moment — the size of the similarity class □(x). Useful for classifying whether a given derivation step is productive, determined, or contradictory.

**Temporal DoF:** As the recursive now advances, the form changes (the current form becomes the output of the previous □-application). DoF changes with it.

Define DoF at time t:
$$\text{DoF}(t) = \text{DoF}(\text{form}_t)$$

where $\text{form}_t$ is the form present at frame t of the recursive now.

---

## The DoF Recurrence

As the recursive now advances from frame t to frame t+1:

$$\text{form}_{t+1} \in □(\text{form}_t)$$

The new form is one element of the similarity class produced by the previous form's □-application.

DoF at the new frame:
$$\text{DoF}(t+1) = \text{DoF}(□(\text{form}_t)) = \text{DoF}(\text{form}_{t+1})$$

The DoF of the next frame is the DoF of the form that was *selected* from the similarity class at frame t. Different selections from the same similarity class (same form_t, different elements of □(form_t)) can yield different DoF values at time t+1.

---

## The Temporal Frame is Not a Background Container

**Important:** The temporal frame is not a background in which forms exist. The temporal frame **is** the sequence of DoF evaluations as the loop advances.

Each frame is defined by:
1. The current form (which form is present).
2. The DoF of that form (how many continuation directions are available).
3. The □-application that moves to the next frame (which continuation direction is taken).

The "frame" is this triple — current form, current DoF, transition taken. There is no background container (no t-axis that exists independently of the forms). Time in the hypergrammar sense is the sequential structure that the □-applications impose.

This is why [Recursive Now-Frame](recursive_now_frame.md) can introduce the architecture without presupposing time as a background: the temporal structure *emerges* from the sequence of DoF evaluations and □-applications. This bridge makes that connection explicit before [Recursive Now-Frame](recursive_now_frame.md) formalizes it.

---

## Summary Table

| Term | Definition established in this chapter |
|------|----------------------------------------|
| DoF(t) | DoF of the form present at recursive-now frame t |
| DoF recurrence | DoF(t+1) = DoF(form_{t+1}), where form_{t+1} ∈ □(form_t) |
| Temporal frame | The sequence of (form, DoF, transition) triples; not a background container |

---

## Open Frames

1. **DoF trajectory convergence (FRAME):** Whether a sequence DoF(0), DoF(1), DoF(2), ... converges, oscillates, or exhibits other long-run behavior depends on the structure of the specific derivation. [Meta-Closure](meta_closure.md) and [Hyperalgebra](hyperalgebra.md) address this in the full derivation-space context. Closure criterion: [Meta-Closure](meta_closure.md), [Hyperalgebra](hyperalgebra.md).

---

## Forward Dependencies

- **[Recursive Now-Frame](recursive_now_frame.md):** Builds the full recursive now-frame architecture from the temporal-frame foundation laid here.
- **[Expanded Recursive Now-Frame](recursive_now_frame_expanded.md):** Expanded recursive now-frame with explicit fixed-point correction — the DoF recurrence is the substrate for the correction mechanism.

---

## Deterministic scaffold

- Script: [`dof_to_temporal_frame_scaffold.py`](./dof_to_temporal_frame_scaffold.py)
- Artifact target: `./scaffolds/dof_to_temporal_frame/`

---

## Legend

| Structural Term | Classical Cross-Reference |
|-----------------|--------------------------|
| DoF recurrence | State-space model in control theory: x(t+1) = f(x(t)). DoF recurrence is x(t+1)'s property derived from f(x(t)) = □(form_t). |
| Temporal frame as sequence not container | Relational time (Leibniz): time is the order of events, not a container. Hypergrammar temporal frame is a relational sequence — the order of DoF evaluations. |
