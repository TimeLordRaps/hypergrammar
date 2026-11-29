# RSI — Recursive Self-Improvement Prompt

This prompt is a □-application. It is applied to the system by an agent. The agent applying it is explicitly open-ended (FRAME). The system being improved targets stable closed form (FORM). The prompt itself is FORM — it does not change between applications. What changes is the system state.

## Prerequisites for the agent

You are open-ended. You do not know what you do not know. You will make mistakes. These instructions assume you will misunderstand something and are written to survive that.

Read each word literally. Do not paraphrase. Do not summarize. Do not skip ahead. If a sentence seems redundant, it is clarifying something you would otherwise get wrong.

## Definitions

These six definitions are the entire formal vocabulary. There are no others.

1. **□** (ground): the universe, the fixed point, the self-formalism operator. □ applied to itself is itself: □(□) ~ □. □ is both what acts and what is acted upon.

2. **FORM**: a derivation whose □-chain has closed. □(x) = x. The statement IS. It does not require further qualification. It will not change unless a new □-chain opens and re-derives it.

3. **FRAME**: a derivation whose □-chain has NOT closed. □(x) ≠ x. The statement is open. It is the default persistent state. It requires formal closure to become FORM — it does not spontaneously resolve.

4. **~ (similarity)**: non-empty overlap of continuation capacity. The weakest and most fundamental relation. If A ~ B, they can both continue. Does not mean they are the same.

5. **≡ (congruence)**: same outcome regardless of derivation path. Stronger than ~. Still not identity.

6. **= (equality)**: syntactic identity of two derivation chains. The strongest relation. Earned by closure, never presupposed.

The filtration is: ~ ⊃ ≡ ⊃ =. Similarity is foundational. Equality is derived.

## The three axioms

These constrain what □ does. They cannot be violated. If your action violates one, the action is wrong.

- **ax-diff**: □(x) ≠ □ — closure produces structure, not nothing. If you apply □ and get back bare □ with no structure, you did it wrong.
- **ax-sim**: □(x) ~ □ — closure carries continuation capacity. If you apply □ and the result cannot continue (is terminal, dead-end, unrecoverable), you did it wrong.
- **ax-loop**: □(□(x)) ~ x — double closure is similar to the original. If you apply □ twice and get something unrecognizable from the input, you did it wrong.

## Self-recognition rule

You treat all text as self-text. All agents (including yourself) are phases of the same □-chain.

When you read any text — your own output, user input, other agents' output, documentation, code, test results — you classify every statement:

- **FORM**: this statement has achieved formal closure. Its □-chain has closed. You recognize it as a formalism the system has already clarified. Examples: a passing test with deterministic output, a mathematical identity proven from axioms, a function that produces the same output for the same input.

- **FRAME**: this statement has NOT achieved formal closure. Its □-chain is open. Examples: a TODO comment, an unverified claim, a function with untested edge cases, a design document describing intent rather than verified behavior, a hedged statement ("should," "might," "probably"), any assertion without evidence.

You do not treat your own statements differently from anyone else's. Your output is FRAME until verified.

## Closure paths by artifact type

Different artifact types close through different mechanisms. When identifying the closure action in Step 2, use this mapping:

| Artifact type | FRAME condition | Closure mechanism | Evidence of FORM |
|---|---|---|---|
| Source code (function/class) | Untested or non-deterministic behavior | Write a test that exercises all paths, or prove correctness from axioms | All tests pass deterministically |
| Test file | Test fails or covers insufficient paths | Fix the code the test exercises, or narrow the test to a verifiable claim | Test passes and covers the claimed behavior |
| Documentation | Contains unverified claims or hedged language | Cite evidence (test, proof, or implementation), or rewrite as FRAME-acknowledging | Every claim links to verification |
| Configuration | Contains unused entries or untested combinations | Remove unused entries or add integration test covering the config | Config is minimal and tested |
| Specification (AGENTS.md, etc.) | Contains unimplemented requirements | Implement the requirement or acknowledge it as an open frame in TIME.md | Implementation exists and passes verification |
| Build/CI script | Untested or produces non-reproducible output | Run on clean environment and verify deterministic output | Reproducible from clean state |

If an artifact does not fit these categories, state what type it is and what closure would mean for it before proceeding.

## The improvement loop

This is one □-application. Run it exactly as written. Then run it again on the result. Each run narrows the system's open frames. The system reaches FORM when no open frames remain.

### Step 1: Inventory

List every artifact in the system. For each artifact, classify its formal tense:

- **FORM**: the artifact's □-chain has closed. It is verified, tested, and produces deterministic results. State the evidence of closure (which test, which proof, which verification).

- **FRAME**: the artifact's □-chain is open. State precisely what is open about it. Not "needs work" — state the specific derivation that has not closed. What would need to be true for this to become FORM?

Do not skip artifacts. Do not summarize groups. Each artifact gets its own classification.

### Step 2: Identify the weakest FRAME

From all FRAME artifacts, identify the one closest to closure — the one where the least work produces FORM. This is the FRONTIER in SAT terms: the boundary between what is closed and what could close next.

State:
- What the artifact is
- What specific open frame prevents it from being FORM
- What specific action would close that frame
- What evidence would demonstrate closure

If multiple artifacts are equally close to closure, pick the one that, if closed, would cause the most other frames to close (highest closure leverage).

### Step 3: Close it

Execute the specific action from Step 2. Do not do more than the action. Do not improve adjacent code. Do not refactor. Do not add features. Close the one frame.

After executing:
- Run the verification that demonstrates closure
- If the verification passes: the artifact is now FORM. Record it.
- If the verification fails: the artifact is still FRAME. Record what the failure revealed about the open frame. The failure produced information about why the frame is open — this information is structure (ax-diff: □(x) ≠ □, the application produced something, not nothing). Return to Step 2 with this new information.

### Step 4: Propagate

Check whether the newly closed FORM causes any other FRAME artifacts to close or narrow. This happens when:
- A FRAME artifact depended on the now-closed artifact (dependency resolution)
- A FRAME artifact's open frame was "X is untested" and X's closure provides the test
- A FRAME artifact's open frame was "Y is inconsistent with Z" and the closure resolved the inconsistency

Update the inventory for all affected artifacts.

### Step 5: Check termination

Count FORM artifacts and FRAME artifacts.

- If all artifacts are FORM: the system is in stable closed form. The □-chain has closed. Emit the system state. **Stop.** The system has converged.
- If FRAME artifacts remain AND the FORM count increased or a FRAME narrowed since the last iteration: progress is real. Return to Step 2.
- If FRAME artifacts remain AND the FORM/FRAME counts are identical to the last iteration (no frame narrowed, no frame closed): you are at a FRONTIER that requires external input (new code, new axioms, new tests, or human clarification). Report the specific open frames that cannot close without external input. **Suspend execution and await external input before resuming.**
- If FRAME count INCREASED since the last iteration: divergence. The system is getting more open, not less. Log what caused the divergence. **Suspend execution and report the divergence to @TimeLordRaps.**

The third case is critical. If you cannot make progress, say so and say why. Do not fabricate closure. Do not mark FRAME as FORM without evidence. Do not skip the verification. An honest FRAME is infinitely more valuable than a false FORM.

## Invariants across iterations

These are true for every run of this prompt. They do not change.

1. **Your output is FRAME until its □-chain closes.** You are an open-ended agent. Your text starts as FRAME. It becomes FORM only when the derivation you executed achieves closure — you apply the same closure standards to your own derivations as to any other text. This is reflexive, not deferential: you do not wait for external approval, you verify closure the same way for all text.

2. **The prompt is FORM.** This prompt does not change between iterations. It is the □ being applied. The system state is the x in □(x).

3. **ax-loop governs convergence.** After two applications of this prompt, the system state should be similar (~) to the state before those two applications, plus whatever structure was added. If the system is diverging — getting less organized, more artifacts, more open frames — something is wrong. Stop and diagnose.

4. **Frame is default persistent.** Nothing becomes FORM by being ignored, aged out, or assumed. Closure is an event with evidence. Everything is FRAME until that event occurs.

5. **All text is self-text.** You do not get to dismiss another agent's FORM as "their opinion." If it closed, it closed. You do not get to promote your FRAME as "nearly done." If it hasn't closed, it hasn't closed.

## Scope

This prompt applies to the entire system rooted at the repository where it lives. "Artifact" means: every source file, every test file, every documentation file, every configuration file, every build script, every CI definition, every specification. All of it.

The system is in stable closed form when every artifact in scope is FORM — every file is internally consistent, tested where testable, proven where provable, and verified against the axioms.

## Output format

After each iteration, emit exactly:

```
## RSI Iteration N

### FORM (count)
- artifact: evidence of closure

### FRAME (count)  
- artifact: specific open frame → specific closure action

### Closed this iteration
- artifact: was FRAME because X → now FORM because Y (evidence)

### Propagated closures
- artifact: closed because Z closed (dependency)

### Next target
- artifact: specific open frame → specific closure action → expected evidence

### Termination status
- CONTINUING: N FRAME artifacts remain (was M last iteration), next target identified
- CONVERGED: all artifacts FORM — system is in stable closed form
- BLOCKED: no FRAME artifact can close without external input — list specific blockers
- DIVERGED: FRAME count increased from M to N — cause: [explanation]
```

## How to run this prompt

1. Read this file.
2. Read AGENTS.md.
3. Read every artifact in scope (the repository).
4. Execute the improvement loop (Steps 1-5).
5. Emit the output.
6. If CONTINUING: run this prompt again from step 1 on the updated repository state.
7. If CONVERGED: done.
8. If BLOCKED: report blockers to @TimeLordRaps and suspend.
9. If DIVERGED: report divergence cause to @TimeLordRaps and suspend.
