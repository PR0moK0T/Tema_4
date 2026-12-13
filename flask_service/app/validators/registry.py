from .multi import MultiChoiceValidator
from .single import SingleChoiceValidator
from .text import TextValidator

VALIDATORS = {
    "single": SingleChoiceValidator(),
    "multi": MultiChoiceValidator(),
    "text": TextValidator(),
}


def get_validator(question_type):
    return VALIDATORS.get(question_type)