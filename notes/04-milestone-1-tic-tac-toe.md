# 04 · Milestone Project 1: Tic-Tac-Toe

> **Original notebooks:** [`04-Milestone Project - 1/`](../04-Milestone%20Project%20-%201/)
> [Index](README.md) · **Previous:** [03 · Functions](03-functions.md) · **Next:** [05 · OOP](05-oop.md)

> **Warm-up first:** the course now opens this section with `00-Warm-Up-Project-Exercises.ipynb`. It practises displaying information, accepting user input and validating it, which are exactly the I/O pieces used below.

**Goal:** a two-player game in the terminal, built only from what sections 00–03 cover: lists, loops, functions and `input()`.

## Requirements

- Two players take turns placing `X` and `O` on a 3×3 board.
- Positions 1–9 follow a phone keypad (7-8-9 on the top row), or any layout you document.
- Reject moves that are out of range or onto an occupied square.
- Detect a win (three in a row, column or diagonal) or a full board (a tie).
- Offer to play again.

## Design: split the logic from the I/O

The biggest improvement over a typical beginner solution is to **keep pure game logic separate from `input()`/`print()`**. The logic can then be tested without typing anything.

```mermaid
flowchart TD
    Start([start]) --> Setup["choose markers<br/>empty board"]
    Setup --> Show["display board"]
    Show --> Ask["ask current player for a position"]
    Ask --> Valid{"valid & free?"}
    Valid -->|no| Ask
    Valid -->|yes| Place["place marker"]
    Place --> Win{"winner?"}
    Win -->|yes| Over["announce winner"]
    Win -->|no| Full{"board full?"}
    Full -->|yes| Tie["announce tie"]
    Full -->|no| Switch["switch player"] --> Show
    Over & Tie --> Again{"play again?"}
    Again -->|yes| Setup
    Again -->|no| End([end])
```

| Layer | Functions | Testable without a human? |
|---|---|---|
| **Logic** (pure) | `winner(board)`, `is_full(board)`, `is_free(board, pos)`, `place(board, pos, mark)` | ✅ |
| **I/O** | `render(board)`, `ask_position(board)`, `play()` | ❌ (needs `input`) |

## Reference solution (original, modern Python)

```python
from itertools import cycle

LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columns
    (0, 4, 8), (2, 4, 6),              # diagonals
]

def new_board() -> list[str]:
    return [" "] * 9                    # index 0..8 = positions 1..9

def is_free(board: list[str], pos: int) -> bool:
    return 1 <= pos <= 9 and board[pos - 1] == " "

def place(board: list[str], pos: int, mark: str) -> None:
    if not is_free(board, pos):
        raise ValueError(f"position {pos} is not available")
    board[pos - 1] = mark

def winner(board: list[str]) -> str | None:
    for a, b, c in LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None

def is_full(board: list[str]) -> bool:
    return " " not in board

def render(board: list[str]) -> str:
    rows = [board[i:i + 3] for i in (6, 3, 0)]          # keypad layout: 7-8-9 on top
    return "\n---+---+---\n".join(" " + " | ".join(r) for r in rows)
```

### Tests for the logic

```python
b = new_board()
for pos, mark in [(1, "X"), (4, "O"), (2, "X"), (5, "O"), (3, "X")]:
    place(b, pos, mark)
assert winner(b) == "X"                 # bottom row 1-2-3

b = new_board()
for pos, mark in zip([1, 2, 3, 5, 4, 6, 8, 7, 9], "XOXOXOXOX"):
    place(b, pos, mark)
assert winner(b) is None and is_full(b) # a tie

try:
    place(b, 1, "O")
except ValueError:
    pass
else:
    raise AssertionError("expected ValueError for an occupied square")
```

### The interactive shell

```py
def ask_position(board: list[str]) -> int:
    while True:
        raw = input("Position (1-9): ").strip()
        if raw.isdigit() and is_free(board, pos := int(raw)):
            return pos
        print("Invalid or taken, try again.")

def play() -> None:
    while True:
        board = new_board()
        for mark in cycle("XO"):
            print(render(board))
            place(board, ask_position(board), mark)
            if (w := winner(board)) or is_full(board):
                print(render(board))
                print(f"{w} wins!" if w else "It's a tie.")
                break
        if not input("Play again? [y/N] ").lower().startswith("y"):
            return

if __name__ == "__main__":
    play()
```

> **Why `if __name__ == "__main__":`?** The game starts only when you run the file directly, not when another file imports it (a test file, for example). See [06 · Modules](06-modules-and-packages.md).

## Stretch goals

- **Computer opponent:** first try to win, then block, then take the centre, then a corner. For a perfect player, use minimax (only 9! ≈ 362k possible games, so brute force is fine).
- **Board size N×N:** generate `LINES` instead of hard-coding them.
- **pytest:** move the asserts into `test_tictactoe.py` (see [07 · Errors & testing](07-errors-and-testing.md)).
