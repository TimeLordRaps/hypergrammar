# hypergrammar

## First five minutes

This is the docs-first symbolic-library route through the `□` vocabulary.
Read the [learning path](docs/prerequisites/learning_path.md), inspect the
[interpreter guide](src/README.md), and consult [open frames](TIME.md) when a
proposed closure has not been established. The preprint and the repository's
broad self-verification thesis have distinct evidence boundaries. Related
routes are [Hypermath](https://github.com/TimeLordRaps/hypermath) for the
formal ground and [Grounded Hypercalculi](https://github.com/TimeLordRaps/grounded-hypercalculi)
for executable language and meta-calculus pathways; their results do not
automatically verify this thesis.

For the complete series, use the [foundations reader's map](https://github.com/TimeLordRaps/hyperethics/blob/main/docs/foundations_guide.md). It is a navigation guide, not a shared proof or endorsement.

**hypergrammar** is a docs-first, self-verifying symbolic library project.

The repository is organized so that conceptual foundations are readable first, executable artifacts are inspectable second, and validation outputs are reproducible from source trails.

## Place in the hyperfield

Hypergrammar is one field of the [hyperfields](https://github.com/TimeLordRaps/hyperfields) ecosystem. The placement below is Tyler Roost's declaration of 2026-10-22, recorded in the hub's [foundation architecture](https://github.com/TimeLordRaps/hyperfields/blob/main/docs/FOUNDATION_ARCHITECTURE.md). It is declared, not proved here.

- **Stage 6, "from all of those."** Stage 0 is `hypermath` and `hyperlogic`. Stages 1 to 5 run from `hypertopology` and `hypergeometry` through physics, ethics and probability to `hyperobjectivity` and `hypersubjectivity`. Hypergrammar becomes available once those are, then come `hyperchemistry` and `hyperbiology` (stage 7) and `grounded-hypercalculi` and `grounded-hyperset-theory` (stage 8). The order is availability, what can be built on what. It does not rank one field above another.
- **Questions it answers: what and how.** The hub registers it as a formative, communicative field, the one for forming and relating expressions across the ecosystem.
- **Cited, not imported.** No code here imports another field, and every edge from hypergrammar in the family graph is a citation: `hypermath`, `hyperlogic`, `hyperethics`, `hyperphysics`, `hyperstratum`, `metamathethicology`, `ordinatics`, `grounded-hypercalculi` and `grounded-hyperset-theory`.
- **What it is.** Tyler Roost's declaration of 2026-10-29: the hypercomputational grammar of functional logics, a metagrammar for metalogics whose first priority is the interconnection of their meta-representations. It is declared, not proved here. The closest written design is [DEFINITIONAL_SPACE.md](DEFINITIONAL_SPACE.md), and [src/README.md](src/README.md#the-definitional-space) describes the part of it that is built: positions, signatures, folds, warrants and three checks. The judgement, height, field and reference primitives are not.
- **An earlier meaning of the name.** "Hypergrammar" first named the system that became hypermath, once numbers entered and the ordinal mechanics of the ground derivation needed mathematics to state. `AGENTS.md`, `PAPER.md` and the curriculum (April 2026) were written under that meaning and are kept as written, and which chapters belong to which meaning has not been sorted. `DEFINITIONAL_SPACE.md` (2026-09-22) describes a space with no ground. [TIME.md](TIME.md) frames 67 to 71 record where these differ from each other and from the placement above, and which of them wait on the author.

## Preprint

[`PAPER.md`](PAPER.md) is the manuscript: abstract, fifteen sections, a Legend, References and two appendices. Section 13, [Open Frames](PAPER.md#13-open-frames), lists what the system does not yet close.

It is **Markdown only**. There is no LaTeX source and no PDF, so unlike the manuscripts in `hypermath`, `ordinatics`, `grounded-hypercalculi` and `grounded-hyperset-theory` it is not yet in a form a preprint server accepts or a bibliography can cite by page. Producing one is open work.

## Runtime portability + minimal setup policy

This repository follows a cross-platform execution contract:

- It must run natively on Windows machines.
- It must also be validated in minimal Linux Dockerization.
- Setup should be minimized in both paths (prefer shortest reproducible bootstrap).

## Docs-first ideal

This repository is intentionally built as **theory -> scaffold -> execution -> validation**:

1. Learn the conceptual progression in `docs/prerequisites/`.
2. Inspect generated scaffolds and visualizations to see each layer operationalized.
3. Run the interpreter in `src/` against canonical examples and real Metamath slices.
4. Verify claims via machine-readable metadata and source-trail links.

If you only read one file first, start here:

- [`docs/prerequisites/learning_path.md`](docs/prerequisites/learning_path.md)

## Repository map

- [`docs/prerequisites/`](docs/prerequisites/) — docs-first curriculum (unnumbered chapters, indexed in [`docs/prerequisites/README.md`](docs/prerequisites/README.md)), scaffolds, and visualizers.
- [`src/`](src/) — executable interpreter package and examples.
- [`src/README.md`](src/README.md) — detailed interpreter + Metamath validation behavior.
- [`AGENTS.md`](AGENTS.md) — agent-facing behavior and conceptual contract.
- [`HUMANS.md`](HUMANS.md) — human-facing companion document.
- [`TIME.md`](TIME.md) — open frame & contradiction register.

## Reading path

- [`learning_path.md`](docs/prerequisites/learning_path.md)
- [`grammar_fundamentals.md`](docs/prerequisites/grammar_fundamentals.md)
- [`chomsky_hierarchy.md`](docs/prerequisites/chomsky_hierarchy.md)
- [`hyper_inversion.md`](docs/prerequisites/hyper_inversion.md)
- [`degrees_of_freedom.md`](docs/prerequisites/degrees_of_freedom.md)
- [`recursive_now_frame.md`](docs/prerequisites/recursive_now_frame.md)
- [`recursive_now_frame_expanded.md`](docs/prerequisites/recursive_now_frame_expanded.md)
- [`transframe_ontology.md`](docs/prerequisites/transframe_ontology.md)
- [`corrective_time_syntropy.md`](docs/prerequisites/corrective_time_syntropy.md)
- [`mensaclaused_metaretrocausality.md`](docs/prerequisites/mensaclaused_metaretrocausality.md)
- [`necessity_constraint_form.md`](docs/prerequisites/necessity_constraint_form.md)
- [`fractal_hypergrammar_compression.md`](docs/prerequisites/fractal_hypergrammar_compression.md)
- `consolidative_recurrence.md`
- [`geometry.md`](docs/prerequisites/geometry.md)
- [`meta_geometry.md`](docs/prerequisites/meta_geometry.md)
- [`philosophy.md`](docs/prerequisites/philosophy.md)
- [`meta_philosophy.md`](docs/prerequisites/meta_philosophy.md)
- [`geometric_philosophic_connectome.md`](docs/prerequisites/geometric_philosophic_connectome.md)
- [`topology.md`](docs/prerequisites/topology.md)
- [`meta_topologies.md`](docs/prerequisites/meta_topologies.md)
- [`meta_closure.md`](docs/prerequisites/meta_closure.md)
- [`hypertopologies.md`](docs/prerequisites/hypertopologies.md)

## Interpreter and validation

The interpreter currently validates grammar/metagrammar/metametagrammar specs and includes a hardened Metamath pathway:

- proof-segment structure checks
- disjoint-variable discipline checks
- theorem-label linkage checks
- compressed payload label-index expansion checks
- stack-level proof-step execution checks (substitution + final result-shape)

See full operational details in [`src/README.md`](src/README.md).

## Publication posture

This repo is meant to be consumable publicly:

- conceptual docs are first-class artifacts,
- executable checks are explicit and reproducible,
- source-trail accountability is embedded in generated metadata.

That combination is the baseline publication contract for hypergrammar.

[![Sponsor TimeLordRaps](https://img.shields.io/badge/Sponsor-TimeLordRaps-ea4aaa?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/TimeLordRaps)
