from __future__ import annotations

from _hyperstructure_scaffold_core import build_and_emit


if __name__ == "__main__":
    build_and_emit(
        chapter_id="hyper_inversion",
        chapter_title="Hyper Inversion Scaffold",
        previous_chapter_id="chomsky_hierarchy",
        constraints=[
            "ladder-to-loop reinterpretability",
            "continuation closure diagnostics",
            "relation filtration consistency (=, ≡, ~)",
            "source-trail hyperlink accountability",
        ],
        notes=[
            "Maps classical containment to loop cross-sections.",
            "Creates deterministic anchor for DoF diagnostics in degrees_of_freedom.",
        ],
        script_file=__file__,
    )
