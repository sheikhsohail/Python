"""Topic 26: Regular expressions (patterns in text)"""

import re

text = "Order 123 was sent to sam@example.com on 2026-12-24."

# \d digit, \w letter/digit/_, + one or more, {4} exactly four
print(re.findall(r"\d+", text))
print(re.search(r"[\w.-]+@[\w.-]+\.\w+", text).group())

# Groups capture parts of a match
match = re.search(r"(\d{4})-(\d{2})-(\d{2})", text)
print(match.group(1), match.group(2), match.group(3))

print(re.sub(r"\d", "#", text))


def is_valid_pin(pin):
    return re.fullmatch(r"\d{4}", pin) is not None


print(is_valid_pin("4821"), is_valid_pin("48a1"))

# PRACTICE
# 1. Find all words that start with a capital letter.
# 2. Check that a password has 8+ characters and one digit.
