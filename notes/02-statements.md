# 02 · Statements: Control Flow

> **Original notebooks:** [`02-Python Statements/`](../02-Python%20Statements/)
> [Index](README.md) · **Previous:** [01 · Operators](01-comparison-operators.md) · **Next:** [03 · Functions](03-functions.md)

Python uses **indentation** (4 spaces by convention) instead of braces to mark blocks. A colon `:` opens a block.

## `if` / `elif` / `else`

```mermaid
flowchart TD
    S([start]) --> C1{"score >= 90?"}
    C1 -->|yes| A["grade = 'A'"]
    C1 -->|no| C2{"score >= 75?"}
    C2 -->|yes| B["grade = 'B'"]
    C2 -->|no| C["grade = 'C'"]
    A & B & C --> E([end])
```

```python
score = 82
if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
else:
    grade = "C"
assert grade == "B"

label = "pass" if score >= 50 else "fail"   # conditional expression (one-liner)
```

## `match` (structural pattern matching, 3.10+) 🆕

The original course predates this. Use `match` when you're branching on the **shape** of data, not just a value.

```python
def describe(command: str) -> str:
    match command.split():
        case ["go", direction]:
            return f"moving {direction}"
        case ["pick", "up", item] | ["take", item]:
            return f"picked {item}"
        case ["quit" | "exit"]:
            return "bye"
        case _:
            return "unknown"

assert describe("go north") == "moving north"
assert describe("take lamp") == "picked lamp"
assert describe("exit") == "bye"
```

## `for` loops

`for` walks over any **iterable**: lists, strings, dicts, files, ranges and generators.

```python
total = 0
for n in [1, 2, 3, 4]:
    if n % 2 == 0:          # % (modulo) tests whether a number is even
        total += n
assert total == 6

pairs = [(1, "a"), (2, "b")]
for number, letter in pairs:        # tuple unpacking in the loop header
    pass

prices = {"apple": 1.0, "pear": 1.5}
for fruit, price in prices.items(): # iterate over a dict's pairs
    pass
```

## `while` loops and loop control

```mermaid
flowchart TD
    W{"condition true?"} -->|yes| Body["loop body"]
    Body --> K{"break?"}
    K -->|yes| Out([exit loop<br/>skips else])
    K -->|no| CO{"continue?"}
    CO -->|yes| W
    CO -->|no| W
    W -->|no| Else["else block<br/>runs only if no break"] --> Done([after loop])
```

| Keyword | Effect |
|---|---|
| `break` | leave the loop immediately |
| `continue` | skip to the next iteration |
| `pass` | do nothing (a placeholder for an empty block) |
| `else` on a loop | runs only if the loop finished **without** `break`. Handy for searches |

```python
def find_first_negative(values):
    for v in values:
        if v < 0:
            break
    else:
        return None            # the loop finished without break: nothing found
    return v

assert find_first_negative([3, -1, 4]) == -1
assert find_first_negative([1, 2]) is None

n = 0
while n < 3:
    n += 1
assert n == 3
```

> ⚠️ A `while` loop whose condition never becomes false runs forever. In Jupyter, use *Kernel → Interrupt* to stop it; in a terminal, press Ctrl+C.

## Useful built-ins for looping

```python
assert list(range(5)) == [0, 1, 2, 3, 4]          # stop is excluded
assert list(range(2, 10, 3)) == [2, 5, 8]          # start, stop, step

for index, letter in enumerate("abc", start=1):    # index + value: no manual counter
    pass

names, ages = ["ada", "alan"], [36, 41]
assert list(zip(names, ages)) == [("ada", 36), ("alan", 41)]
# zip(..., strict=True) (3.10+) raises if the lengths differ, instead of silently truncating

assert min([4, 2, 8]) == 2 and max("hello") == "o"

import random
random.seed(42)                       # makes "random" results repeatable in tests
pick = random.choice(["red", "green", "blue"])
roll = random.randint(1, 6)           # both ends included
```

`input()` always returns a **string**, so convert it: `int(input("Age? "))`.

## Comprehensions

A compact way to build a collection from another iterable.

```text
[ expression   for item in iterable   if condition ]
   ▲ output        ▲ loop                 ▲ optional filter
```

```python
squares = [n * n for n in range(6)]
evens = [n for n in range(10) if n % 2 == 0]
labels = ["even" if n % 2 == 0 else "odd" for n in range(3)]   # if/else goes BEFORE for
pairs = [(x, y) for x in "ab" for y in (1, 2)]                 # nested loops, read left to right

assert squares == [0, 1, 4, 9, 16, 25]
assert labels == ["even", "odd", "even"]
assert pairs == [("a", 1), ("a", 2), ("b", 1), ("b", 2)]

lengths = {word: len(word) for word in ["data", "lake"]}   # dict comprehension
unique = {c for c in "banana"}                              # set comprehension
assert lengths == {"data": 4, "lake": 4} and unique == {"b", "a", "n"}
```

> **Readability rule:** if a comprehension needs more than one `for` *and* an `if`, write a normal loop.

### The walrus operator `:=` (3.8+) 🆕

The walrus assigns a value inside an expression. Use it to avoid computing something twice:

```python
data = [1, 5, 12, 7, 30]
big = [y for x in data if (y := x * 3) > 20]
assert big == [36, 21, 90]
```

## Practice: guessing game (original solution sketch)

The course challenge asks you to pick a number from 1 to 100 and give "warmer/colder" hints. Here's the logic, separated from `input()` so you can test it:

```python
def hint(target: int, guess: int, previous: int | None) -> str:
    if not 1 <= guess <= 100:
        return "OUT OF BOUNDS"
    if guess == target:
        return "CORRECT"
    if previous is None:
        return "WARM" if abs(target - guess) <= 10 else "COLD"
    return "WARMER" if abs(target - guess) < abs(target - previous) else "COLDER"

assert hint(50, 50, None) == "CORRECT"
assert hint(50, 45, None) == "WARM"
assert hint(50, 30, 10) == "WARMER"
```

```py
# Game loop (interactive, so not run by the checker)
import random
target, previous = random.randint(1, 100), None
while (result := hint(target, guess := int(input("Guess: ")), previous)) != "CORRECT":
    print(result)
    previous = guess
print("You got it!")
```

## Self-check

1. When does a loop's `else` block run?
2. Rewrite `result = []; for x in xs: if x > 0: result.append(x * 2)` as a comprehension.
3. What's the type of `input()`'s return value?

<details><summary>Answers</summary>

1. When the loop finishes normally, without hitting `break`.
2. `result = [x * 2 for x in xs if x > 0]`.
3. Always `str`.
</details>
