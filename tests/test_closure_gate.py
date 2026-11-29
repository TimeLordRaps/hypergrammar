"""Regression gates for explicit hypergrammar application notation."""

from hypergrammar import HypergrammarInterpreter, load_spec
from hypergrammar.models import GrammarLayer, HypergrammarSpec
from hypergrammar.relations import unwrap_loop


def test_documented_hg_prefix_chain_is_actually_parsed_as_two_applications():
    spec = load_spec("examples/identity_form.hg")
    result = HypergrammarInterpreter().evaluate(spec)
    assert unwrap_loop(spec.derivation_chain[-1], "□") == (2, "$")
    assert result.metrics["max_closure_depth"] == 2
    assert result.checks["ax_loop"] is True
    assert result.checks["closed_form"] is True
    assert result.is_valid is True


def test_shared_token_without_application_cannot_validate_a_closure():
    spec = HypergrammarSpec(
        name="spurious-token-overlap",
        layer=GrammarLayer.GRAMMAR,
        derivation_chain=("$", "(trash $)", "(also trash $)"),
    )
    result = HypergrammarInterpreter().evaluate(spec)
    assert result.metrics["max_closure_depth"] == 0
    assert result.checks["ax_loop"] is False
    assert result.checks["closed_form"] is False
    assert result.is_valid is False


def test_prefix_and_function_application_share_depth_without_accepting_junk():
    assert unwrap_loop("□(□($))") == (2, "$")
    assert unwrap_loop("(□ (□ $))") == (2, "$")
    assert unwrap_loop("(□ □($))") == (2, "$")
    assert unwrap_loop("(□ $)junk") == (0, "(□$)junk")


def test_rule_free_chain_cannot_insert_unlicensed_inner_text():
    spec = HypergrammarSpec(
        name="inserted-inner-text",
        layer=GrammarLayer.GRAMMAR,
        derivation_chain=("$", "□(trash $)", "□(□(trash $))"),
    )
    result = HypergrammarInterpreter().evaluate(spec)
    assert result.checks["closed_form"] is False
    assert result.is_valid is False
