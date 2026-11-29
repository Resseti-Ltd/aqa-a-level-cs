"""Topic 09: Object-oriented programming  (AQA 7517 spec 4.1.2.3)

WHAT TO DO
  Read the README.md in this folder first (it's shown on GitHub below the file list).
  Each function below has a description in triple quotes saying what it should do.
  Replace each `raise NotImplementedError` line with your own code.
  Start with the ★ Warm-up ones, then ★★ Core, then ★★★ Exam stretch.
  Don't rename anything, or the checker can't find your work.

CHECK YOUR WORK
  Save this file (Ctrl+S, or Cmd+S on a Mac).
  Then open check.py in the main folder in IDLE, press F5 and pick "09-object-oriented-programming".
"""

import math
from abc import ABC, abstractmethod


# ★ WARM-UP ─────────────────────────────────────────────

class Rectangle:
    def __init__(self, width, height):
        """Store width and height as attributes: self.width and self.height."""
        raise NotImplementedError  # TODO: replace this line with your code

    def area(self):
        """Return width times height."""
        raise NotImplementedError  # TODO: replace this line with your code

    def perimeter(self):
        """Return the distance all the way round."""
        raise NotImplementedError  # TODO: replace this line with your code


class Counter:
    def __init__(self):
        """A new counter starts at 0. Store it in self.value."""
        raise NotImplementedError  # TODO: replace this line with your code

    def increment(self):
        """Add 1 to the counter."""
        raise NotImplementedError  # TODO: replace this line with your code

    def reset(self):
        """Set the counter back to 0."""
        raise NotImplementedError  # TODO: replace this line with your code


# ★★ CORE ───────────────────────────────────────────────

class BankAccount:
    def __init__(self, owner):
        """Store the owner's name in self.owner. The balance starts at 0 and must be PRIVATE:
        store it as self.__balance (two underscores), so code outside the class can't change it."""
        raise NotImplementedError  # TODO: replace this line with your code

    def deposit(self, amount):
        """Add amount to the balance. If amount is 0 or less, raise ValueError instead."""
        raise NotImplementedError  # TODO: replace this line with your code

    def withdraw(self, amount):
        """Take amount off the balance. Raise ValueError if amount is 0 or less, or more than the balance."""
        raise NotImplementedError  # TODO: replace this line with your code

    def get_balance(self):
        """Return the balance. This 'getter' is the only way to read it from outside."""
        raise NotImplementedError  # TODO: replace this line with your code


class Animal:
    def __init__(self, name):
        """Store the animal's name in self.name."""
        raise NotImplementedError  # TODO: replace this line with your code

    def speak(self):
        """A general animal makes the sound "...". Subclasses OVERRIDE this."""
        raise NotImplementedError  # TODO: replace this line with your code

    def introduce(self):
        """Return e.g. "Rex says Woof". Call self.speak(), so each subclass uses its own sound."""
        raise NotImplementedError  # TODO: replace this line with your code


class Dog(Animal):
    def __init__(self, name, trick):
        """A Dog is an Animal that also knows a trick. Call super().__init__(name) to set the name,
        then store self.trick."""
        raise NotImplementedError  # TODO: replace this line with your code

    def speak(self):
        """Override: a dog says "Woof"."""
        raise NotImplementedError  # TODO: replace this line with your code

    def show_trick(self):
        """Return e.g. "Rex can roll over"."""
        raise NotImplementedError  # TODO: replace this line with your code


class Cat(Animal):
    def speak(self):
        """Override: a cat says "Meow". (Cat doesn't need its own __init__: it inherits Animal's.)"""
        raise NotImplementedError  # TODO: replace this line with your code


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
        raise NotImplementedError  # TODO: replace this line with your code

    def area(self):
        """pi times radius squared. Use math.pi."""
        raise NotImplementedError  # TODO: replace this line with your code


class Square(Shape):
    def __init__(self, side):
        """Store self.side."""
        raise NotImplementedError  # TODO: replace this line with your code

    def area(self):
        """side times side."""
        raise NotImplementedError  # TODO: replace this line with your code


def total_area(shapes):
    """Return the total area of a list of shapes of ANY kind. You don't need to check which kind
    each one is: just call .area() and let polymorphism do the work."""
    raise NotImplementedError  # TODO: replace this line with your code


class Song:
    def __init__(self, title, seconds):
        """Store self.title and self.seconds."""
        raise NotImplementedError  # TODO: replace this line with your code


class Playlist:
    """COMPOSITION: a Playlist creates and owns its Song objects. Delete the playlist and its songs go too."""

    def __init__(self, name):
        """Store self.name and start self.songs as an empty list."""
        raise NotImplementedError  # TODO: replace this line with your code

    def add_song(self, title, seconds):
        """Create a NEW Song object from title and seconds, and add it to self.songs."""
        raise NotImplementedError  # TODO: replace this line with your code

    def total_seconds(self):
        """Return the total length of all the songs."""
        raise NotImplementedError  # TODO: replace this line with your code


class Team:
    """AGGREGATION: a Team holds Player objects that already exist on their own.
    If the team is disbanded, the players still exist."""

    def __init__(self, name):
        """Store self.name and start self.players as an empty list."""
        raise NotImplementedError  # TODO: replace this line with your code

    def add_player(self, player):
        """Add an EXISTING player object to the team (don't create a new one)."""
        raise NotImplementedError  # TODO: replace this line with your code

    def names(self):
        """Return a list of the players' names, in the order they joined. Each player has a .name."""
        raise NotImplementedError  # TODO: replace this line with your code
