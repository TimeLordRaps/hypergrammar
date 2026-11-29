from __future__ import annotations

from pathlib import Path
import runpy


SCAFFOLD_SCRIPTS = [
    "grammar_fundamentals_scaffold.py",
    "chomsky_hierarchy_scaffold.py",
    "hyper_inversion_scaffold.py",
    "degrees_of_freedom_scaffold.py",
    "recursive_now_frame_scaffold.py",
    "recursive_now_frame_expanded_scaffold.py",
    "transframe_ontology_scaffold.py",
    "corrective_time_syntropy_scaffold.py",
    "mensaclaused_metaretrocausality_scaffold.py",
    "necessity_constraint_form_scaffold.py",
    "fractal_hypergrammar_compression_scaffold.py",
    "consolidative_recurrence_scaffold.py",
    "geometry_scaffold.py",
    "meta_geometry_scaffold.py",
    "philosophy_scaffold.py",
    "meta_philosophy_scaffold.py",
    "geometric_philosophic_connectome_scaffold.py",
    "topology_scaffold.py",
    "meta_topologies_scaffold.py",
    "meta_closure_scaffold.py",
]


def main() -> None:
    base = Path(__file__).resolve().parent
    for script in SCAFFOLD_SCRIPTS:
        path = base / script
        print(f"\n==> running {path.name}")
        runpy.run_path(str(path), run_name="__main__")


if __name__ == "__main__":
    main()
