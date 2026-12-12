# 13 · Advanced Modules: the Standard Library Highlights

> **Original notebooks:** [`13-Advanced Python Modules/`](../13-Advanced%20Python%20Modules/)
> **Previous:** [12 · Capstone](12-capstone.md) · **Next:** [14 · Advanced data structures](14-advanced-data-structures.md)

Python ships "batteries included". These are the modules the course covers, plus the modern ones that have since become essential.

| Module | Use it for | Section |
|---|---|---|
| `collections` | `Counter`, `defaultdict`, `namedtuple`, `deque` | [↓](#collections) |
| `datetime` / `zoneinfo` | dates, times, time zones | [↓](#datetime-and-time-zones) |
| `pdb` / `breakpoint()` | interactive debugging | [↓](#debugging) |
| `timeit` | micro-benchmarks | [↓](#timing-code) |
| `re` | regular expressions | [↓](#regular-expressions) |
| `io` | in-memory file objects | [↓](#io-in-memory-files) |
| 🆕 `pathlib`, `json`, `csv`, `logging`, `tomllib` | everyday essentials | [↓](#-essentials-the-course-skipped) |

---

## collections

```python
from collections import Counter, defaultdict, namedtuple, deque

words = "the cat and the hat and the bat".split()
counts = Counter(words)
assert counts.most_common(2) == [("the", 3), ("and", 2)]
assert counts["missing"] == 0                        # no KeyError

groups = defaultdict(list)                           # missing keys start as []
for w in words:
    groups[w[0]].append(w)
assert groups["t"] == ["the", "the", "the"]

Point = namedtuple("Point", "x y")
p = Point(2, 3)
assert p.x == 2 and p == (2, 3)

q = deque(maxlen=3)                                  # fast appends/pops at both ends
for i in range(5):
    q.append(i)
assert list(q) == [2, 3, 4]                          # keeps only the last 3
```

> **Outdated in the original:** `OrderedDict` was taught as the way to keep insertion order. Since **3.7, every `dict` keeps insertion order**. Use `OrderedDict` only for its extras: `move_to_end()`, and equality checks that care about order.

---

## datetime and time zones

```python
from datetime import datetime, date, timedelta, timezone
from zoneinfo import ZoneInfo                     # 3.9+: IANA time zones built in

now_utc = datetime.now(timezone.utc)              # ✅ "aware": knows its time zone
meeting = datetime(2026, 12, 12, 9, 30, tzinfo=ZoneInfo("Europe/London"))
in_ny = meeting.astimezone(ZoneInfo("America/New_York"))
assert in_ny.hour == 4                            # 09:30 London = 04:30 New York in December

deadline = date(2026, 12, 31)
assert (deadline - date(2026, 12, 12)).days == 19
assert (meeting + timedelta(hours=2)).hour == 11

stamp = meeting.isoformat()                       # ISO 8601: the format for storage and APIs
assert datetime.fromisoformat(stamp) == meeting
assert meeting.strftime("%Y-%m-%d %H:%M") == "2026-12-12 09:30"
```

> **Outdated in the original:** `datetime.utcnow()` is **deprecated** (since 3.12) because it returns a *naive* datetime that silently loses the time zone. Use `datetime.now(timezone.utc)`. Rule: store in UTC, convert to local time only for display.

---

## Debugging

```py
def total(items):
    result = 0
    for x in items:
        breakpoint()        # 3.7+: drops into pdb here (replaces `import pdb; pdb.set_trace()`)
        result += x
    return result
```

| pdb command | Does |
|---|---|
| `n` | next line |
| `s` | step into a call |
| `c` | continue to the next breakpoint |
| `p expr` / `pp expr` | print / pretty-print |
| `l` / `ll` | list source around the current line / the whole function |
| `q` | quit |

In practice, the debugger in your editor (VS Code, PyCharm) gives the same thing with a GUI. Click in the gutter to set a breakpoint.

---

## Timing code

```python
import timeit

loop = timeit.timeit("'-'.join(str(n) for n in range(100))", number=2_000)
listcomp = timeit.timeit("'-'.join([str(n) for n in range(100)])", number=2_000)
mapped = timeit.timeit("'-'.join(map(str, range(100)))", number=2_000)
assert min(loop, listcomp, mapped) > 0
```

In Jupyter: `%timeit expr` for one line, `%%timeit` for a whole cell. For "why is my program slow?", use a **profiler** (`python -m cProfile app.py`, or third-party tools like `py-spy`), not `timeit`.

---

## Regular expressions

```python
import re

text = "Contact: ada@example.com, alan@example.org. Call 555-1234."
emails = re.findall(r"[\w.]+@[\w.]+\.\w+", text)
assert emails == ["ada@example.com", "alan@example.org"]

m = re.search(r"(\d{3})-(\d{4})", text)
assert m and m.group(0) == "555-1234" and m.group(1) == "555"

m = re.search(r"(?P<user>\w+)@(?P<domain>[\w.]+)", text)   # named groups
assert m["user"] == "ada"

assert re.split(r"[,.]\s*", "a, b. c") == ["a", "b", "c"]
assert re.sub(r"\d", "#", "pin 1234") == "pin ####"

PHONE = re.compile(r"\b\d{3}-\d{4}\b")        # compile patterns you reuse
assert PHONE.fullmatch("555-1234")
```

| Pattern | Matches | | Pattern | Matches |
|---|---|---|---|---|
| `\d` `\w` `\s` | digit, word char, whitespace | | `*` `+` `?` | 0+, 1+, 0 or 1 |
| `\D` `\W` `\S` | the negations | | `{3}` `{2,4}` | exactly 3, 2 to 4 |
| `.` | any char except newline | | `[abc]` `[^abc]` `[a-z]` | char set, excluded set, range |
| `^` `$` | start, end | | `( )` `(?P<name> )` | group, named group |
| `\b` | word boundary | | `a\|b` | a or b |

> Always use **raw strings** (`r"..."`) for patterns, so that `\d` isn't treated as a string escape. Test patterns interactively at a regex playground site before you trust them.

---

## io: in-memory files

`io.StringIO` (text) and `io.BytesIO` (bytes) behave like files but live in memory. They're great for tests and for libraries that expect a file object.

```python
import io, csv

buffer = io.StringIO()
csv.writer(buffer).writerows([["id", "name"], [1, "ada"]])
buffer.seek(0)                          # rewind before reading
assert list(csv.DictReader(buffer)) == [{"id": "1", "name": "ada"}]
```

---

## 🆕 Essentials the course skipped

```python
import json, logging, tomllib
from pathlib import Path

# pathlib — object-oriented paths, replaces most of os.path
p = Path("data") / "raw" / "sales.csv"
assert p.suffix == ".csv" and p.stem == "sales" and p.parent.name == "raw"

# json — the lingua franca of APIs
payload = json.dumps({"id": 1, "tags": ["a"]}, indent=2)
assert json.loads(payload)["tags"] == ["a"]

# tomllib (3.11+) — read config files such as pyproject.toml
config = tomllib.loads('[tool.app]\ndebug = true\n')
assert config["tool"]["app"]["debug"] is True

# logging — use it instead of print() in anything that isn't a throwaway script
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("etl")
log.debug("only shown at DEBUG level")
```

Also worth exploring: `itertools` and `functools` ([11](11-generators.md), [10](10-decorators.md)), `dataclasses` ([05](05-oop.md)), `concurrent.futures` and `asyncio` ([17](17-concurrency.md)), `sqlite3`, `argparse`, `subprocess`, `shutil`, `hashlib`, `secrets` (never use `random` for passwords or tokens).
