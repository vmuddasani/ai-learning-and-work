# Week 1 lessons: one for each exercise

Each lesson has the same steps:

1. **The idea**, in plain words
2. **A worked example**, explained line by line. It is similar to the exercise but not the same.
3. **Your turn**, with hints you can open if you need them

To run an example, create a file called `practice.py` in this folder, type the code in, save it, and run:

```
python stage-1/week-01/practice.py
```

When an exercise is done, or you are truly stuck, compare with [SOLUTIONS.md](SOLUTIONS.md).

---

## Before you start: what is a function?

You already use functions. In Excel, `=ROUND(3.14159, 2)` takes two inputs and gives back `3.14`. In Python you can build your own:

```python
def add_tax(price, tax_rate):
    return price * (1 + tax_rate)

print(add_tax(100, 0.2))
```

This prints `120.0`. Piece by piece:

| Code | Meaning |
|---|---|
| `def` | "I am defining a function" |
| `add_tax` | The name you chose |
| `(price, tax_rate)` | The inputs, called **parameters**. They are empty boxes until someone uses the function. |
| `:` | "The instructions start on the next line" |
| 4 spaces | Shows that the line belongs to the function |
| `return` | "Hand this result back" |
| `add_tax(100, 0.2)` | **Calling** the function: `price` becomes 100 and `tax_rate` becomes 0.2 |

Defining a function does not run it. It runs only when it is called.

**`return` or `print`?** `print` shows a value on screen, then it is gone. `return` hands the value back so other code can use it. The tests need the value, so always use `return` in the exercises.

**What is the text in `"""triple quotes"""`?** A description for people, called a docstring. Python doesn't act on it. Leave it there and write your code below it, in place of `pass`. `pass` means "do nothing yet".

---

## Exercise 1: average_order_value

**The idea.** Do arithmetic with the inputs and return the result. Python uses `+`, `-`, `*` (multiply) and `/` (divide).

**Worked example.** Cost per click:

```python
def cost_per_click(cost, clicks):
    return cost / clicks

print(cost_per_click(300, 150))
```

This prints `2.0`:

1. The call puts 300 into `cost` and 150 into `clicks`.
2. Python works out `300 / 150`.
3. `return` hands back `2.0`. Division with `/` always gives a decimal number.

Use the parameter names, not the numbers. `return 300 / 150` would give the same answer for every input.

**Your turn.** Write `average_order_value(revenue, orders)`.

<details><summary>Hint</summary>

It is one line, with the same shape as the example. Which input is divided by which?
</details>

Test it: `python -m pytest stage-1/week-01 -k average_order_value`

---

## Exercise 2: clean_region

**The idea.** Text in Python is called a **string**. Strings have built-in tools called **methods**, which you use by writing a dot after the string. You may know these from Excel or SQL:

| Python | Similar to |
|---|---|
| `text.strip()` | `TRIM(text)` |
| `text.upper()` | `UPPER(text)` |
| `text.lower()` | `LOWER(text)` |
| `text.title()` | `PROPER(text)` in Excel |

**Worked example.** Clean a product code:

```python
def clean_code(code):
    return code.strip().upper()

print(clean_code("  ab-12 "))
```

This prints `AB-12`. Methods run from left to right:

1. `"  ab-12 ".strip()` gives `"ab-12"`
2. `"ab-12".upper()` gives `"AB-12"`

Joining methods like this is called **chaining**. You could also use two steps:

```python
def clean_code(code):
    trimmed = code.strip()
    return trimmed.upper()
```

Both are correct. A method does not change the original string. It gives you a new one, so you must return it or store it.

**Your turn.** Write `clean_region(name)`.

<details><summary>Hint</summary>

Two methods from the table: one removes the spaces and one capitalises each word.
</details>

---

## Exercise 3: revenue_summary

**The idea.** An **f-string** is text with blanks that Python fills in. Put `f` before the opening quote and put values inside `{ }`:

```python
name = "Sam"
print(f"Hello {name}")
```

This prints `Hello Sam`. After a colon, you can say how a number should look:

| Code | Result for 1234.5 | Meaning |
|---|---|---|
| `{x}` | `1234.5` | As it is |
| `{x:.2f}` | `1234.50` | 2 decimals |
| `{x:,}` | `1,234.5` | Thousands separator |
| `{x:,.2f}` | `1,234.50` | Both |

**Worked example.** A stock message:

```python
def stock_message(product, value):
    return f"{product} stock is worth £{value:,.2f}"

print(stock_message("Chair", 9876.5))
```

This prints `Chair stock is worth £9,876.50`. Everything outside the `{ }` appears exactly as typed, including the `£`.

**Your turn.** Write `revenue_summary(region, revenue)`, which returns text such as `North: $1,234.50`.

<details><summary>Hint</summary>

Copy the target text, then replace `North` and `1,234.50` with blanks. Keep the colon, the space and the `$`.
</details>

If the test fails and the two texts look the same, check for a missing space.

---

## Exercise 4: percent_change

**The idea.** Sometimes a function must make a decision. `if` runs its indented lines only when a condition is true:

| Condition | Meaning |
|---|---|
| `a == b` | equal (two signs, because one `=` stores a value) |
| `a != b` | not equal |
| `a > b`, `a < b` | greater, less |
| `a >= b`, `a <= b` | at least, at most |

**Worked example.** Profit margin, which can't be calculated when revenue is zero:

```python
def margin_percent(revenue, cost):
    if revenue == 0:
        return None
    return (revenue - cost) / revenue * 100

print(margin_percent(200, 150))
print(margin_percent(0, 50))
```

This prints `25.0` and then `None`.

- `margin_percent(200, 150)`: revenue isn't 0, so Python skips the indented line and calculates `50 / 200 * 100`.
- `margin_percent(0, 50)`: revenue is 0, so it returns `None`. **A function stops at the first `return` it reaches**, so the division never happens.

`None` means "no value", like `NULL` in SQL. Without the check, Python would stop with `ZeroDivisionError`.

The brackets matter. Python multiplies and divides before it subtracts, so `revenue - cost / revenue` would be a different sum.

**Your turn.** Write `percent_change(old, new)`. The formula is the difference between new and old, divided by old, times 100.

<details><summary>Hint 1</summary>

Which input are you dividing by? That is the one to check for zero.
</details>

<details><summary>Hint 2</summary>

The shape is the same as the example: check, return `None`, then return the formula. Put brackets around the subtraction.
</details>

---

## Exercise 5: growth_label

**The idea.** For more than two outcomes, use `if`, `elif` ("otherwise, if") and `else` ("in every other case"). It works like `CASE WHEN` in SQL: **the first true condition wins** and the rest are skipped.

**Worked example.** Label a customer satisfaction score:

```python
def score_label(score):
    if score is None:
        return "not rated"
    elif score >= 8:
        return "happy"
    elif score >= 5:
        return "okay"
    else:
        return "unhappy"

print(score_label(9))
print(score_label(6))
print(score_label(None))
```

This prints `happy`, `okay` and `not rated`. For a score of 6:

1. Is it `None`? No, go on.
2. Is it at least 8? No, go on.
3. Is it at least 5? Yes, so return `"okay"` and stop.

**Order matters.** If `score >= 5` came first, a 9 would be labelled "okay", because 9 is also at least 5. Put the strictest condition first.

**Why check `None` first?** Python can't compare `None` with a number, so `None >= 8` stops with a `TypeError`. We write `is None` rather than `== None` by convention.

**Your turn.** Write `growth_label(change)` using the rules in `week01.py`.

<details><summary>Hint 1</summary>

There are five outcomes, so you need one `if`, three `elif` and one `else`. The rules are already listed in a working order.
</details>

<details><summary>Hint 2</summary>

"Above 0" is `> 0`. "10 or more" is `>= 10`. The labels must match exactly, including lower case.
</details>

---

## Exercise 6: growth_report

**The idea.** Functions can call other functions. You build small pieces and then connect them, like a spreadsheet cell that refers to other cells. If a rule changes, you fix it in one place.

**Worked example.** This uses two functions from the earlier lessons:

```python
def clean_code(code):
    return code.strip().upper()

def margin_percent(revenue, cost):
    if revenue == 0:
        return None
    return (revenue - cost) / revenue * 100

def product_report(code, revenue, cost):
    tidy_code = clean_code(code)
    margin = margin_percent(revenue, cost)
    return f"{tidy_code}: {margin}% margin"

print(product_report(" ab-12 ", 200, 150))
```

This prints `AB-12: 25.0% margin`. Inside `product_report`:

1. `clean_code(" ab-12 ")` returns `"AB-12"`, stored in `tidy_code`.
2. `margin_percent(200, 150)` returns `25.0`, stored in `margin`.
3. The f-string joins them.

This only works because the small functions `return` their results. If they used `print`, there would be nothing to store.

**Your turn.** Write `growth_report(region, old, new)`.

<details><summary>Hint 1</summary>

Three steps, then an f-string: clean the region, get the percentage change, turn that change into a label.
</details>

<details><summary>Hint 2</summary>

The result of `percent_change` is the input of `growth_label`.
</details>

---

## Common errors

| Message | Usual cause |
|---|---|
| `assert None == ...` | You forgot `return`, or `pass` is still there |
| `IndentationError` | The lines in the function don't line up at 4 spaces |
| `SyntaxError` | Often a missing `:`, bracket or quote, on that line or the one before |
| `NameError: name 'x' is not defined` | A spelling mistake, or a missing quote around text |
| `TypeError` | Mixing kinds of values, such as text with a number, or `None` with a number |
