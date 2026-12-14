# Chapter 18 - Python Extras

## Exercise 1 - Ask a Virtual Assistant

### What are the methods and operators of Python's `set` class?

A set stores unique elements. Some common operations are:

- `add()` adds an item.
- `remove()` removes an item.
- `discard()` removes an item without causing an error if it is missing.
- `union()` or `|` combines sets.
- `intersection()` or `&` finds shared elements.
- `difference()` or `-` finds elements that only appear in the first set.
- `<=` checks whether one set is a subset of another.

Sets are especially useful when duplicates do not matter.

### What are the methods and operators of Python's `Counter` class?

`Counter` is part of the `collections` module. It counts how many times each value appears.

Useful features include:

- `Counter(sequence)` creates a Counter.
- `most_common()` returns the most common values.
- `elements()` repeats each element based on its count.
- `+` combines counts.
- `-` subtracts counts.
- `&` and `|` can perform Counter-style intersections and unions.

Unlike a normal dictionary, asking for a missing key returns `0`.

### What is the difference between a list comprehension and a generator expression?

A list comprehension creates the entire list immediately.

Example:

```python
[x * 2 for x in range(5)]
```

A generator expression produces values as they are needed instead of storing the whole list.

Example:

```python
(x * 2 for x in range(5))
```

Generator expressions can save memory when working with large amounts of data.

### When should I use `namedtuple` instead of a regular class?

A `namedtuple` is useful for simple objects that mainly store a few values and do not need much extra behavior.

For example, a point with only `x` and `y` values can be represented very simply with a named tuple.

A regular class is better when an object needs more methods, changing attributes, or more complicated behavior.

### What are some uses of packing and unpacking keyword arguments?

`**kwargs` can collect keyword arguments into a dictionary.

Example:

```python
def show_values(**kwargs):
    print(kwargs)
```

The `**` operator can also unpack a dictionary when calling a function.

This can be useful when a function has many optional settings or when arguments are already stored in a dictionary.

### How does `unittest` do test discovery?

`unittest` looks for classes that inherit from `TestCase`. Inside those classes, it looks for methods whose names begin with `test`.

Those methods are then run automatically as tests.

### What are some commonly used `unittest.TestCase` methods besides `assertEqual`?

Some common ones are:

- `assertTrue()`
- `assertFalse()`
- `assertNotEqual()`
- `assertIsNone()`
- `assertIn()`
- `assertGreater()`
- `assertLess()`
- `assertRaises()`

These methods make it easier to test different kinds of expected results.

### What are the pros and cons of `doctest` and `unittest`?

`doctest` is simple and works well for small examples because tests can be placed directly inside docstrings. It also helps keep examples in documentation accurate.

However, it can become difficult to manage when tests get larger or more complicated.

`unittest` takes more setup, but it is better for larger test suites. It provides organized test classes, many assertion methods, and clearer reports when a test fails.
