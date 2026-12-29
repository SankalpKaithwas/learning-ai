import re


def is_grounded(order_number: str | None, ticket: str) -> bool:
    if order_number is None:    # no number claimed, so nothing to check
        return True
    return re.search(rf"(?<!\d){order_number}(?!\d)", ticket) is not None

# import re is Python's regex library, like java.util.regex.
# None passes because nothing was claimed. This does not check whether a number was missed.
# rf"..." is a raw string that also inserts order_number.
# (?<!\d) and (?!\d) require no digit just before or after, so partial numbers fail.
# re.search(...) is not None turns a match into True.