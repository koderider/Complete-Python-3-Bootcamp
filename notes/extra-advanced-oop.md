# Extra · Advanced OOP

> **Extra: not in the current course.** Pierian Data dropped this section from its newer course. This note is kept because the topic still matters. The 2018 notebook is still available in this repo's [history](https://github.com/koderider/Complete-Python-3-Bootcamp/tree/c2407e5f71f48d23e029eb66d0beb366bcb0e3c9/15-Advanced%20OOP).
> [Index](README.md) · **Previous:** [19 · GUIs](19-gui-widgets.md) · **Next:** [Extra · Concurrency](extra-concurrency.md)

## Why `self`?

A method is a plain function stored on the class. Python passes the instance in as the first argument for you:

```python
class Greeter:
    def hello(self, name):
        return f"hi {name}"

g = Greeter()
assert g.hello("ada") == Greeter.hello(g, "ada")    # identical calls
```

## `super()` and cooperative inheritance

```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)          # let the parent set up its part
        self.breed = breed

d = Dog("Rex", "lab")
assert (d.name, d.breed) == ("Rex", "lab")
```

## Multiple inheritance and the MRO

When a class has several parents, Python searches them in the **Method Resolution Order** (MRO). It's computed with the C3 algorithm: children come before parents, and the order you listed the parents in is respected.

```mermaid
classDiagram
    A <|-- B
    A <|-- C
    B <|-- D
    C <|-- D
    class A { +who() }
    class B { +who() }
    class C { +who() }
    class D
```

```python
class A:
    def who(self): return ["A"]
class B(A):
    def who(self): return ["B"] + super().who()
class C(A):
    def who(self): return ["C"] + super().who()
class D(B, C):
    pass

assert [k.__name__ for k in D.__mro__] == ["D", "B", "C", "A", "object"]
assert D().who() == ["B", "C", "A"]     # super() follows the MRO, not "the parent"
```

> **Key insight:** `super()` means "the **next class in the MRO**", not "my parent". That's why each class in the diamond runs exactly once.

**Practical advice:** prefer **composition** ("has a") over deep inheritance ("is a"). If you use multiple inheritance, keep it to small **mixins** that add one behaviour each.

```python
import json

class JsonMixin:
    def to_json(self) -> str:
        return json.dumps(self.__dict__)

class User(JsonMixin):
    def __init__(self, name):
        self.name = name

assert User("ada").to_json() == '{"name": "ada"}'
```

## Properties: controlled attributes

```python
class Temperature:
    def __init__(self, celsius: float):
        self.celsius = celsius               # goes through the setter below

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:           # computed, read-only
        return self.celsius * 9 / 5 + 32

t = Temperature(100)
assert t.fahrenheit == 212
```

## `classmethod` vs `staticmethod`

```python
from datetime import date

class Person:
    def __init__(self, name, birth_year):
        self.name, self.birth_year = name, birth_year

    @classmethod
    def from_string(cls, text):              # alternative constructor; receives the class
        name, year = text.split(",")
        return cls(name, int(year))

    @staticmethod
    def is_adult_age(age):                   # just a function namespaced on the class
        return age >= 18

p = Person.from_string("ada,1815")
assert p.birth_year == 1815 and Person.is_adult_age(20)
```

## 🆕 Structural typing with `Protocol` (3.8+)

You don't need inheritance for polymorphism. Describe the *shape* you need instead, and any class that matches it is accepted (static duck typing):

```python
from typing import Protocol

class SupportsArea(Protocol):
    def area(self) -> float: ...

class Square:                       # note: does NOT inherit from SupportsArea
    def __init__(self, side): self.side = side
    def area(self): return self.side ** 2

class Circle:
    def __init__(self, r): self.r = r
    def area(self): return 3.14159 * self.r ** 2

def total_area(shapes: list[SupportsArea]) -> float:
    return sum(s.area() for s in shapes)

assert round(total_area([Square(2), Circle(1)]), 2) == 7.14
```

## 🆕 Other modern class features

| Feature | Since | What for |
|---|---|---|
| `@dataclass(slots=True, kw_only=True)` | 3.10 | lean, explicit data classes |
| `__slots__` | old | fixed attributes and less memory per instance |
| `enum.Enum`, `StrEnum` | 3.4 / 3.11 | named constants |
| `typing.Self` | 3.11 | return type of methods that return `self` |
| `@typing.override` | 3.12 | marks an intended override; type checkers catch typos |
| `class Box[T]:` | 3.12 | generic classes without `TypeVar` boilerplate |

```python
from enum import StrEnum
from typing import Self

class Status(StrEnum):
    ACTIVE = "active"
    CLOSED = "closed"

class Builder:
    def __init__(self): self.parts = []
    def add(self, p) -> Self:
        self.parts.append(p)
        return self

assert Status.ACTIVE == "active"
assert Builder().add("a").add("b").parts == ["a", "b"]
```
