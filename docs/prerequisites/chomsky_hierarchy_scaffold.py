from __future__ import annotations

from _hyperstructure_scaffold_core import build_and_emit


if __name__ == "__main__":
    build_and_emit(
        chapter_id="chomsky_hierarchy",
        chapter_title="Chomsky Hierarchy Scaffold",
        previous_chapter_id="grammar_fundamentals",
        constraints=[
            "strict class containment ordering",
            "machine-intuition correspondence",
            "expressivity-burden tradeoff tracking",
            "type transition traceability",
        ],
        notes=[
            "Deterministically extends grammar_fundamentals scaffold signature.",
            "Provides class-order anchor for inversion framing in hyper_inversion.",
        ],
        script_file=__file__,
    )
