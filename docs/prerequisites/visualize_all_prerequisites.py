from __future__ import annotations

from pathlib import Path
import runpy


SCRIPTS = [
    "viz_learning_path.py",
    "viz_grammar_fundamentals.py",
    "viz_chomsky_hierarchy.py",
    "viz_hyper_inversion.py",
    "viz_degrees_of_freedom.py",
    "viz_recursive_now_frame.py",
    "viz_recursive_now_frame_expanded.py",
    "viz_transframe_ontology.py",
    "viz_corrective_time_syntropy.py",
    "viz_mensaclaused_metaretrocausality.py",
    "viz_necessity_constraint_form.py",
    "viz_fractal_hypergrammar_compression.py",
    "viz_consolidative_recurrence.py",
    "viz_geometry.py",
    "viz_meta_geometry.py",
    "viz_philosophy.py",
    "viz_meta_philosophy.py",
    "viz_geometric_philosophic_connectome.py",
    "viz_topology.py",
    "viz_meta_topologies.py",
    "viz_meta_closure.py",
]


def main() -> None:
    base = Path(__file__).resolve().parent
    for script in SCRIPTS:
        script_path = base / script
        print(f"\n==> running {script_path.name}")
        runpy.run_path(str(script_path), run_name="__main__")


if __name__ == "__main__":
    main()
