"""Edge-case fuzz string corpus."""

from .core import (
    BOUNDARIES,
    CATEGORIES,
    CONTROL,
    HOMOGLYPHS,
    INJECTIONS,
    UNICODE_CASES,
    corpus,
    mutate,
    random_case,
)

__version__ = "0.1.0"
__all__ = [
    "BOUNDARIES",
    "CATEGORIES",
    "CONTROL",
    "HOMOGLYPHS",
    "INJECTIONS",
    "UNICODE_CASES",
    "corpus",
    "mutate",
    "random_case",
]
