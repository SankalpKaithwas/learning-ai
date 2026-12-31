from dispatch import run_tool

MESSAGE = "Where is order 48213?"


def test_runs_allowed_tool():
    result = run_tool("get_order_status", {"order_number": "48213"}, MESSAGE)
    assert result["status"] == "shipped"


def test_unknown_tool():
    assert "unknown tool" in run_tool("delete_order", {}, MESSAGE)["error"]


def test_bad_arguments():
    result = run_tool("get_order_status", {"order_number": "abc"}, MESSAGE)
    assert "invalid arguments" in result["error"]


def test_number_not_from_customer():
    result = run_tool("get_order_status", {"order_number": "48214"}, MESSAGE)
    assert "not in customer message" in result["error"]