# 12 · Advanced Modules: the Standard Library Highlights

> **Original notebooks:** [`12-Advanced Python Modules/`](../12-Advanced%20Python%20Modules/)
> [Index](README.md) · **Previous:** [11 · Generators](11-generators.md) · **Next:** [13 · Web scraping](13-web-scraping.md)

Python ships "batteries included". These are the modules the course covers, plus the modern ones that have since become essential.

| Module | Use it for | Section |
|---|---|---|
| `collections` | `Counter`, `defaultdict`, `namedtuple`, `deque` | [↓](#collections) |
| `os`, `shutil`, `send2trash` → `pathlib` | files and folders: list, move, delete, walk | [↓](#files-and-folders) |
| `datetime` / `zoneinfo` | dates, times, time zones | [↓](#datetime-and-time-zones) |
| `math`, `random` | rounding, constants, logs, seeds, sampling | [↓](#math-and-random) |
| `pdb` / `breakpoint()` | interactive debugging (the course uses `pdb.set_trace()`) | [↓](#debugging) |
| `timeit` | micro-benchmarks | [↓](#timing-code) |
| `re` | regular expressions | [↓](#regular-expressions) |
| `zipfile`, `shutil` | zip and unzip archives | [↓](#zipping-and-unzipping) |
| `io` | in-memory file objects (not in the current course) | [↓](#io-in-memory-files) |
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

> **Changed since the 2018 course:** `OrderedDict` used to be taught as the way to keep insertion order, and the current course rightly drops it. Since **3.7, every `dict` keeps insertion order**. Use `OrderedDict` only for its extras: `move_to_end()`, and equality checks that care about order.

---

## Files and folders

The course uses `os`, `shutil` and the third-party `send2trash`. `pathlib` does most of the same jobs with a cleaner API, so both are shown here.

```python
import os, shutil, tempfile
from pathlib import Path

root = Path(tempfile.mkdtemp())
(root / "reports" / "2026").mkdir(parents=True)          # os.makedirs(..., exist_ok=True)
(root / "reports" / "2026" / "dec.txt").write_text("ok", encoding="utf-8")
(root / "notes.txt").write_text("hi", encoding="utf-8")

assert Path.cwd() == Path(os.getcwd())                   # current working directory
assert sorted(p.name for p in root.iterdir()) == ["notes.txt", "reports"]   # os.listdir
assert [p.name for p in root.rglob("*.txt")] != []       # recursive search by pattern

shutil.move(root / "notes.txt", root / "reports" / "notes.txt")   # move or rename
assert (root / "reports" / "notes.txt").exists()

for folder, subfolders, files in os.walk(root):          # walk the whole tree
    pass                                                 # (Path.walk() does the same from 3.12)

(root / "reports" / "notes.txt").unlink()                # delete one file: os.remove
shutil.rmtree(root)                                      # ⚠️ delete a whole tree, permanently
assert not root.exists()
```

| Task | `os` / `shutil` (course) | `pathlib` (modern) |
|---|---|---|
| join paths | `os.path.join(a, "b.txt")` | `Path(a) / "b.txt"` |
| list a folder | `os.listdir(d)` | `Path(d).iterdir()` |
| find by pattern | `glob.glob("**/*.csv", recursive=True)` | `Path(d).rglob("*.csv")` |
| make folders | `os.makedirs(d, exist_ok=True)` | `Path(d).mkdir(parents=True, exist_ok=True)` |
| delete a file | `os.remove(f)` | `Path(f).unlink()` |
| move / copy | `shutil.move`, `shutil.copy2` | `Path.rename` (same disk only), or `shutil` |

> ⚠️ `os.remove` and `shutil.rmtree` **bypass the recycle bin**. The course recommends `send2trash.send2trash(path)` (`pip install send2trash`), which moves files to the bin instead. Use it whenever a script deletes files you might want back.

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

> **Watch out in older tutorials:** `datetime.utcnow()` is **deprecated** (since 3.12) because it returns a *naive* datetime that silently loses the time zone. Use `datetime.now(timezone.utc)`. Rule: store in UTC, convert to local time only for display.

---

## math and random

```python
import math, random

assert (math.floor(4.7), math.ceil(4.2), math.trunc(-4.7)) == (4, 5, -4)
assert round(4.5) == 4 and round(5.5) == 6        # ties go to the even number
assert math.isclose(math.pi, 3.141592653589793) and math.isclose(math.e, 2.718281828459045)
assert math.log(math.e) == 1.0 and math.log(100, 10) == 2.0 and math.log2(8) == 3.0
assert math.isclose(math.sin(math.radians(90)), 1.0)
assert math.isinf(math.inf) and math.isnan(math.nan)

random.seed(101)                                  # the same seed gives the same "random" sequence
first = random.randint(0, 100)
random.seed(101)
assert random.randint(0, 100) == first

items = list(range(10))
with_repeats = random.choices(items, k=5)         # sampling WITH replacement
unique = random.sample(items, k=5)                # WITHOUT replacement
assert len(set(unique)) == 5
random.shuffle(items)                             # in place
x = random.uniform(0, 1)                          # continuous uniform distribution
g = random.gauss(mu=0, sigma=1)                   # normal distribution
```

> `random` is for simulations and games. For passwords, tokens and anything to do with security, use `secrets` (`secrets.token_urlsafe(16)`). For heavy numeric work, use NumPy's `np.random.default_rng(seed)`.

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

## Zipping and unzipping

```python
import shutil, tempfile, zipfile
from pathlib import Path

work = Path(tempfile.mkdtemp())
(work / "src").mkdir()
for name in ("a.txt", "b.txt"):
    (work / "src" / name).write_text(name, encoding="utf-8")

# Fine-grained control with zipfile
with zipfile.ZipFile(work / "files.zip", "w", compression=zipfile.ZIP_DEFLATED) as zf:
    for f in (work / "src").iterdir():
        zf.write(f, arcname=f.name)            # arcname = the path inside the archive

with zipfile.ZipFile(work / "files.zip") as zf:
    assert sorted(zf.namelist()) == ["a.txt", "b.txt"]
    zf.extractall(work / "out")

# One-liners for whole folders with shutil
archive = shutil.make_archive(str(work / "backup"), "zip", root_dir=work / "src")
shutil.unpack_archive(archive, work / "restored")
assert (work / "restored" / "a.txt").read_text(encoding="utf-8") == "a.txt"
```

> ⚠️ Only call `extractall` on archives you trust. A malicious archive can contain paths like `../../etc/x` that write outside the target folder.

### The course puzzle (no spoilers)

You get `unzip_me_for_instructions.zip`, which contains hundreds of text files and one hidden phone number. Combine the tools from this note: **unzip** → **`os.walk`** through the files → **regex** for a phone-number pattern.

---

## io: in-memory files

*(The 2018 course had a notebook on this; the current one dropped it.)* `io.StringIO` (text) and `io.BytesIO` (bytes) behave like files but live in memory. They're great for tests and for libraries that expect a file object.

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

Also worth exploring: `itertools` and `functools` ([11](11-generators.md), [10](10-decorators.md)), `dataclasses` ([05](05-oop.md)), `concurrent.futures` and `asyncio` ([extra](extra-concurrency.md)), `sqlite3`, `argparse`, `subprocess`, `shutil`, `hashlib`, `secrets` (never use `random` for passwords or tokens).
