# 05 · Object-Oriented Programming

> **Original notebooks:** [`05-Object Oriented Programming/`](../05-Object%20Oriented%20Programming/)
> [Index](README.md) · **Previous:** [04 · Milestone 1](04-milestone-1-tic-tac-toe.md) · **Next:** [06 · Modules](06-modules-and-packages.md)

A **class** is a blueprint. An **instance** is a thing built from it. Classes bundle **state** (attributes) with **behaviour** (methods).

```mermaid
classDiagram
    class Account {
        +str owner
        +float balance
        +float interest_rate$
        +deposit(amount)
        +withdraw(amount)
    }
    note for Account "$ = class attribute, shared by every instance"
```

## Building a class

```python
class Account:
    interest_rate = 0.02                      # class attribute: shared by all instances

    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner                    # instance attributes: one copy per object
        self.balance = balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount
        return self.balance

acct = Account("Ada", 100)
acct.deposit(50)
assert acct.balance == 150
assert Account.interest_rate == acct.interest_rate == 0.02
```

- `__init__` sets up a new object. It isn't really a constructor; `__new__` is, and you'll rarely touch it.
- `self` is the instance the method was called on. `acct.deposit(50)` is shorthand for `Account.deposit(acct, 50)`.

## The four pillars, briefly

| Pillar | Meaning | In Python |
|---|---|---|
| **Encapsulation** | hide internals behind methods | by convention: `_internal` means "please don't touch"; `@property` for controlled access |
| **Inheritance** | reuse and extend a parent class | `class Dog(Animal):` |
| **Polymorphism** | the same call works on different types | duck typing: "if it quacks…" |
| **Abstraction** | expose *what* an object does, not *how* | `abc.ABC` or `typing.Protocol` |

## Inheritance and polymorphism

```mermaid
classDiagram
    Animal <|-- Dog
    Animal <|-- Cat
    class Animal {
        +name
        +speak()*
        +intro()
    }
    class Dog { +speak() }
    class Cat { +speak() }
```

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def speak(self) -> str: ...

    def intro(self) -> str:
        return f"{self.name} says {self.speak()}"

class Dog(Animal):
    def speak(self) -> str:
        return "Woof"

class Cat(Animal):
    def speak(self) -> str:
        return "Meow"

assert [a.intro() for a in (Dog("Rex"), Cat("Tom"))] == ["Rex says Woof", "Tom says Meow"]
# Animal("x") -> TypeError: you can't instantiate an abstract class
```

## Special ("dunder") methods

Dunder methods let your objects work with Python's built-in syntax.

| You write | Python calls |
|---|---|
| `str(obj)`, `print(obj)` | `__str__`: friendly text for users |
| `repr(obj)`, a REPL echo | `__repr__`: unambiguous text for developers |
| `len(obj)` | `__len__` |
| `a == b` | `__eq__` |
| `a + b` | `__add__` |
| `x in obj` | `__contains__` |
| `for x in obj` | `__iter__` |
| `obj[i]` | `__getitem__` |

```python
class Book:
    def __init__(self, title: str, pages: int):
        self.title, self.pages = title, pages
    def __repr__(self):
        return f"Book({self.title!r}, {self.pages})"
    def __len__(self):
        return self.pages

b = Book("Dune", 412)
assert repr(b) == "Book('Dune', 412)" and len(b) == 412
```

## 🆕 Modern shortcut: `@dataclass`

For classes that mostly **hold data**, writing `__init__`, `__repr__` and `__eq__` by hand is boilerplate. `dataclasses` (3.7+) generates them for you:

```python
from dataclasses import dataclass, field

@dataclass
class Line:
    start: tuple[float, float]
    end: tuple[float, float]

    @property
    def length(self) -> float:
        (x1, y1), (x2, y2) = self.start, self.end
        return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

@dataclass(frozen=True, slots=True)           # immutable and memory-lean (slots: 3.10+)
class Point:
    x: float
    y: float

@dataclass
class Cart:
    items: list[str] = field(default_factory=list)   # the safe way to give a mutable default

assert Line((3, 2), (8, 10)).length == 89 ** 0.5
assert Point(1, 2) == Point(1, 2)                    # __eq__ comes for free
assert repr(Point(1, 2)) == "Point(x=1, y=2)"        # so does __repr__
```

## Practice (original problems)

1. **`Cylinder`**: takes `height` and `radius`, with methods `volume()` and `surface_area()`.
2. **Bank account challenge**: an `Account` that keeps a transaction history and refuses overdrafts.

<details><summary>Solution for 1</summary>

```python
import math
from dataclasses import dataclass

@dataclass
class Cylinder:
    height: float = 1
    radius: float = 1

    def volume(self) -> float:
        return math.pi * self.radius ** 2 * self.height

    def surface_area(self) -> float:
        return 2 * math.pi * self.radius * (self.radius + self.height)

c = Cylinder(2, 3)
assert math.isclose(c.volume(), 56.548667764616276)
assert math.isclose(c.surface_area(), 94.24777960769379)
```
</details>

## Self-check

1. What's the difference between a class attribute and an instance attribute?
2. When should you implement `__repr__` instead of `__str__`?
3. What three methods does `@dataclass` generate by default?

<details><summary>Answers</summary>

1. A class attribute is shared by all instances. An instance attribute (set via `self.`) belongs to one object.
2. Implement `__repr__` first: it's what debuggers and the REPL show, and `str()` falls back to it.
3. `__init__`, `__repr__` and `__eq__`.
</details>

**Deeper dive:** [Extra · Advanced OOP](extra-advanced-oop.md) covers multiple inheritance, the MRO, `super()` and Protocols.
