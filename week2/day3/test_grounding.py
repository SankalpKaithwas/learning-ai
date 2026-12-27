from grounding import is_grounded

TICKET = "Please refund order #48213."


def test_number_in_ticket():
    assert is_grounded("48213", TICKET)


def test_invented_number():
    assert not is_grounded("482133", TICKET)


def test_partial_number():
    assert not is_grounded("4821", TICKET)


def test_no_number():
    assert is_grounded(None, TICKET)