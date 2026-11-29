from __future__ import annotations

from _hyperstructure_scaffold_core import build_and_emit

if __name__ == "__main__":
    build_and_emit(
        chapter_id="topology",
        chapter_title="Topology",
        previous_chapter_id="geometric_philosophic_connectome",
        constraints=[
            "topology = properties preserved under continuous deformation (no tearing, no gluing)",
            "three axioms: empty/whole open, arbitrary unions open, finite intersections open",
            "homeomorphism = topological equivalence; invariants = genus, π₁, χ, dimension",
            "hierarchy: Set ⊃ Topology ⊃ Differential ⊃ Metric ⊃ Geometry",
            "similarity ~ is the topological relation: neighborhoods, not distances",
        ],
        notes=[
            "Base formalism for meta-topologies (meta_topologies). Must precede, not follow.",
            "Topology was implicitly present from fixed_point_and_loop_operator: the loop □→□(□)→□(□(□))~□ is topological.",
            "The filtration = ⊂ ≡ ⊂ ~ recapitulates Set⊃Topology⊃...⊃Geometry in reverse.",
            "Classification of surfaces: genus determines closed orientable surface type.",
            "Classification of derivations: closed (loop), open (curve), oscillating (paradox).",
        ],
        script_file=__file__,
    )
