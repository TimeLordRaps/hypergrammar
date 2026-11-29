from __future__ import annotations

from _frameviz_core import Edge, FrameModel, Node, render_and_emit


FRAME = FrameModel(
    doc_id="necessity_constraint_form",
    doc_title="Necessity Constraint Form",
    purpose="Visualize dual status of necessity_constraint_form: computably extracted from 01–09 yet presupposing 01 as closure return.",
    nodes=[
        Node("C1", "grammar_fundamentals", "chapter"),
        Node("C2", "chomsky_hierarchy", "chapter"),
        Node("C3", "hyper_inversion", "chapter"),
        Node("C4", "degrees_of_freedom", "chapter"),
        Node("C5", "recursive_now_frame", "chapter"),
        Node("C6", "recursive_now_frame_expanded", "chapter"),
        Node("C7", "transframe_ontology", "chapter"),
        Node("C8", "corrective_time_syntropy", "chapter"),
        Node("C9", "mensaclaused_metaretrocausality", "chapter"),
        Node("C10", "necessity_constraint_form Necessity Constraint", "constraint"),
        Node("CLS", "System Closure", "criterion"),
    ],
    edges=[
        Edge("C1", "C2", "defines basis for"),
        Edge("C2", "C3", "enables"),
        Edge("C3", "C4", "enables"),
        Edge("C4", "C5", "constrains"),
        Edge("C5", "C6", "expands"),
        Edge("C6", "C7", "grounds"),
        Edge("C7", "C8", "feeds"),
        Edge("C8", "C9", "feeds"),
        Edge("C9", "C10", "computably defines"),
        Edge("C10", "C1", "presupposes"),
        Edge("C10", "CLS", "is defined as"),
        Edge("CLS", "C1", "re-enters system at"),
    ],
    notes=[
        "necessity_constraint_form is discovered after 01–09 are computably defined.",
        "necessity_constraint_form simultaneously acts as presupposed condition of grammar_fundamentals.",
        "Closure is the system-level necessity constraint.",
    ],
)


if __name__ == "__main__":
    render_and_emit(FRAME, __file__)
