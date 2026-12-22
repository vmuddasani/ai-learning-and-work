"""Week 1 exercises.

Replace each `pass` with your own code. Run the tests with:
    python -m pytest stage-1/week-01
"""


# Exercise 1
def average_order_value(revenue, orders):
    """Return revenue divided by orders.

    average_order_value(500, 4) -> 125.0
    """
    pass


# Exercise 2
def clean_region(name):
    """Remove spaces from both ends and capitalise each word.

    clean_region("  north EAST ") -> "North East"
    Hint: strings have a .title() method.
    """
    pass


# Exercise 3
def revenue_summary(region, revenue):
    """Return a sentence with a thousands separator and 2 decimals.

    revenue_summary("North", 1234.5) -> "North: $1,234.50"
    Hint: the format codes , and .2f can be combined as ,.2f
    """
    pass


# Exercise 4
def percent_change(old, new):
    """Return the percentage change from old to new.

    percent_change(100, 125) -> 25.0
    percent_change(0, 50) -> None, because it is undefined
    Assume old is never negative.
    """
    pass


# Exercise 5
def growth_label(change):
    """Turn a percentage change into a label.

    None         -> "no data"
    10 or more   -> "strong growth"
    above 0      -> "growth"
    exactly 0    -> "flat"
    below 0      -> "decline"

    Hint: check for None first, using `if change is None:`
    """
    pass


# Exercise 6
def growth_report(region, old, new):
    """Combine your earlier functions into one line.

    growth_report(" north ", 100, 125) -> "North: strong growth"
    growth_report("south", 0, 50) -> "South: no data"

    Call clean_region, percent_change and growth_label. Don't repeat their logic.
    """
    pass


# Your own function: a calculation from your job
