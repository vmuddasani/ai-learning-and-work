# Week 1: values, strings, functions and decisions

**Goal:** make all the tests for `week01.py` pass, with code you wrote and can explain.

**New to this?** [LESSONS.md](LESSONS.md) explains every exercise with a worked example and hints. [SOLUTIONS.md](SOLUTIONS.md) has explained answers for afterwards.

## Session 1: setup (2 hours)

1. Install Python 3.12 or newer from [python.org](https://www.python.org/downloads/). On Windows, tick **Add Python to PATH**.
2. Install [VS Code](https://code.visualstudio.com/) and its **Python** extension.
3. Install [Git](https://git-scm.com/downloads).
4. Open a terminal and run these one at a time:

```
git clone https://github.com/vmuddasani/ai-learning-and-work.git
cd ai-learning-and-work
git switch claude/gracious-wozniak-peaetl
```

If the last command says the branch doesn't exist, it has already been merged and you can carry on.

5. Create a virtual environment, a private set of packages for this project:

| | Mac / Linux | Windows (PowerShell) |
|---|---|---|
| Create | `python3 -m venv .venv` | `py -m venv .venv` |
| Activate | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process RemoteSigned` and try again. Activate it each time you open a new terminal. You should see `(.venv)` in the prompt.

6. Install the test tool and run the tests:

```
python -m pip install -r requirements.txt
python -m pytest stage-1/week-01
```

**Every test should fail.** That means your setup works. Your job this week is to turn them green.

## Session 2: values and strings (2 hours)

Type `python` in the terminal to get an interactive prompt (`exit()` leaves it). Type these in rather than pasting, and guess each result first:

```python
revenue = 1200          # int: whole number
rate = 0.25             # float: decimal
region = "  North "     # str: text
is_active = True        # bool: True or False

revenue * rate          # 300.0
7 / 2                   # 3.5
7 // 2                  # 3    (whole part only)
7 % 2                   # 1    (remainder)

region.strip()          # 'North'
region.strip().lower()  # 'north'
f"Revenue: {revenue:,}" # 'Revenue: 1,200'
f"{3.14159:.2f}"        # '3.14'
"10" + 5                # TypeError: read the message
```

Two traps:

- `=` **stores** a value and `==` **compares**. In SQL, `=` does both jobs.
- `0.1 + 0.2` gives `0.30000000000000004`. Decimals are stored approximately, so the tests compare them with a small tolerance.

## Session 3: functions (2 hours)

A function is a named, reusable calculation, like a spreadsheet formula you design yourself.

```python
def add_tax(price, tax_rate):
    return price * (1 + tax_rate)

total = add_tax(100, 0.2)
print(total)   # 120.0
```

- The indented lines belong to the function. Use 4 spaces.
- `return` hands a value back to the caller. `print` only shows it on screen. **The exercises need `return`.** Mixing these up is the most common beginner mistake.

Read lessons 1 to 3 in [LESSONS.md](LESSONS.md), doing each exercise in `week01.py` straight after its lesson.

## Session 4: decisions (2 hours)

`if` works like SQL's `CASE WHEN`: the first true branch wins.

```python
def order_size(amount):
    if amount >= 1000:
        return "large"
    elif amount >= 100:
        return "medium"
    else:
        return "small"
```

`None` is Python's "no value", similar to SQL's `NULL`. Unlike in SQL, dividing by zero **stops the program with an error**, so check first.

Do lessons and exercises 4 to 6 in [LESSONS.md](LESSONS.md).

## Session 5: finish and reflect (2 hours)

1. Get every test passing.
2. Delete your answers to two exercises and rewrite them from memory.
3. Write a function from your own work, such as a KPI you calculate often, at the bottom of `week01.py`.
4. Save your work:

```
git add .
git commit -m "Complete week 1 exercises"
git push
```

## Reading a failed test

```
E   assert None == 'North'
```

The left side is what your function returned and the right side is what was expected. `None` usually means you forgot `return`. To run one test: `python -m pytest stage-1/week-01 -k clean_region`

## Check yourself

Answer aloud without looking:

1. What is the difference between `return` and `print`?
2. What is the difference between `=` and `==`?
3. Why does the order of `if` / `elif` branches matter?
4. What does `None` mean, and when would you return it?

## Extra reading

The [official Python tutorial](https://docs.python.org/3/tutorial/), chapter 3 and sections 4.1 and 4.8.
