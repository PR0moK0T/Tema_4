import pytest

from app.validators import (
    BaseValidator,
    SingleChoiceValidator,
    MultiChoiceValidator,
    TextValidator,
)

def test_single_correct():
    assert SingleChoiceValidator().check_answer("Link", "Link") is True


def test_single_wrong():
    assert SingleChoiceValidator().check_answer("Zelda", "Link") is False


def test_multi_order_does_not_matter():
    v = MultiChoiceValidator()
    assert v.check_answer(["B", "A"], ["A", "B"]) is True


def test_multi_wrong():
    v = MultiChoiceValidator()
    assert v.check_answer(["A"], ["A", "B"]) is False


def test_text_ignores_case_and_spaces():
    v = TextValidator()
    assert v.check_answer("  MoJang   Studios ", "mojang studios") is True


def test_text_wrong():
    v = TextValidator()
    assert v.check_answer("mojang", "mojang studios") is False


def test_base_validator_cannot_be_created():
    with pytest.raises(TypeError):
        BaseValidator()

def test_text_several_correct_variants():
    v = TextValidator()
    assert v.check_answer("Mojang", ["mojang studios", "mojang"]) is True
    assert v.check_answer("notch", ["mojang studios", "mojang"]) is False