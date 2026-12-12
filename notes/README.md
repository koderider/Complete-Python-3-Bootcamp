# Python 3 Bootcamp: Study Notes (2026 edition)

Readable, modernised Markdown notes for every section of the course: diagrams, cheat-sheet tables, self-checks and **tested** code examples. The course's Jupyter notebooks (Pierian Data's current version) are in the numbered folders, and each note links to its folder.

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
    M2 --> S10
    subgraph Inter["Intermediate"]
        S09["09 Built-in functions<br/>(optional)"] -.-> S10["10 Decorators"] --> S11["11 Generators"] --> S12["12 Advanced modules"]
    end
    S12 --> Apps
    subgraph Apps["Practical automation (any order)"]
        S13["13 Web scraping"]
        S14["14 Images"]
        S15["15 PDFs & CSV"]
        S16["16 Email"]
    end
    Apps --> S17["17 Advanced data structures"] --> M3{{"18 Milestone 3<br/>Capstone"}}
    M3 --> Extra
    subgraph Extra["Bonus & extras"]
        S19["19 GUIs (bonus)"]
        X1["Extra: Advanced OOP"]
        X2["Extra: Concurrency"]
    end
    Extra --> NEW([What's new since 2018])
```

## Contents

| # | Note | Key topics | Course folder |
|---|---|---|---|
| – | [Getting started](getting-started.md) | uv, JupyterLab/VS Code, notebook shortcuts, FAQ | – |
| 00 | [Objects & data structures](00-objects-and-data-structures.md) | numbers, strings, f-strings, lists, dicts, tuples, sets, files | ✅ |
| 01 | [Comparison operators](01-comparison-operators.md) | `==` vs `is`, chaining, short-circuiting | ✅ |
| 02 | [Statements](02-statements.md) | if/elif/else, 🆕 `match`, loops, comprehensions, walrus | ✅ |
| 03 | [Functions](03-functions.md) | def, the defaults trap, `*args/**kwargs`, `/` and `*`, lambda, LEGB | ✅ |
| 04 | [Milestone 1: Tic-tac-toe](04-milestone-1-tic-tac-toe.md) | design, logic/I-O split, tests | ✅ |
| 05 | [OOP](05-oop.md) | classes, inheritance, ABCs, dunders, 🆕 dataclasses | ✅ |
| 06 | [Modules & packages](06-modules-and-packages.md) | imports, layout, `__main__`, argparse, 🆕 uv/pyproject | ✅ |
| 07 | [Errors & testing](07-errors-and-testing.md) | try/except/else/finally, custom errors, exception groups, 🆕 pytest/ruff | ✅ |
| 08 | [Milestone 2: Blackjack](08-milestone-2-blackjack.md) | class design, state machine, ace logic, tests | ✅ |
| 09 | [Built-in functions](09-built-in-functions.md) | map, filter, zip, enumerate, reduce, all/any | ✅ (marked "skip" upstream) |
| 10 | [Decorators](10-decorators.md) | closures, wrappers, `functools.wraps`, decorators with arguments | ✅ |
| 11 | [Generators](11-generators.md) | iterator protocol, yield, pipelines, itertools | ✅ |
| 12 | [Advanced modules](12-advanced-modules.md) | collections, files & folders, datetime, math/random, pdb, timeit, re, zip | ✅ |
| 13 | [Web scraping](13-web-scraping.md) | requests, BeautifulSoup, CSS selectors, scraping ethics | ✅ |
| 14 | [Images](14-working-with-images.md) | Pillow: crop, resize, paste, alpha, batch processing | ✅ |
| 15 | [PDFs & CSV](15-pdfs-and-spreadsheets.md) | `csv`, `pypdf`, beyond CSV (openpyxl, pandas, DuckDB) | ✅ |
| 16 | [Email](16-emailing-with-python.md) | `EmailMessage`, smtplib, imaplib, app passwords/OAuth | ✅ |
| 17 | [Advanced data structures](17-advanced-data-structures.md) | string/set/dict/list methods, copying, context managers | ✅ |
| 18 | [Milestone 3: Capstone](18-milestone-3-capstone.md) | project picker, worked bank example, definition of done | ✅ |
| 19 | [GUIs (bonus)](19-gui-widgets.md) | the ipywidgets mental model, choosing a GUI tool | ✅ |
| X | [Extra: Advanced OOP](extra-advanced-oop.md) | super, MRO, mixins, properties, Protocol, `Self` | ❌ dropped upstream |
| X | [Extra: Concurrency](extra-concurrency.md) | GIL, threads vs processes vs asyncio, free-threading | ❌ dropped upstream |
| – | [What's new since 2018](whats-new-since-2018.md) | 3.7–3.15 changes, tooling, a modernisation checklist | – |

## Conventions in these notes

- 🆕 marks a feature newer than the course material.
- **"Outdated in the original"** call-outs flag course advice that no longer holds. "Older tutorials" call-outs flag common outdated advice you'll meet elsewhere.
- Every ` ```python ` block is runnable and checked by [`tools/check_notes.py`](../tools/check_notes.py) (`python tools/check_notes.py`). ` ```py ` blocks are illustrative only (they need `input()`, a network connection, credentials, or a script context). Blocks for sections 13–15 need `beautifulsoup4`, `pillow` and `pypdf` installed; without them they're reported as skipped.
- The diagrams are [Mermaid](https://mermaid.js.org/), which GitHub renders natively.
