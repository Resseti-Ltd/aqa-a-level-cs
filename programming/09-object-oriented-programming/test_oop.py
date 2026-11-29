import math
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from checking import load, expect_error, PE, KG

m = load(__file__, "oop.py")


def test_1_rectangle():
    r = m.Rectangle(3, 4)
    assert r.width == 3 and r.height == 4, KG + "store the parameters as attributes in __init__: self.width = width."
    assert r.area() == 12, PE + f"a 3 by 4 rectangle has area 12, you gave {r.area()}."
    assert r.perimeter() == 14, PE + f"perimeter is 2 x (3 + 4) = 14, you gave {r.perimeter()}."
    other = m.Rectangle(1, 1)
    assert r.area() == 12 and other.area() == 1, KG + "each object has its own attributes. Use self.width, not a global variable."


def test_1_counter():
    a, b = m.Counter(), m.Counter()
    assert a.value == 0
    a.increment(); a.increment()
    assert a.value == 2, PE + f"after two increments value should be 2, it's {a.value}. Use self.value = self.value + 1."
    assert b.value == 0, KG + "two Counter objects should be independent. Store the count on self, not shared between objects."
    a.reset()
    assert a.value == 0


def test_2_bank_account_basics():
    acc = m.BankAccount("Priya")
    assert acc.owner == "Priya" and acc.get_balance() == 0
    acc.deposit(50)
    acc.withdraw(20)
    assert acc.get_balance() == 30, PE + f"deposit 50 then withdraw 20 should leave 30, you have {acc.get_balance()}."


def test_2_bank_account_is_encapsulated():
    acc = m.BankAccount("Tom")
    assert not hasattr(acc, "balance"), KG + "the balance should be PRIVATE (self.__balance), not a public attribute anyone can change. That's encapsulation."
    with expect_error(ValueError, PE + "depositing 0 or less should raise ValueError."):
        acc.deposit(-5)
    acc.deposit(10)
    with expect_error(ValueError, PE + "withdrawing more than the balance should raise ValueError."):
        acc.withdraw(11)
    assert acc.get_balance() == 10, PE + "a failed withdrawal must not change the balance. Check BEFORE you subtract."


def test_2_inheritance_and_overriding():
    rex = m.Dog("Rex", "roll over")
    assert isinstance(rex, m.Animal), KG + "Dog should inherit from Animal: class Dog(Animal):"
    assert rex.name == "Rex", KG + "Dog's __init__ should call super().__init__(name) so Animal sets the name."
    assert rex.speak() == "Woof"
    assert rex.show_trick() == "Rex can roll over"
    assert m.Cat("Tom").speak() == "Meow"
    assert m.Animal("Generic").speak() == "..."


def test_2_polymorphism():
    animals = [m.Dog("Rex", "sit"), m.Cat("Tom"), m.Animal("Blob")]
    got = [a.introduce() for a in animals]
    assert got[0] != "Rex says ...", KG + "introduce() should call self.speak(). Then Python uses the Dog's OVERRIDDEN speak, not Animal's."
    assert got == ["Rex says Woof", "Tom says Meow", "Blob says ..."], PE + f"you gave {got}."


def test_3_shapes():
    c, s = m.Circle(1), m.Square(3)
    assert math.isclose(c.area(), math.pi), PE + f"a circle of radius 1 has area pi, you gave {c.area()}."
    assert s.area() == 9
    assert isinstance(c, m.Shape) and isinstance(s, m.Shape)
    assert s.describe() == "Square with area 9"
    try:
        m.Shape()
        made = True
    except TypeError:
        made = False
    assert not made, KG + "Shape is abstract: making a plain Shape should fail. Don't remove @abstractmethod."


def test_3_total_area():
    shapes = [m.Square(2), m.Circle(1), m.Square(1)]
    assert math.isclose(m.total_area(shapes), 5 + math.pi), PE + f"4 + pi + 1 = {5 + math.pi:.4f}, you gave {m.total_area(shapes)}."
    assert m.total_area([]) == 0


def test_3_composition_playlist():
    p = m.Playlist("Revision beats")
    p.add_song("Focus", 200)
    p.add_song("Flow", 185)
    assert len(p.songs) == 2 and isinstance(p.songs[0], m.Song), KG + "add_song should create a Song object (composition): self.songs.append(Song(title, seconds))."
    assert p.songs[1].title == "Flow"
    assert p.total_seconds() == 385
    q = m.Playlist("Empty")
    assert q.songs == [], KG + "each playlist needs its OWN list. Create self.songs = [] inside __init__, not at class level."


def test_3_aggregation_team():
    class Player:
        def __init__(self, name):
            self.name = name
    ana, ben = Player("Ana"), Player("Ben")
    t = m.Team("Robotics")
    t.add_player(ana)
    t.add_player(ben)
    assert t.players[0] is ana, KG + "aggregation: store the SAME player object you were given, don't make a new one."
    assert t.names() == ["Ana", "Ben"]
