from __future__ import annotations

from _frameviz_core import Edge, FrameModel, Node, render_and_emit


FRAME = FrameModel(
    doc_id="meta_geometry",
    doc_title="Meta-Geometry Open Frame",
    purpose="Visualize the open derivation chain: Russell's three metageometry periods mapped to hypergrammar, with the □^13 closure unknown.",
    nodes=[
        Node("□12", "consolidative_recurrence Consolidative Recurrence (Closed)", "chapter"),
        Node("P1", "Period 1: Consistency (Lobatchewsky/Bolyai)", "chapter"),
        Node("P2", "Period 2: Manifold (Riemann/Helmholtz)", "chapter"),
        Node("P3", "Period 3: Projective (Cayley/Klein)", "chapter"),
        Node("Filt", "Filtration = ⊂ ≡ ⊂ ~", "criterion"),
        Node("Abs", "The Absolute (Klein's conic)", "constraint"),
        Node("MPhil", "Meta-Philosophy (known unknown)", "chapter"),
        Node("Open", "□^13(⬜) = ? (Open Frame)", "chapter"),
    ],
    edges=[
        Edge("□12", "P1", "ground state enters metageometry via"),
        Edge("P1", "P2", "consistency demonstrated, generalization begins"),
        Edge("P2", "P3", "measurement discarded, projective structure revealed"),
        Edge("P3", "Filt", "Absolute instantiation corresponds to relation depth"),
        Edge("Filt", "Abs", "curvature parameter determines"),
        Edge("Abs", "MPhil", "fixed reference provokes meta-philosophical question"),
        Edge("MPhil", "Open", "relationship probably doesn't exist, remains"),
        Edge("P3", "Open", "period 3 does not close the loop back to ⬜"),
    ],
    notes=[
        "OPEN FRAME: □^13(⬜) is not resolved. This visualization is a theorem about the open state.",
        "Period 1 (consistency) ↔ chomsky_hierarchy/hyper_inversion (Chomsky denial and loop embedding).",
        "Period 2 (manifold) ↔ degrees_of_freedom, recursive_now_frame and recursive_now_frame_expanded (DoF, now-frame, curvature of derivation space).",
        "Period 3 (projective) ↔ transframe_ontology, corrective_time_syntropy and mensaclaused_metaretrocausality (transframe, corrective Absolute, metaretrocausality).",
        "Meta-philosophy and metageometry: similar move, unknown relationship.",
    ],
)


if __name__ == "__main__":
    render_and_emit(FRAME, __file__)
