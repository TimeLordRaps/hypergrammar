"""Tests for the definitional space (DEFINITIONAL_SPACE.md sections 2, 3 and 7)."""

import itertools
from pathlib import Path

import pytest

from hypergrammar import family, space
from hypergrammar.space import Fold, Lost, Orbit, Signature, Warrant

B, M, D = Warrant.BORROWED_FORM, Warrant.DIMENSIONAL, Warrant.DERIVED


def toy(domain, period=2):
    """A signature that names nothing a foundation names, for exercising the checks."""
    names = tuple((p, f"{domain}:{p.role}") for p in family.POSITIONS)
    return Signature(domain, names, (Orbit(family.OPERATION, family.RELATION_3, period),))


def fold(a, b, warrant):
    return Fold.by_role(a, b, warrant)


def test_three_foundations_share_seven_positions_and_differ_in_names():
    assert len(family.POSITIONS) == 7
    for signature in family.SIGNATURES:
        assert signature.positions == frozenset(family.POSITIONS)
    names = [signature.name_of(family.CARRIER) for signature in family.SIGNATURES]
    assert names == ["Form", "Sign", "Realm"]


def test_hypermath_to_hyperlogic_residue_is_the_orbit_period():
    residue = family.FOLDS[0].residue
    assert not residue.unmapped and not residue.unreached
    assert residue.lost == (
        Lost(Orbit(family.OPERATION, family.RELATION_3, 2), Orbit(family.OPERATION, family.RELATION_3, 3)),
    )


def test_equal_periods_leave_no_residue_in_the_measured_dimensions():
    assert Fold.by_role(family.HYPERMATH, family.HYPERETHICS, B).residue.is_empty
    assert not Fold.by_role(family.HYPERETHICS, family.HYPERLOGIC, B).residue.is_empty


def test_a_fold_must_stay_inside_its_signatures():
    other = Signature("other", ((family.CARRIER, "X"),))
    with pytest.raises(ValueError):
        Fold(family.HYPERMATH, other, ((family.CONSTANT, family.CONSTANT),), B)


def test_two_weak_links_carry_no_warrant_and_one_does():
    a, b, c = toy("a"), toy("b"), toy("c")
    assert space.path_warrant([fold(a, b, B)]) is B
    assert space.path_warrant([fold(a, b, B), fold(b, c, D)]) is B
    assert space.path_warrant([fold(a, b, B), fold(b, c, M)]) is B
    assert space.path_warrant([fold(a, b, B), fold(b, c, B)]) is None
    assert space.path_warrant([fold(a, b, D), fold(b, c, M)]) is M
    assert space.path_warrant([fold(a, b, D), fold(b, c, D)]) is D


def test_combining_warrants_is_associative_over_every_value():
    values = [None, B, M, D]
    for x, y, z in itertools.product(values, repeat=3):
        assert space.combine(space.combine(x, y), z) == space.combine(x, space.combine(y, z))


def test_the_weak_rung_is_reflexive_and_symmetric_but_not_transitive():
    a, b, c = toy("a"), toy("b"), toy("c")
    folds = [fold(a, b, B), fold(b, a, B), fold(b, c, B), fold(c, b, B)]
    assert space.reaches(folds, "a", "b", B) and space.reaches(folds, "b", "a", B)
    assert not space.reaches(folds, "a", "c", B)


def test_a_path_must_be_contiguous():
    a, b, c = toy("a"), toy("b"), toy("c")
    with pytest.raises(ValueError):
        space.path_warrant([fold(a, b, D), fold(c, a, D)])
    with pytest.raises(ValueError):
        space.path_warrant([])


def test_the_measured_family_has_neither_terminal_nor_initial_domain():
    for minimum in (D, B):
        assert space.no_terminal(family.SIGNATURES, family.FOLDS, minimum)
        assert space.no_initial(family.SIGNATURES, family.FOLDS, minimum)


def test_the_checks_do_find_a_universal_ground_when_there_is_one():
    a, b, c = toy("a"), toy("b"), toy("c")
    folds = [fold(a, b, D), fold(b, c, D)]
    assert space.terminal_domains([a, b, c], folds) == ("c",)
    assert space.initial_domains([a, b, c], folds) == ("a",)
    assert not space.no_terminal([a, b, c], folds) and not space.no_initial([a, b, c], folds)


def test_read_literally_at_the_weak_rung_every_domain_is_terminal_and_initial():
    """Tolerance folds are symmetric, so section 7 only means something for folds that transport."""
    a, b, c = toy("a"), toy("b"), toy("c")
    folds = [fold(x, y, B) for x, y in itertools.permutations([a, b, c], 2)]
    assert space.terminal_domains([a, b, c], folds, B) == ("a", "b", "c")
    assert space.initial_domains([a, b, c], folds, B) == ("a", "b", "c")
    assert space.no_terminal([a, b, c], folds) and space.no_initial([a, b, c], folds)


def test_the_space_module_is_vacant():
    source = Path(space.__file__).read_text(encoding="utf-8")
    assert space.vacancy(source) == ()


def test_vacancy_names_what_makes_a_module_occupied():
    assert space.vacancy("GROUND = 1\n")
    assert space.vacancy("import hypermath\n")
    assert space.vacancy("from . import space\n")
    assert space.vacancy("class A:\n    ground = 1\n")
    assert space.vacancy("print('x')\n")
    assert space.vacancy("import enum\nclass A(enum.Enum):\n    X = 1\n") == ()


def test_the_measurement_module_is_not_vacant_and_says_so():
    source = Path(family.__file__).read_text(encoding="utf-8")
    assert space.vacancy(source)
