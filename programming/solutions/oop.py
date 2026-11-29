"""Worked solution for topic 09: Object-oriented programming  (AQA 7517 spec 4.1.2.3)

Try the exercise in programming/09-object-oriented-programming/oop.py first.
This is one good way to do it. Yours can be different and still be right: if the checks pass, it works.
"""

import math
from abc import ABC, abstractmethod


# ★ WARM-UP ─────────────────────────────────────────────

class Rectangle:
    def __init__(self, width, height):
        """Store width and height as attributes: self.width and self.height."""
        self.width = width
        self.height = height

    def area(self):
        """Return width times height."""
        return self.width * self.height

    def perimeter(self):
        """Return the distance all the way round."""
        return 2 * (self.width + self.height)


class Counter:
    def __init__(self):
        """A new counter starts at 0. Store it in self.value."""
        self.value = 0

    def increment(self):
        """Add 1 to the counter."""
        self.value = self.value + 1

    def reset(self):
        """Set the counter back to 0."""
        self.value = 0


# ★★ CORE ───────────────────────────────────────────────

class BankAccount:
    def __init__(self, owner):
        """Store the owner's name in self.owner. The balance starts at 0 and must be PRIVATE:
        store it as self.__balance (two underscores), so code outside the class can't change it."""
        self.owner = owner
        self.__balance = 0

    def deposit(self, amount):
        """Add amount to the balance. If amount is 0 or less, raise ValueError instead."""
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.__balance = self.__balance + amount

    def withdraw(self, amount):
        """Take amount off the balance. Raise ValueError if amount is 0 or less, or more than the balance."""
        if amount <= 0 or amount > self.__balance:
            raise ValueError("invalid withdrawal")
        self.__balance = self.__balance - amount

    def get_balance(self):
        """Return the balance. This 'getter' is the only way to read it from outside."""
        return self.__balance


class Animal:
    def __init__(self, name):
        """Store the animal's name in self.name."""
        self.name = name

    def speak(self):
        """A general animal makes the sound "...". Subclasses OVERRIDE this."""
        return "..."

    def introduce(self):
        """Return e.g. "Rex says Woof". Call self.speak(), so each subclass uses its own sound."""
        return self.name + " says " + self.speak()


class Dog(Animal):
    def __init__(self, name, trick):
        """A Dog is an Animal that also knows a trick. Call super().__init__(name) to set the name,
        then store self.trick."""
        super().__init__(name)
        self.trick = trick

    def speak(self):
        """Override: a dog says "Woof"."""
        return "Woof"

    def show_trick(self):
        """Return e.g. "Rex can roll over"."""
        return self.name + " can " + self.trick


class Cat(Animal):
    def speak(self):
        """Override: a cat says "Meow". (Cat doesn't need its own __init__: it inherits Animal's.)"""
        return "Meow"


# ★★★ EXAM STRETCH ──────────────────────────────────────

class Shape(ABC):
    """An ABSTRACT class: you can't make a plain Shape, only its subclasses."""

    @abstractmethod
    def area(self):
        """Already written for you: every subclass MUST override this."""
        pass

    def describe(self):
        """Already written for you. Polymorphism: this works for any subclass, calling its own area()."""
        return type(self).__name__ + " with area " + str(round(self.area(), 2))


class Circle(Shape):
    def __init__(self, radius):
        """Store self.radius."""
        self.radius = radius

    def area(self):
        """pi times radius squared. Use math.pi."""
        return math.pi * self.radius ** 2


class Square(Shape):
    def __init__(self, side):
        """Store self.side."""
        self.side = side

    def area(self):
        """side times side."""
        return self.side * self.side


def total_area(shapes):
    """Return the total area of a list of shapes of ANY kind. You don't need to check which kind
    each one is: just call .area() and let polymorphism do the work."""
    total = 0
    for s in shapes:
        total = total + s.area()
    return total


class Song:
    def __init__(self, title, seconds):
        """Store self.title and self.seconds."""
        self.title = title
        self.seconds = seconds


class Playlist:
    """COMPOSITION: a Playlist creates and owns its Song objects. Delete the playlist and its songs go too."""

    def __init__(self, name):
        """Store self.name and start self.songs as an empty list."""
        self.name = name
        self.songs = []

    def add_song(self, title, seconds):
        """Create a NEW Song object from title and seconds, and add it to self.songs."""
        self.songs.append(Song(title, seconds))

    def total_seconds(self):
        """Return the total length of all the songs."""
        total = 0
        for song in self.songs:
            total = total + song.seconds
        return total


class Team:
    """AGGREGATION: a Team holds Player objects that already exist on their own.
    If the team is disbanded, the players still exist."""

    def __init__(self, name):
        """Store self.name and start self.players as an empty list."""
        self.name = name
        self.players = []

    def add_player(self, player):
        """Add an EXISTING player object to the team (don't create a new one)."""
        self.players.append(player)

    def names(self):
        """Return a list of the players' names, in the order they joined. Each player has a .name."""
        result = []
        for p in self.players:
            result.append(p.name)
        return result
