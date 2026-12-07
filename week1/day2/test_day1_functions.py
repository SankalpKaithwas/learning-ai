import pytest
from day1_functions import find_biggest, is_palindrome, unique


def test_find_biggest_positive():
    assert find_biggest([3, 10, 2, 7]) == 10


def test_find_biggest_negative():
    assert find_biggest([-5, -6, -1, -90]) == -1


def test_unique_keeps_order():
    assert unique([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_find_biggest_empty_raises():
    with pytest.raises(IndexError):
        find_biggest([])


"""
# import pytest is needed here only for pytest.raises. Plain tests need no import.

# File names start with test_ and function names start with test_. That's how pytest finds 
  tests, so no annotation like @Test is needed.
  
# assert find_biggest([3, 9, 2, 7]) == 9 is the whole test. If the condition is false, 
  the test fails. You don't need assertEquals, just Python's own assert and ==. On failure, pytest shows 
  the values on both sides.
  
# Each test is one scenario with a name that says what it checks, such as test_find_biggest_negative.

# with pytest.raises(IndexError): passes if the code inside raises that exception, and fails if it doesn't. 
  It's Java's JUnit's assertThrows equivalent. The empty list case works because numbers[0] on [] raises IndexError.
"""


def test_is_palindrome_positive():
    assert is_palindrome("Tenet")


def test_is_palindrome_negative():
    assert not is_palindrome("Tent")


def test_unique_empty_list_returns_empty_list():
    assert unique([]) == []


def test_unique_single_item_returns_same_list():
    assert unique([4]) == [4]


def test_unique_item_string_list_returns_same_list():
    assert unique(["Bread", "Butter"]) == ["Bread", "Butter"]


def test_unique_duplicate_item_list_return_one_item():
    assert len(unique([2, 2, 2, 2])) == 1
    assert unique([2, 2, 2, 2]) == [2]


def test_find_biggest_in_a_single_item_list_return_that_item():
    assert find_biggest([7]) == 7


def test_palindrome_for_empty_string():
    assert is_palindrome("")


def test_palindrome_for_single_character():
    assert is_palindrome("n")


def test_palindrome_ignore_case():
    assert is_palindrome("Madam")
