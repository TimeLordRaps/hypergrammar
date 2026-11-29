"""The definitional space: positions, signatures, folds and warrants.

DEFINITIONAL_SPACE.md section 0 commits this module to containing positions and the
relations among them, never occupants. It declares no constant, no axiom and no
carrier, and ``vacancy`` checks that structurally (section 7), so the commitment
cannot lapse in a refactor without a test failing.

Implemented: P1 position, P2 signature, P4 fold with its residue, P5 warrant, the
composition law of section 3, and the first two tests of section 7 (``no_terminal``
and ``no_initial``) together with the third (``vacancy``).

Not implemented: P3 judgement, P6 height, P7 field, P8 reference. Which warrant ladder
is canonical is undecided (section 9); the ladder below is the one section 2 quotes
from the physics package, and the second ladder's top rung is not placed on it.
"""
from __future__ import annotations

import ast
import enum
from dataclasses import dataclass
from typing import Iterable, Optional, Sequence


class Discipline(enum.Enum):
    """What a position yields: a carrier element, a claim, or a sort itself."""

    CARRIER = "carrier-valued"
    CLAIM = "claim-valued"
    SORT = "sort"


class Warrant(enum.IntEnum):
    """Strength of a correspondence. Only DERIVED licenses transporting a theorem."""

    BORROWED_FORM = 1
    DIMENSIONAL = 2
    DERIVED = 3


@dataclass(frozen=True, slots=True)
class Position:
    """P1. A named hole with a declared shape. It is never filled in this package."""

    role: str
    arity: int
    discipline: Discipline


@dataclass(frozen=True, slots=True)
class Orbit:
    """A constraint among positions: ``relation(operation^period(x), x)`` for every x."""

    operation: Position
    relation: Position
    period: int


@dataclass(frozen=True, slots=True)
class Signature:
    """P2. A domain's declared shape: the name it gives each position, and the constraints."""

    domain: str
    names: tuple[tuple[Position, str], ...]
    constraints: tuple[Orbit, ...] = ()

    def __post_init__(self) -> None:
        held = [position for position, _ in self.names]
        if len(set(held)) != len(held):
            raise ValueError(f"{self.domain}: a position is named twice")
        for orbit in self.constraints:
            for position in (orbit.operation, orbit.relation):
                if position not in held:
                    raise ValueError(f"{self.domain}: a constraint mentions {position.role!r}, which is not a position here")
            if orbit.period < 1:
                raise ValueError(f"{self.domain}: an orbit period must be at least 1")

    @property
    def positions(self) -> frozenset[Position]:
        return frozenset(position for position, _ in self.names)

    def name_of(self, position: Position) -> str:
        for held, name in self.names:
            if held == position:
                return name
        raise KeyError(position.role)


@dataclass(frozen=True, slots=True)
class Lost:
    """A constraint of the source that does not survive a fold, and what the target has there."""

    source: Orbit
    target: Optional[Orbit]


@dataclass(frozen=True, slots=True)
class Residue:
    """What a fold does not carry. This is the content of the fold, not its failure (P4)."""

    unmapped: frozenset[Position]
    unreached: frozenset[Position]
    lost: tuple[Lost, ...]

    @property
    def is_empty(self) -> bool:
        return not (self.unmapped or self.unreached or self.lost)


@dataclass(frozen=True, slots=True)
class Fold:
    """P4. A partial map of positions from one signature to another, with a warrant."""

    source: Signature
    target: Signature
    pairs: tuple[tuple[Position, Position], ...]
    warrant: Warrant

    def __post_init__(self) -> None:
        sources = [s for s, _ in self.pairs]
        if len(set(sources)) != len(sources):
            raise ValueError("a fold maps each source position at most once")
        for s, t in self.pairs:
            if s not in self.source.positions or t not in self.target.positions:
                raise ValueError(f"fold pair ({s.role!r}, {t.role!r}) leaves the signatures")

    @classmethod
    def by_role(cls, source: Signature, target: Signature, warrant: Warrant) -> "Fold":
        """Map each source position to the equal position of the target, where there is one."""
        shared = sorted(source.positions & target.positions, key=lambda p: p.role)
        return cls(source, target, tuple((p, p) for p in shared), warrant)

    @property
    def residue(self) -> Residue:
        image = dict(self.pairs)
        lost = []
        for orbit in self.source.constraints:
            operation, relation = image.get(orbit.operation), image.get(orbit.relation)
            if operation is None or relation is None:
                lost.append(Lost(orbit, None))
                continue
            there = [o for o in self.target.constraints if o.operation == operation and o.relation == relation]
            if not any(o.period == orbit.period for o in there):
                lost.append(Lost(orbit, there[0] if there else None))
        return Residue(
            unmapped=self.source.positions - frozenset(image),
            unreached=self.target.positions - frozenset(image.values()),
            lost=tuple(lost),
        )


def combine(a: Optional[Warrant], b: Optional[Warrant]) -> Optional[Warrant]:
    """Section 3. The minimum of two links, and none at all for two weak ones."""
    if a is None or b is None:
        return None
    if a is Warrant.BORROWED_FORM and b is Warrant.BORROWED_FORM:
        return None
    return min(a, b)


def path_warrant(folds: Sequence[Fold]) -> Optional[Warrant]:
    """The warrant of a correspondence along a path of folds, or None when it has none."""
    if not folds:
        raise ValueError("a path needs at least one fold")
    for left, right in zip(folds, folds[1:]):
        if left.target.domain != right.source.domain:
            raise ValueError(f"folds do not meet: {left.target.domain!r} then {right.source.domain!r}")
    warrant: Optional[Warrant] = folds[0].warrant
    for fold in folds[1:]:
        warrant = combine(warrant, fold.warrant)
    return warrant


def reaches(folds: Iterable[Fold], source: str, target: str, minimum: Warrant) -> bool:
    """Whether some path of folds from one domain to another carries at least ``minimum``."""
    edges = list(folds)

    def walk(here: str, seen: frozenset[str], path: tuple[Fold, ...]) -> bool:
        for fold in edges:
            if fold.source.domain != here or fold.target.domain in seen:
                continue
            step = path + (fold,)
            warrant = path_warrant(step)
            if warrant is None or warrant < minimum:
                continue
            if fold.target.domain == target or walk(fold.target.domain, seen | {fold.target.domain}, step):
                return True
        return False

    return walk(source, frozenset({source}), ())


def terminal_domains(signatures: Iterable[Signature], folds: Iterable[Fold], minimum: Warrant = Warrant.DERIVED) -> tuple[str, ...]:
    """Domains that every other domain folds into. With one domain, it is vacuously one."""
    edges, domains = list(folds), [s.domain for s in signatures]
    return tuple(d for d in domains if all(reaches(edges, o, d, minimum) for o in domains if o != d))


def initial_domains(signatures: Iterable[Signature], folds: Iterable[Fold], minimum: Warrant = Warrant.DERIVED) -> tuple[str, ...]:
    """Domains that fold into every other domain."""
    edges, domains = list(folds), [s.domain for s in signatures]
    return tuple(d for d in domains if all(reaches(edges, d, o, minimum) for o in domains if o != d))


def no_terminal(signatures: Iterable[Signature], folds: Iterable[Fold], minimum: Warrant = Warrant.DERIVED) -> bool:
    """Section 7, test 1: no universal ground."""
    return not terminal_domains(signatures, folds, minimum)


def no_initial(signatures: Iterable[Signature], folds: Iterable[Fold], minimum: Warrant = Warrant.DERIVED) -> bool:
    """Section 7, test 2: no universal substrate."""
    return not initial_domains(signatures, folds, minimum)


def vacancy(source: str) -> tuple[str, ...]:
    """Section 7, test 3: the problems that stop a module being vacant, empty when it is vacant.

    A vacant module has a docstring, imports from a short standard-library list, classes
    and functions. It has no module-level assignment, no other statement, and no class
    attribute assigned outside an enumeration.
    """
    allowed = {"__future__", "ast", "dataclasses", "enum", "typing"}
    problems = []
    for index, node in enumerate(ast.parse(source).body):
        if isinstance(node, ast.FunctionDef):
            continue
        if isinstance(node, ast.ClassDef):
            enumerated = any(isinstance(b, (ast.Name, ast.Attribute)) and getattr(b, "id", getattr(b, "attr", "")).endswith("Enum") for b in node.bases)
            for member in node.body:
                if isinstance(member, ast.Assign) and not enumerated:
                    problems.append(f"line {member.lineno}: class attribute outside an enumeration")
            continue
        if index == 0 and isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            continue
        if isinstance(node, ast.Import):
            roots = [alias.name.split(".")[0] for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            roots = [(node.module or "").split(".")[0] if node.level == 0 else "."]
        else:
            problems.append(f"line {node.lineno}: module-level {type(node).__name__}")
            continue
        for root in roots:
            if root not in allowed:
                problems.append(f"line {node.lineno}: imports {root!r}")
    return tuple(problems)
