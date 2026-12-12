# 18 · Milestone Project 3: Final Capstone

> **Original notebooks:** [`18-Milestone Project - 3/`](../18-Milestone%20Project%20-%203/)
> [Index](README.md) · **Previous:** [17 · Advanced data structures](17-advanced-data-structures.md) · **Next:** [19 · GUIs](19-gui-widgets.md)

Pick **one** project you care about and finish it. A small project you finish teaches more than a large one you abandon.

## How to choose

```mermaid
quadrantChart
    title Pick a capstone
    x-axis Low effort --> High effort
    y-axis Low usefulness --> High usefulness
    quadrant-1 Ambitious and worth it
    quadrant-2 Sweet spot, start here
    quadrant-3 Warm-up
    quadrant-4 Avoid as a first project
    CSV report CLI: [0.3, 0.8]
    Expense tracker: [0.45, 0.85]
    File organiser: [0.25, 0.7]
    Web scraper: [0.55, 0.6]
    REST API: [0.7, 0.75]
    Game of Life: [0.35, 0.3]
    Chess engine: [0.9, 0.35]
    Pi digits: [0.1, 0.15]
```

## Idea list (modernised)

| Area | Ideas | Libraries to learn |
|---|---|---|
| **Numbers** | find π or *e* to N digits, prime factorisation, Fibonacci, a mortgage calculator, a change calculator | `decimal`, `fractions` |
| **Text** | reverse / pig latin, count vowels, palindromes, word frequency, regex validators | `re`, `collections.Counter` |
| **Data** ⭐ | CSV → summary report, a JSON API → table, a data quality checker (nulls, duplicates, ranges) | `csv`, `json`, `pandas` / `polars`, `duckdb` |
| **Files** | organise downloads by type, find duplicate files by hash, batch-rename photos | `pathlib`, `hashlib`, `shutil` |
| **Web** | a weather CLI, a link checker, a scraper with polite rate limiting | `httpx`, `beautifulsoup4` |
| **Apps** | an expense tracker, a to-do app with SQLite, a bank account manager | `sqlite3`, `typer`, `textual` |
| **Games** | Hangman, Conway's Game of Life, Mastermind | `random`, `curses` / `pygame` |
| **APIs** | a small REST service with validation | `fastapi`, `pydantic` |

## Worked example: bank account manager

The 2018 course included a walkthrough for this project. The current course dropped it, so here's a redesigned version.

```mermaid
classDiagram
    Account <|-- Checking
    Account <|-- Savings
    Account "1" *-- "*" Transaction
    class Account {
        +str number
        +Decimal balance
        +deposit(amount)
        +withdraw(amount)
        +history() list
    }
    class Checking {
        +Decimal overdraft_limit
    }
    class Savings {
        +Decimal rate
        +add_interest()
    }
    class Transaction {
        +datetime at
        +str kind
        +Decimal amount
    }
```

```python
from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal

@dataclass(frozen=True)
class Transaction:
    kind: str
    amount: Decimal
    at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

@dataclass
class Account:
    number: str
    balance: Decimal = Decimal("0")
    transactions: list[Transaction] = field(default_factory=list)

    def _floor(self) -> Decimal:
        return Decimal("0")

    def deposit(self, amount: Decimal) -> None:
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.balance += amount
        self.transactions.append(Transaction("deposit", amount))

    def withdraw(self, amount: Decimal) -> None:
        if self.balance - amount < self._floor():
            raise ValueError("insufficient funds")
        self.balance -= amount
        self.transactions.append(Transaction("withdraw", amount))

@dataclass
class Checking(Account):
    overdraft_limit: Decimal = Decimal("100")
    def _floor(self) -> Decimal:
        return -self.overdraft_limit

@dataclass
class Savings(Account):
    rate: Decimal = Decimal("0.03")
    def add_interest(self) -> None:
        self.deposit((self.balance * self.rate).quantize(Decimal("0.01")))

c = Checking("C-1")
c.withdraw(Decimal("50"))                       # allowed thanks to the overdraft
assert c.balance == Decimal("-50")
s = Savings("S-1", Decimal("1000"))
s.add_interest()
assert s.balance == Decimal("1030.00") and len(s.transactions) == 1
```

Design notes: `Decimal` for money (never `float`), timezone-aware timestamps, an immutable transaction log, and subclasses that override a single hook (`_floor`) instead of duplicating `withdraw`.

## Definition of done (use this checklist)

- [ ] A `README.md` explaining what it does and how to run it
- [ ] `pyproject.toml` created with `uv init`, with dependencies pinned in a lock file
- [ ] Logic separated from I/O, as in milestones [1](04-milestone-1-tic-tac-toe.md) and [2](08-milestone-2-blackjack.md)
- [ ] At least 5 `pytest` tests, including edge cases
- [ ] `ruff check` and `ruff format` are clean
- [ ] Pushed to GitHub, with CI running the tests (GitHub Actions)
