# What's New Since 2018 (Python 3.6 → 3.14+)

> [Index](README.md) · **Previous:** [Extra · Concurrency](extra-concurrency.md)


This course started on **Python 3.6** (end of life December 2021), and most of its notebooks were last run on it, even in the current 2025 version. This page lists what changed since, so you can modernise anything you copy from them.

## Version timeline

```mermaid
timeline
    title CPython feature releases (one per October)
    2018 : 3.7 · dataclasses, dicts officially ordered, breakpoint()
    2019 : 3.8 · walrus operator, positional-only params, f"{x=}"
    2020 : 3.9 · dict | merge, list[int] generics, zoneinfo, removeprefix
    2021 : 3.10 · match/case, X | Y unions, zip(strict=True)
    2022 : 3.11 · 10-60% faster, exception groups, tomllib, TaskGroup
    2023 : 3.12 · def f[T] generics, f-string grammar freed, itertools.batched
    2024 : 3.13 · new REPL, free-threaded build (experimental), dead batteries removed
    2025 : 3.14 · free-threading supported, template strings t"...", lazy annotations
```

> **Which version should you use?** The newest stable release your libraries support. Versions still receiving fixes as of December 2026 are **3.11 to 3.15**. Python 2 has been dead since January 2020; if a tutorial uses `print "x"`, close it.

## The changes that matter most for learners

| Feature | Version | Old way → new way | Covered in |
|---|---|---|---|
| f-strings everywhere | 3.6 / 3.12 | `"%s" % x`, `.format()` → `f"{x}"` | [00](00-objects-and-data-structures.md#formatting-use-f-strings) |
| self-documenting f-strings | 3.8 | `f"x={x}"` → `f"{x=}"` | [00](00-objects-and-data-structures.md) |
| dicts keep insertion order | 3.7 | `OrderedDict` → plain `dict` | [12](12-advanced-modules.md#collections) |
| dict merge | 3.9 | `{**a, **b}` → `a \| b` | [00](00-objects-and-data-structures.md#dictionaries) |
| `@dataclass` | 3.7 | hand-written `__init__`/`__repr__` → `@dataclass` | [05](05-oop.md) |
| walrus `:=` | 3.8 | compute twice → assign inline | [02](02-statements.md) |
| `match` statement | 3.10 | long `if/elif` chains on data shape | [02](02-statements.md) |
| `breakpoint()` | 3.7 | `import pdb; pdb.set_trace()` | [12](12-advanced-modules.md#debugging) |
| `pathlib` as the default | 3.4+, now idiomatic | `os.path.join` → `Path(...) / "x"` | [00](00-objects-and-data-structures.md#files) |
| time zones built in | 3.9 | `pytz` → `zoneinfo` | [12](12-advanced-modules.md) |
| `datetime.utcnow()` deprecated | 3.12 | → `datetime.now(timezone.utc)` | [12](12-advanced-modules.md) |
| type hints, modern syntax | 3.9 / 3.10 / 3.12 | `List[int]`, `Optional[str]` → `list[int]`, `str \| None` | [00](00-objects-and-data-structures.md), [extra](extra-advanced-oop.md) |
| exception notes & groups | 3.11 | – → `e.add_note()`, `except*` | [07](07-errors-and-testing.md) |
| `asyncio.TaskGroup` | 3.11 | `gather` + manual cleanup → structured concurrency | [extra](extra-concurrency.md) |
| `tomllib` | 3.11 | third-party → built in | [12](12-advanced-modules.md) |
| `distutils` removed | 3.12 | `setup.py` → `pyproject.toml` | [06](06-modules-and-packages.md) |
| free-threaded build | 3.13 / 3.14 | GIL-bound threads → optional true parallelism | [extra](extra-concurrency.md) |
| UTF-8 as the default encoding | 3.15 | platform-dependent → UTF-8 | [00](00-objects-and-data-structures.md#files) |

## Tooling then vs now

```mermaid
flowchart LR
    subgraph Then["2018"]
        A1["python.org installer"] --> A2["pip + requirements.txt"] --> A3["pylint / flake8"] --> A4["unittest"]
        A5["Jupyter Notebook"]
    end
    subgraph Now["2026"]
        B1["uv python install"] --> B2["uv + pyproject.toml + uv.lock"] --> B3["ruff check + ruff format"] --> B4["pytest"]
        B5["JupyterLab / VS Code notebooks"]
        B6["mypy / pyright"]
        B7["AI pair-programmers in the editor"]
    end
    Then ==> Now
```

| Need | 2018 answer | 2026 answer |
|---|---|---|
| install Python | python.org / Anaconda | `uv python install`, pyenv, or Anaconda/conda for data science stacks |
| environments | `virtualenv`, conda | `uv` (or `python -m venv`) |
| dependencies | `requirements.txt` | `pyproject.toml` plus a lock file |
| lint + format | pylint, flake8, autopep8 | **ruff** |
| tests | unittest | **pytest** |
| HTTP | `requests` | `requests` is still fine; `httpx` for async |
| dataframes | pandas | pandas 2.x, **Polars**, DuckDB |
| notebooks | Jupyter Notebook (classic) | JupyterLab 4 / Notebook 7, VS Code, Google Colab |

## Modernising old notebook code: a checklist

- [ ] Replace `%` and `.format()` with f-strings
- [ ] Add `encoding="utf-8"` to every `open()` (needed until you're on 3.15+)
- [ ] Replace `os.path` with `pathlib`
- [ ] Replace `OrderedDict` with `dict`, unless you need `move_to_end`
- [ ] Add `functools.wraps` to every decorator
- [ ] Replace manual `Pool()` / `close()` / `join()` with `with ProcessPoolExecutor() as pool:`
- [ ] Replace `datetime.utcnow()` with `datetime.now(timezone.utc)`
- [ ] Add type hints to public functions
- [ ] Move the asserts in "test" notebooks into `pytest` files
- [ ] Run `uvx ruff check --fix .` and `uvx ruff format .`
