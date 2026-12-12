# Python 3 Bootcamp: Study Notes (2026 edition)

Readable, modernised Markdown notes for every section of this repo. They have diagrams, cheat-sheet tables, self-checks and **tested** code examples. The original Jupyter notebooks stay in their folders so you can still run the code; each note links to them.

> **Start here:** [Getting started](getting-started.md) → [00 · Objects](00-objects-and-data-structures.md) → … · Coming from older Python? See [What's new since 2018](whats-new-since-2018.md).

## Learning path

```mermaid
flowchart TD
    GS([Getting started]) --> S00
    subgraph Core["Core language"]
        S00["00 Objects & data structures"] --> S01["01 Comparison operators"] --> S02["02 Statements"] --> S03["03 Functions"]
    end
    S03 --> M1{{"04 Milestone 1<br/>Tic-tac-toe"}}
    M1 --> S05
    subgraph Struct["Structuring programs"]
        S05["05 OOP"] --> S06["06 Modules & packages"] --> S07["07 Errors & testing"]
    end
    S07 --> M2{{"08 Milestone 2<br/>Blackjack"}}
    M2 --> S09
    subgraph Inter["Intermediate"]
        S09["09 Built-in functions"] --> S10["10 Decorators"] --> S11["11 Generators"]
    end
    S11 --> CAP{{"12 Capstone"}}
    CAP --> Adv
    subgraph Adv["Advanced (any order)"]
        S13["13 Standard library"]
        S14["14 Advanced data structures"]
        S15["15 Advanced OOP"]
        S16["16 GUIs (bonus)"]
        S17["17 Concurrency"]
    end
    Adv --> NEW([What's new since 2018])
```

## Contents

| # | Note | Key topics | Visuals | Status vs the 2018 original |
|---|---|---|---|---|
| – | [Getting started](getting-started.md) | uv, JupyterLab/VS Code, notebook shortcuts, FAQ | ✅ | 🔄 replaces the Jupyter guide + FAQ |
| 00 | [Objects & data structures](00-objects-and-data-structures.md) | numbers, strings, f-strings, lists, dicts, tuples, sets, files | ✅ | ✏️ modernised (f-strings, pathlib, type hints) |
| 01 | [Comparison operators](01-comparison-operators.md) | `==` vs `is`, chaining, short-circuiting | ✅ | ✏️ expanded |
| 02 | [Statements](02-statements.md) | if/elif/else, **match**, loops, comprehensions, walrus | ✅ | ✏️ + `match`, `:=` |
| 03 | [Functions](03-functions.md) | def, defaults trap, `*args/**kwargs`, `/` and `*`, lambda, LEGB | ✅ | ✏️ + keyword-only/positional-only |
| 04 | [Milestone 1: Tic-tac-toe](04-milestone-1-tic-tac-toe.md) | design, logic/I-O split, tests | ✅ | 🔄 new reference solution |
| 05 | [OOP](05-oop.md) | classes, inheritance, ABCs, dunders, **dataclasses** | ✅ | ✏️ + dataclasses |
| 06 | [Modules & packages](06-modules-and-packages.md) | imports, layout, `__main__`, argparse, **uv/pyproject** | ✅ | 🔄 packaging rewritten |
| 07 | [Errors & testing](07-errors-and-testing.md) | try/except/else/finally, custom errors, exception groups, **pytest**, ruff | ✅ | 🔄 pylint/unittest → ruff/pytest |
| 08 | [Milestone 2: Blackjack](08-milestone-2-blackjack.md) | class design, state machine, ace logic, tests | ✅ | 🔄 new reference solution |
| 09 | [Built-in functions](09-built-in-functions.md) | map, filter, zip, enumerate, reduce, all/any | ✅ | ✏️ + `strict=True`, `math.prod` |
| 10 | [Decorators](10-decorators.md) | closures, wrappers, `functools.wraps`, decorators with arguments | ✅ | ✏️ fixes the missing `wraps` |
| 11 | [Generators](11-generators.md) | iterator protocol, yield, pipelines, itertools | ✅ | ✏️ + `yield from`, `batched` |
| 12 | [Capstone](12-capstone.md) | project picker, worked bank example, definition of done | ✅ | 🔄 modernised idea list |
| 13 | [Standard library](13-standard-library.md) | collections, datetime/zoneinfo, pdb, timeit, re, io, pathlib, json, logging | ✅ | ✏️ fixes `utcnow`/`OrderedDict` advice |
| 14 | [Advanced data structures](14-advanced-data-structures.md) | string/set/dict/list methods, copying, context managers | ✅ | ✏️ expanded |
| 15 | [Advanced OOP](15-advanced-oop.md) | super, MRO, mixins, properties, Protocol, `Self` | ✅ | ✏️ + Protocol, modern features |
| 16 | [GUIs (bonus)](16-gui-widgets.md) | ipywidgets mental model, choosing a GUI tool | ✅ | ✂️ condensed (the API docs are better) |
| 17 | [Concurrency](17-concurrency.md) | GIL, threads vs processes vs asyncio, free-threading | ✅ | 🔄 rewritten |
| – | [What's new since 2018](whats-new-since-2018.md) | 3.7–3.15 changes, tooling, a modernisation checklist | ✅ | 🆕 |

**Legend:** ✏️ modernised · 🔄 rewritten · ✂️ condensed · 🆕 new

## Conventions in these notes

- 🆕 marks a feature newer than the original course.
- **"Outdated in the original"** call-outs flag advice from the 2018 notebooks that no longer holds.
- Every ` ```python ` block is runnable and checked by [`tools/check_notes.py`](../tools/check_notes.py) (`python tools/check_notes.py`). ` ```py ` blocks are illustrative only (they need `input()`, a network connection, or a script context).
- The diagrams are [Mermaid](https://mermaid.js.org/), which GitHub renders natively.
