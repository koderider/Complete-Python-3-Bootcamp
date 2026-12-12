# 00 · Objects and Data Structures

> **Original notebooks:** [`00-Python Object and Data Structure Basics/`](../00-Python%20Object%20and%20Data%20Structure%20Basics/)
> [Index](README.md) · **Previous:** [Getting started](getting-started.md) · **Next:** [01 · Operators](01-comparison-operators.md)

Everything in Python is an **object**: it has a type, a value and an identity. A variable is just a **name tag** attached to an object, not a box that holds it.

```mermaid
flowchart LR
    subgraph Names
        a["a"]
        b["b"]
    end
    subgraph Objects
        L["list object<br/>[1, 2, 3]"]
    end
    a --> L
    b --> L
```

`b = a` does **not** copy the list. Both names point to the same object, so a change made through `b` shows up through `a`.

---

## The core types at a glance

```mermaid
flowchart TD
    T[Built-in types] --> I[Immutable<br/>can't change in place]
    T --> M[Mutable<br/>can change in place]
    I --> int & float & bool & str & tuple & frozenset
    M --> list & dict & set
```

| Type | Example | Ordered | Mutable | Duplicates | Typical use |
|---|---|---|---|---|---|
| `int` | `42` | – | ❌ | – | counts, indices |
| `float` | `3.14` | – | ❌ | – | measurements |
| `str` | `"hello"` | ✅ | ❌ | ✅ | text |
| `list` | `[1, "a", 2.0]` | ✅ | ✅ | ✅ | a sequence you'll change |
| `tuple` | `(1, 2)` | ✅ | ❌ | ✅ | fixed records, dict keys |
| `dict` | `{"k": "v"}` | ✅ (insertion order, since 3.7) | ✅ | keys unique | lookups by key |
| `set` | `{1, 2, 3}` | ❌ | ✅ | ❌ | membership tests, de-duplication |
| `bool` | `True` | – | ❌ | – | conditions |

> **Rule of thumb:** only immutable (strictly speaking, *hashable*) objects can be dict keys or set members.

---

## Numbers

```python
assert 7 / 2 == 3.5        # true division always returns a float
assert 7 // 2 == 3         # floor division
assert -7 // 2 == -4       # floors toward negative infinity, not toward zero!
assert 7 % 2 == 1          # remainder (modulo)
assert 2 ** 10 == 1024     # power
assert round(2.5) == 2     # "banker's rounding": ties go to the even number
assert 0.1 + 0.2 != 0.3    # floats are binary approximations
```

Floats can't represent most decimals exactly. For money, use `decimal.Decimal`. To compare floats, use `math.isclose`:

```python
import math
from decimal import Decimal

assert math.isclose(0.1 + 0.2, 0.3)
assert Decimal("0.10") + Decimal("0.20") == Decimal("0.30")
big = 1_000_000            # underscores make large literals readable
assert big == 10**6
```

---

## Variables and dynamic typing

- Names: letters, digits and `_`; they can't start with a digit; they're case-sensitive. Use `snake_case`.
- Don't shadow built-ins: naming a variable `list`, `str`, `dict`, `sum`, `id` or `type` breaks that built-in for the rest of the scope.
- The *object* has a type, not the name. You can rebind the same name to anything.

```python
x = 10
x = "now a string"        # legal, but confusing in real code
assert type(x) is str
assert isinstance(x, str)  # prefer isinstance: it also accepts subclasses
```

> **Modern addition: type hints.** Python still doesn't enforce them at runtime, but editors and checkers (mypy, pyright) do. Most new code uses them.

```python
count: int = 0
names: list[str] = ["ada", "grace"]          # built-in generics since 3.9
lookup: dict[str, int | None] = {"a": 1}     # `X | Y` unions since 3.10
```

---

## Strings

Strings are **immutable sequences of Unicode characters**.

```text
 index:   0   1   2   3   4
         ┌───┬───┬───┬───┬───┐
         │ h │ e │ l │ l │ o │
         └───┴───┴───┴───┴───┘
 neg:    -5  -4  -3  -2  -1
```

```python
s = "hello"
assert s[0] == "h" and s[-1] == "o"
assert s[1:4] == "ell"       # slice [start:stop) — the stop index is excluded
assert s[::-1] == "olleh"    # step -1 reverses
assert s[::2] == "hlo"

# s[0] = "H"  -> TypeError: strings are immutable. Build a new string instead:
assert "H" + s[1:] == "Hello"

assert "a,b,c".split(",") == ["a", "b", "c"]
assert "-".join(["a", "b"]) == "a-b"
assert "  pad  ".strip() == "pad"
assert "report.csv".removesuffix(".csv") == "report"   # 3.9+
assert "Data".upper() == "DATA" and "Data".lower() == "data"
assert "data" in "metadata"
```

### Formatting: use f-strings

The original course teaches three styles. In modern code, **f-strings are the default**. You'll still meet the other two in older code and in logging calls.

| Style | Example | Use today? |
|---|---|---|
| `%` placeholders | `"%s is %d" % (name, age)` | Legacy. Still used in `logging` calls |
| `.format()` | `"{} is {}".format(name, age)` | When the template is stored separately from the data |
| **f-string** | `f"{name} is {age}"` | ✅ Default |

```python
name, price, ratio = "Widget", 1234.5678, 0.4567
assert f"{name:>10}" == "    Widget"          # right-align, width 10
assert f"{name:<10}|" == "Widget    |"        # left-align
assert f"{price:,.2f}" == "1,234.57"          # thousands separator, 2 decimals
assert f"{ratio:.1%}" == "45.7%"              # percentage
assert f"{42:08b}" == "00101010"              # binary, zero-padded
assert f"{price=}".startswith("price=")       # self-documenting (3.8+): great for debugging
```

Format spec cheat sheet: `{value:[fill][align][width][,][.precision][type]}`, where align is `<` `>` `^` and type is `f` `d` `%` `e` `x` `b`.

---

## Lists

```python
nums = [3, 1, 2]
nums.append(4)              # add one item to the end
nums.extend([5, 6])         # add many items
nums.insert(0, 0)           # insert at an index
last = nums.pop()           # remove and return the last item (or pop(i))
nums.remove(3)              # remove the first matching value
assert last == 6 and nums == [0, 1, 2, 4, 5]

assert sorted([3, 1, 2]) == [1, 2, 3]   # returns a NEW list
nums.sort(reverse=True)                  # sorts IN PLACE and returns None
assert nums == [5, 4, 2, 1, 0]

matrix = [[1, 2], [3, 4]]                # nesting
assert matrix[1][0] == 3
```

> ⚠️ **Classic trap:** `x = x.sort()` sets `x` to `None`. Methods that change an object in place return `None`.

---

## Dictionaries

Key → value lookups take constant time on average, however large the dict gets.

```python
user = {"name": "Ada", "langs": ["python", "sql"]}
user["role"] = "engineer"                    # add or overwrite
assert user.get("email") is None             # .get never raises KeyError
assert user.get("email", "n/a") == "n/a"     # ...and accepts a default
assert user["langs"][0] == "python"          # nesting

for key, value in user.items():              # iterate over pairs
    pass

defaults = {"theme": "dark", "lang": "en"}
prefs = {"lang": "fr"}
merged = defaults | prefs                    # merge operator (3.9+): right side wins
assert merged == {"theme": "dark", "lang": "fr"}
```

---

## Tuples

Like lists, but **immutable**. Use them for fixed-shape records, for returning several values, and as dict keys.

```python
point = (3, 4)
x, y = point                    # unpacking
first, *rest = (1, 2, 3, 4)     # star-unpacking
assert rest == [2, 3, 4]
a, b = 1, 2
a, b = b, a                     # swap two values without a temporary
assert (a, b) == (2, 1)
single = (1,)                   # the trailing comma makes it a tuple; (1) is just 1
```

For records with named fields, prefer `typing.NamedTuple` or a `dataclass`. See [Extra · Advanced OOP](extra-advanced-oop.md).

---

## Sets and booleans

```python
tags = {"python", "sql", "python"}
assert tags == {"python", "sql"}             # duplicates are dropped
assert set() != {}                           # {} is an empty DICT
a, b = {1, 2, 3}, {2, 3, 4}
assert a | b == {1, 2, 3, 4}                 # union
assert a & b == {2, 3}                       # intersection
assert a - b == {1}                          # difference

# "Falsy" values: False, None, 0, 0.0, "", [], {}, set()
assert not any([False, None, 0, "", [], {}])
```

---

## Files

```mermaid
sequenceDiagram
    participant Code
    participant OS as Operating system
    Code->>OS: open(path, mode, encoding)
    OS-->>Code: file object
    Code->>OS: read() / write()
    Code->>OS: close() (done automatically by `with`)
```

```python
from pathlib import Path
import tempfile

folder = Path(tempfile.mkdtemp())
path = folder / "demo.txt"               # pathlib: the modern way to build paths

with open(path, "w", encoding="utf-8") as f:   # `with` closes the file even on errors
    f.write("line one\nline two\n")

with open(path, encoding="utf-8") as f:
    for line in f:                       # streams line by line, so it's memory-friendly
        pass

assert path.read_text(encoding="utf-8").splitlines() == ["line one", "line two"]
```

| Mode | Meaning |
|---|---|
| `"r"` | read (the default). Fails if the file is missing |
| `"w"` | write. ⚠️ **Truncates** an existing file to empty |
| `"a"` | append to the end |
| `"x"` | create. Fails if the file exists (safe against overwriting) |
| `"b"` | add to any mode for binary data, e.g. `"rb"` |

> **Outdated in the original:**
> - `%%writefile` is a Jupyter-only "magic" command, not Python. In scripts, use `open()` or `Path.write_text()`.
> - Always pass `encoding="utf-8"`. Before Python 3.15 the default depended on your operating system (a classic Windows bug). From 3.15, UTF-8 is the default.

---

## Self-check

1. Why does `b = a; b.append(1)` change `a`?
2. What does `[1, 2, 3][::-1]` return?
3. Which of `list`, `tuple`, `set` can be a dict key, and why?
4. What's wrong with `data = data.sort()`?
5. Write an f-string that shows `0.1234` as `12.34%`.

<details><summary>Answers</summary>

1. Both names refer to the same list object.
2. `[3, 2, 1]`.
3. Only `tuple` (when its items are hashable), because keys must be immutable and hashable.
4. `.sort()` returns `None`, so `data` becomes `None`.
5. `f"{0.1234:.2%}"`.
</details>
