"""Topic 23: Custom exceptions and logging"""

import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


class NotEnoughMoney(Exception):
    """Raised when a withdrawal is larger than the balance."""


def withdraw(balance, amount):
    if amount > balance:
        raise NotEnoughMoney(f"Balance is {balance}, asked for {amount}")
    return balance - amount


for amount in (30, 500):
    try:
        logging.info("New balance: %s", withdraw(100, amount))
    except NotEnoughMoney as error:
        logging.error(error)

# PRACTICE
# 1. Create InvalidAge and raise it for negative ages.
# 2. Send the log messages to a file with filename="app.log".
