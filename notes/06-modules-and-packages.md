# 06 · Modules and Packages

> **Original notebooks & files:** [`06-Modules and Packages/`](../06-Modules%20and%20Packages/)
> [Index](README.md) · **Previous:** [05 · OOP](05-oop.md) · **Next:** [07 · Errors & testing](07-errors-and-testing.md)

| Term | What it is |
|---|---|
| **Module** | any `.py` file |
| **Package** | a folder of modules, usually with an `__init__.py` |
| **Library / distribution** | a package published to PyPI and installed with `pip` or `uv` |
| **Script** | a module you run directly (`python file.py`) |

## Importing

```python
import math                          # use as math.sqrt
from math import sqrt, pi            # import specific names
from collections import Counter as C # alias
import os.path                       # a submodule

assert sqrt(16) == 4.0 and C("aab")["a"] == 2
```

> ❌ Avoid `from module import *`: it hides where names come from and can silently overwrite your own.

## Package layout (mirrors the course's example)

```text
my_project/
├── pyproject.toml          ← project metadata & dependencies (modern standard)
├── src/
│   └── mymainpackage/
│       ├── __init__.py     ← marks a package; runs on first import
│       ├── some_main_script.py
│       └── subpackage/
│           ├── __init__.py
│           └── mysubscript.py
└── tests/
    └── test_mysubscript.py
```

```py
from mymainpackage import some_main_script
from mymainpackage.subpackage import mysubscript
from mymainpackage.subpackage.mysubscript import sub_report
```

## `__name__ == "__main__"`

Every module gets a `__name__`. When you run a file directly, its `__name__` is `"__main__"`. When it's imported, `__name__` is the module's name.

```mermaid
flowchart LR
    R["python one.py"] --> One["one.py<br/>__name__ == '__main__'"]
    T["python two.py"] --> Two["two.py<br/>__name__ == '__main__'"]
    Two -- "import one" --> One2["one.py<br/>__name__ == 'one'"]
```

```py
# one.py
def helper():
    return "useful"

if __name__ == "__main__":     # runs only when executed directly
    print("running one.py as a script")
```

This guard is what makes a file **both importable and runnable**. It's also required on Windows and macOS when using `multiprocessing` (see [extra](extra-concurrency.md)).

## Command-line arguments

```py
import argparse

parser = argparse.ArgumentParser(description="Greet someone")
parser.add_argument("name")
parser.add_argument("--shout", action="store_true")
args = parser.parse_args()
print(args.name.upper() if args.shout else args.name)
# $ python greet.py ada --shout   ->  ADA
```

For bigger CLIs, the third-party `typer` or `click` libraries are popular.

## 🆕 Installing packages and managing environments (2026)

The original course points you to `pip install`. That still works, but the modern workflow is **one virtual environment per project**, managed by a tool.

```mermaid
flowchart LR
    P["pyproject.toml<br/>(what you need)"] --> L["uv.lock<br/>(exact versions)"] --> V[".venv/<br/>(isolated install)"]
```

| Task | Classic | Modern (`uv`, fast and all-in-one) |
|---|---|---|
| Create a project | – | `uv init my_project` |
| Create an environment | `python -m venv .venv` | done automatically |
| Add a dependency | `pip install requests` | `uv add requests` |
| Run inside the environment | `source .venv/bin/activate && python app.py` | `uv run app.py` |
| Install a specific Python | download an installer | `uv python install 3.13` |
| Run a one-off tool | `pip install ruff && ruff check` | `uvx ruff check` |

> **Outdated in older tutorials:** `setup.py` and `distutils`. `distutils` was **removed** in Python 3.12, and packaging metadata now lives in `pyproject.toml` (PEP 621).
>
> **Never** `sudo pip install` into the system Python. Many Linux distributions now block it outright (PEP 668).

## Exploring a module

```python
import math
names = [n for n in dir(math) if not n.startswith("_")]
assert "sqrt" in names
# help(math.sqrt)   -> shows the docstring
```

## Self-check

1. What is the value of `__name__` inside a module that was imported?
2. Why use a virtual environment per project?
3. Which file replaces `setup.py` in modern projects?

<details><summary>Answers</summary>

1. The module's own name, e.g. `"one"`.
2. So each project has its own isolated, reproducible dependency versions, without clashes or system breakage.
3. `pyproject.toml`.
</details>
