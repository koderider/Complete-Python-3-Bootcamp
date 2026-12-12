# 08 · Milestone Project 2: Blackjack

> **Original notebooks:** [`08-Milestone Project - 2/`](../08-Milestone%20Project%20-%202/)
> [Index](README.md) · **Previous:** [07 · Errors & testing](07-errors-and-testing.md) · **Next:** [09 · Built-ins](09-built-in-functions.md)

> **Warm-up first:** the course now opens this section with `00-Milestone-2-Warmup-Project.ipynb`. It builds the card game *War* from `Card`, `Deck` and `Player` classes. Same building blocks as Blackjack, with simpler rules.

**Goal:** a simplified text Blackjack game (one human player against an automated dealer), built with **classes** (section 05) and **exception handling** (section 07).

## Rules for this version

- A standard 52-card deck, shuffled.
- The player starts with chips and places a bet they can afford.
- The player and the dealer get two cards each. One dealer card stays hidden.
- The player **hits** until they **stand** or **bust** (go over 21).
- The dealer then hits until reaching **17 or more**.
- Closest to 21 without busting wins. Aces count as 11, or as 1 when 11 would bust the hand.

## Class design

```mermaid
classDiagram
    direction LR
    class Card {
        +Suit suit
        +str rank
        +value() int
    }
    class Deck {
        -list~Card~ cards
        +shuffle()
        +deal() Card
    }
    class Hand {
        +list~Card~ cards
        +add(card)
        +value() int
        +is_bust() bool
    }
    class Chips {
        +int total
        +int bet
        +place_bet(amount)
        +win()
        +lose()
    }
    Deck "1" o-- "52" Card
    Hand "1" o-- "*" Card
```

## Game flow

```mermaid
stateDiagram-v2
    [*] --> Betting
    Betting --> Dealing: valid bet
    Dealing --> PlayerTurn
    PlayerTurn --> PlayerTurn: hit (≤ 21)
    PlayerTurn --> PlayerBust: hit (> 21)
    PlayerTurn --> DealerTurn: stand
    DealerTurn --> DealerTurn: dealer < 17
    DealerTurn --> Settle: dealer ≥ 17 or bust
    PlayerBust --> Settle
    Settle --> Betting: play again & chips > 0
    Settle --> [*]: quit
```

## Reference solution (original, modern Python)

The key technique for aces: count every ace as 11 at first, then downgrade one ace at a time while the hand is over 21.

```python
import random
from dataclasses import dataclass, field
from enum import Enum

class Suit(Enum):
    HEARTS = "♥"; DIAMONDS = "♦"; CLUBS = "♣"; SPADES = "♠"

RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

@dataclass(frozen=True)
class Card:
    rank: str
    suit: Suit

    @property
    def value(self) -> int:
        if self.rank == "A":
            return 11
        return 10 if self.rank in {"J", "Q", "K"} else int(self.rank)

    def __str__(self) -> str:
        return f"{self.rank}{self.suit.value}"

class Deck:
    def __init__(self, rng: random.Random | None = None):
        self._rng = rng or random.Random()
        self.cards = [Card(r, s) for s in Suit for r in RANKS]
        self._rng.shuffle(self.cards)

    def deal(self) -> Card:
        return self.cards.pop()

@dataclass
class Hand:
    cards: list[Card] = field(default_factory=list)

    def add(self, card: Card) -> None:
        self.cards.append(card)

    @property
    def value(self) -> int:
        total = sum(c.value for c in self.cards)
        aces = sum(c.rank == "A" for c in self.cards)
        while total > 21 and aces:      # downgrade aces from 11 to 1 as needed
            total -= 10
            aces -= 1
        return total

    @property
    def is_bust(self) -> bool:
        return self.value > 21

class Chips:
    def __init__(self, total: int = 100):
        self.total, self.bet = total, 0

    def place_bet(self, amount: int) -> None:
        if not 0 < amount <= self.total:
            raise ValueError(f"bet must be between 1 and {self.total}")
        self.bet = amount

    def win(self) -> None:
        self.total += self.bet

    def lose(self) -> None:
        self.total -= self.bet

def dealer_plays(deck: Deck, dealer: Hand) -> None:
    while dealer.value < 17:
        dealer.add(deck.deal())

def settle(player: Hand, dealer: Hand) -> str:
    if player.is_bust:
        return "player_bust"
    if dealer.is_bust:
        return "dealer_bust"
    if player.value > dealer.value:
        return "player_wins"
    if player.value < dealer.value:
        return "dealer_wins"
    return "push"                        # a tie: nobody wins the bet
```

### Tests for the logic

```python
h = Hand([Card("A", Suit.SPADES), Card("K", Suit.HEARTS)])
assert h.value == 21                                      # blackjack
h.add(Card("A", Suit.CLUBS))
assert h.value == 12                                      # A(1) + K + A(11) → downgrade one ace
assert Hand([Card("A", Suit.SPADES)] * 4).value == 14     # 11 + 1 + 1 + 1

deck = Deck(random.Random(7))                             # a seeded RNG makes the test repeatable
assert len(deck.cards) == 52 and len(set(deck.cards)) == 52

dealer = Hand()
dealer_plays(deck, dealer)
assert dealer.value >= 17

chips = Chips(50)
try:
    chips.place_bet(80)
except ValueError:
    pass
chips.place_bet(20); chips.lose()
assert chips.total == 30

assert settle(Hand([Card("10", Suit.SPADES), Card("9", Suit.SPADES)]),
              Hand([Card("10", Suit.HEARTS), Card("8", Suit.HEARTS)])) == "player_wins"
```

### The interactive shell (sketch)

```py
def play() -> None:
    chips = Chips()
    while chips.total > 0:
        deck, player, dealer = Deck(), Hand(), Hand()
        for _ in range(2):
            player.add(deck.deal()); dealer.add(deck.deal())
        while True:
            try:
                chips.place_bet(int(input(f"Bet (you have {chips.total}): ")))
                break
            except ValueError as e:
                print(e)
        while not player.is_bust and input(f"{' '.join(map(str, player.cards))} = {player.value}. Hit? [y/N] ") == "y":
            player.add(deck.deal())
        if not player.is_bust:
            dealer_plays(deck, dealer)
        outcome = settle(player, dealer)
        {"player_wins": chips.win, "dealer_bust": chips.win,
         "dealer_wins": chips.lose, "player_bust": chips.lose}.get(outcome, lambda: None)()
        print(outcome, "| chips:", chips.total)
        if input("Again? [y/N] ") != "y":
            break
```

## What this project teaches

| Concept | Where it shows up |
|---|---|
| Classes and composition | `Deck` *has* `Card`s; `Hand` *has* `Card`s |
| Encapsulation | `Hand.value` hides the ace logic behind a property |
| Exceptions for validation | `Chips.place_bet` raises; the UI catches and re-asks |
| Testability | an injected `random.Random(seed)` gives repeatable decks |

## Stretch goals

Splitting pairs, doubling down, multiple players, a 6-deck shoe, a 3:2 payout for a natural blackjack.
