# Chapter 17 Exercise 1 - Ask a Virtual Assistant

## What are some pros and cons of object-oriented programming?

Object-oriented programming can make larger programs easier to organize because related data and functions can be grouped together in classes. It can also help with code reuse through inheritance and make programs easier to expand later.

A downside is that object-oriented programming can make simple programs more complicated than they need to be. Large inheritance structures can also make it harder to tell where a method comes from or what code is actually running.

## What does it mean to "favor composition over inheritance"?

Composition means building an object by giving it other objects to work with instead of always creating subclasses.

A common way to think about it is:

- Inheritance is an "is-a" relationship.
- Composition is a "has-a" relationship.

For example, a `SportsCar` is a type of `Car`, so inheritance could make sense. A `Car` has an `Engine`, so composition makes more sense there.

Composition can make code more flexible because the parts of an object can be changed without creating a large inheritance tree.

## What is the Liskov substitution principle?

The Liskov substitution principle says that an object of a child class should be able to replace an object of its parent class without breaking the program.

For example, if a function is designed to work with a `Deck`, it should also work with a `Hand` if `Hand` inherits from `Deck`.

A child class can add new features, but it should still behave in a way that is compatible with the parent class.

## Is Python an object-oriented language?

Yes. Python supports classes, objects, inheritance, polymorphism, and special methods such as `__str__` and `__eq__`.

Python is also a multi-paradigm language, so programs do not have to use object-oriented programming. Python can also be written in procedural or functional styles.

## What are the requirements for a set to be totally ordered?

A set is totally ordered if every pair of elements can be compared consistently.

A total order should be:

- Reflexive
- Antisymmetric
- Transitive
- Total, meaning any two elements can be compared

In Chapter 17, the `Card` class becomes totally ordered by defining comparison methods so that any two cards can be compared consistently.
