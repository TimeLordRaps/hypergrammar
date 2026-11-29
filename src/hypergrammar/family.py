"""What was measured: the names three foundations give the same seven positions.

``space`` holds positions and never occupants. This module is the opposite kind of
file: it records, as data, what three sibling repositories name at each position.
It is read off their layer-0 specifications and is not derived here, so it is
checked against them by ``scripts/check_measurements.py`` and not by the test suite,
which cannot assume the siblings are checked out.

Measured 2026-10-29 from ``hypermath/L0_ground.hm``, ``hyperlogic/L0_triangle.hm``
and ``hyperethics/L0_creation.hm``, confirming the table in DEFINITIONAL_SPACE.md
section 1, and adding the orbit period of ``hyperethics``, which that table lacks.
"""
from __future__ import annotations

from .space import Discipline, Fold, Orbit, Position, Signature, Warrant

CARRIER = Position("carrier", 0, Discipline.CARRIER)
CLAIM_SORT = Position("claim sort", 0, Discipline.SORT)
CONSTANT = Position("constant", 0, Discipline.CARRIER)
OPERATION = Position("operation", 1, Discipline.CARRIER)
RELATION_1 = Position("relation 1", 2, Discipline.CLAIM)
RELATION_2 = Position("relation 2", 2, Discipline.CLAIM)
RELATION_3 = Position("relation 3", 2, Discipline.CLAIM)

POSITIONS = (CARRIER, CLAIM_SORT, CONSTANT, OPERATION, RELATION_1, RELATION_2, RELATION_3)


def _named(*names: str) -> tuple[tuple[Position, str], ...]:
    return tuple(zip(POSITIONS, names))


HYPERMATH = Signature(
    "hypermath",
    _named("Form", "Prop", "ground", "apply", "struct-distinct", "struct-continues", "struct-orbits"),
    (Orbit(OPERATION, RELATION_3, 2),),
)
HYPERLOGIC = Signature(
    "hyperlogic",
    _named("Sign", "Claim", "closure", "turn", "log-advances", "log-derives", "log-returns"),
    (Orbit(OPERATION, RELATION_3, 3),),
)
HYPERETHICS = Signature(
    "hyperethics",
    _named("Realm", "Norm", "archetype", "create", "norm-other", "norm-inhabits", "norm-returns"),
    (Orbit(OPERATION, RELATION_3, 2),),
)

SIGNATURES = (HYPERMATH, HYPERLOGIC, HYPERETHICS)

# Where each name is declared and which axiom states the orbit, for the measurement check.
SOURCES = {
    "hypermath": ("L0_ground.hm", "ax-box"),
    "hyperlogic": ("L0_triangle.hm", "ax-triangle"),
    "hyperethics": ("L0_creation.hm", "ax-return"),
}

# The one stated correspondence: hypermath and hyperlogic fold at BORROWED_FORM and no
# higher, by the measured evidence and by hyperlogic's own statement that the shared
# shape "is not evidence that the content is the same". The weak rung is a tolerance,
# so the reverse direction is recorded with it. No other fold is stated anywhere.
FOLDS = (
    Fold.by_role(HYPERMATH, HYPERLOGIC, Warrant.BORROWED_FORM),
    Fold.by_role(HYPERLOGIC, HYPERMATH, Warrant.BORROWED_FORM),
)
