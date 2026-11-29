# 09 Object-oriented programming

**AQA 7517 spec:** 4.1.2.3

Topic 9 of 19. Before this: [08 Recursion](../08-recursion). Next: [10 Searching: linear and binary search](../10-searching).

## The idea in plain English

**Object-oriented programming (OOP)** builds a program out of **objects** that bundle data and the code that works on it.

- A **class** is a blueprint: "every bank account has an owner and a balance, and can deposit and withdraw".
- An **object** is one thing made from the blueprint: Priya's account. Making one is called **instantiation**.
- **Attributes** are an object's data (`owner`, `balance`). **Methods** are its subroutines (`deposit`).

```python
class Dog:
    def __init__(self, name):     # the CONSTRUCTOR: runs when an object is made
        self.name = name          # self means "this particular object"

    def bark(self):
        return self.name + " says Woof"

rex = Dog("Rex")                  # instantiation
rex.bark()                        # "Rex says Woof"
```

Every method's first parameter is `self`. You don't pass it in yourself: `rex.bark()` passes `rex` automatically.

## The big ideas (all examinable)

| Idea | Meaning | In Python |
|---|---|---|
| **Encapsulation** | Keep an object's data private, and only let it change through its methods | `self.__balance` (two underscores = private) with a `get_balance()` method |
| **Inheritance** | A subclass gets everything from its parent class, then adds or changes things. "A Dog **is an** Animal" | `class Dog(Animal):` and `super().__init__(name)` |
| **Overriding** | A subclass replaces a parent's method with its own version | define `speak` again in `Dog` |
| **Polymorphism** | The same method call does the right thing for each kind of object | `animal.speak()` gives "Woof" for a Dog, "Meow" for a Cat |
| **Abstract class** | A class you can't make objects from, only subclasses. It says which methods they must have | `class Shape(ABC):` with `@abstractmethod` |
| **Composition** | An object **owns** its parts. They're created by it and die with it | a `Playlist` creates its own `Song` objects |
| **Aggregation** | An object **holds** parts that exist on their own | a `Team` holds `Player` objects that existed before it |

**Access specifiers:** public (anyone can use it), private (only the class itself: `__name` in Python), protected (the class and its subclasses: `_name` by convention in Python). In a **UML class diagram** these are shown as `+` public, `-` private, `#` protected.

**Design principles** AQA mentions: encapsulate what varies, favour composition over inheritance, and program to interfaces, not implementation.

## Your turn

Open `oop.py` in IDLE. This time you write whole classes, including `__init__`.

| Level | What | In plain English |
|---|---|---|
| ★ Warm-up | `Rectangle` | attributes and methods |
| ★ Warm-up | `Counter` | objects keep their own state |
| ★★ Core | `BankAccount` | encapsulation: private balance, checks in the methods |
| ★★ Core | `Animal`, `Dog`, `Cat` | inheritance, `super()`, overriding, polymorphism |
| ★★★ Stretch | `Circle`, `Square`, `total_area` | subclasses of an abstract class |
| ★★★ Stretch | `Song`, `Playlist`, `Team` | composition vs aggregation |

## Hints

<details>
<summary>★ Warm-up hints</summary>

In `__init__`, copy each parameter onto `self`: `self.width = width`. In other methods, read them back with `self.width`. `increment` is `self.value = self.value + 1`.

</details>

<details>
<summary>★★ Core hints</summary>

- `BankAccount.__init__`: `self.owner = owner` and `self.__balance = 0`.
- `withdraw`: `if amount <= 0 or amount > self.__balance: raise ValueError("...")`. Only subtract after the check.
- `Dog.__init__`: first line `super().__init__(name)`, then `self.trick = trick`.
- `introduce`: `return self.name + " says " + self.speak()`. Calling `self.speak()` is what makes polymorphism work.

</details>

<details>
<summary>★★★ Stretch hints</summary>

- `Circle.area`: `math.pi * self.radius ** 2`. `total_area`: loop and add `s.area()`. No `if` needed.
- `Playlist.add_song`: `self.songs.append(Song(title, seconds))`. The playlist makes the Song: that's composition.
- `Team.add_player`: `self.players.append(player)`. The player was made elsewhere: that's aggregation.

</details>

## Check your work

Open `check.py` (in the main folder) in IDLE, press **F5**, and pick **09-object-oriented-programming**. You'll see each check grouped by level:

- **PASS**: that part works.
- **NOT YET**: it runs but gives the wrong answer. The message says whether it looks like a **process error** (you know the idea but slipped) or a **knowledge gap** (reread this page).
- **ERROR**: your code crashed. The message says which line and what that error usually means.
- **NOT STARTED**: you haven't written it yet.

You don't have to do every level. Get all the ★ Warm-up checks passing first, then ★★ Core. ★★★ Exam stretch is the level of the harder exam questions.

Not set up yet? Follow the [step-by-step guide on the main page](../../README.md#i-want-to-try-the-programming-exercises).

The worked solution is in [`programming/solutions/oop.py`](../solutions/oop.py). Try first: you learn far more from a checker message than from reading an answer.
