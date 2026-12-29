import pytest
from pydantic import ValidationError

from schemas import TicketSummary


def make(problem):
    return TicketSummary(problem=problem, customer_request="Refund the charge.")
# def make(problem):
# A tiny test helper (factory method) so you don't have to keep retyping customer_request="Refund the charge."
# in every single test.

def test_15_words_allowed():
    assert make("word " * 15)


def test_16_words_rejected():
    with pytest.raises(ValidationError):
        make("word " * 16)


def test_empty_rejected():
    with pytest.raises(ValidationError):
        make("")

def test_blank_rejected():
    with pytest.raises(ValidationError, match="must not be blank"):
        make("   ")

# make is a test helper.
# "word " * 15 repeats the string 15 times.
# pytest.raises passes only if that error occurs, like assertThrows.
# match= also checks the error text, not only the exception type.
# make("   ") sends a whitespace-only value.