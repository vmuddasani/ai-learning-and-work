# Week 1 solutions

Try each exercise for about 20 minutes and use the hints in [LESSONS.md](LESSONS.md) first. If you do look, read the explanation, close this file, and write the answer from memory. Your code can differ from this and still be right.

## 1. average_order_value

```python
def average_order_value(revenue, orders):
    return revenue / orders
```

Total money divided by the number of orders. Swapping them would give orders per dollar.

## 2. clean_region

```python
def clean_region(name):
    return name.strip().title()
```

`"  north EAST "` becomes `"north EAST"`, then `"North East"`. `.title()` also makes the other letters lower case.

## 3. revenue_summary

```python
def revenue_summary(region, revenue):
    return f"{region}: ${revenue:,.2f}"
```

The first colon is ordinary text. The colon inside `{ }` starts the number format.

## 4. percent_change

```python
def percent_change(old, new):
    if old == 0:
        return None
    return (new - old) / old * 100
```

The check comes first so that Python never divides by zero. No `else` is needed, because `return` has already ended the function.

## 5. growth_label

```python
def growth_label(change):
    if change is None:
        return "no data"
    elif change >= 10:
        return "strong growth"
    elif change > 0:
        return "growth"
    elif change == 0:
        return "flat"
    else:
        return "decline"
```

By the time Python reaches `change > 0`, it already knows the value is below 10. By `else`, only negative numbers are left.

## 6. growth_report

```python
def growth_report(region, old, new):
    tidy_region = clean_region(region)
    change = percent_change(old, new)
    label = growth_label(change)
    return f"{tidy_region}: {label}"
```

Each line does one job and passes its result on. When `old` is 0, `percent_change` returns `None` and `growth_label` turns it into "no data", so this function needs no check of its own.
