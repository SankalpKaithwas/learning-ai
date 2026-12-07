def find_biggest(numbers):
    biggest = numbers[0]
    for number in numbers:
        if number > biggest:
            biggest = number
    return biggest


def unique(items):
    result = []
    for item in items:
        if item not in result:
            result.append(item)
    return result


def is_palindrome(text):
    lowered = text.lower()
    return lowered == lowered[::-1]