import pytest
from pydantic import ValidationError

from tools import OrderStatusArgs, get_order_status


def test_found():
    result = get_order_status(OrderStatusArgs(order_number="48213"))
    assert result == {"found": True, "status": "shipped"}


def test_not_found():
    result = get_order_status(OrderStatusArgs(order_number="99999"))
    assert result["found"] is False


def test_bad_number():
    with pytest.raises(ValidationError):
        OrderStatusArgs(order_number="abc")