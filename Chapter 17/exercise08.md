# Chapter 17 Exercise 8 - Kangaroo Problem

The problem is caused by this part of the constructor:

```python
def __init__(self, name, contents=[]):
```

The empty list is created only once when the function is defined. That same list is then reused by every `Kangaroo` object that does not receive its own `contents` argument.

Because of that, `Kanga` and `Roo` both point to the same list. When items are added to Kanga's pouch, they also appear in Roo's pouch.

A safer version is:

```python
class Kangaroo:
    def __init__(self, name, contents=None):
        self.name = name

        if contents is None:
            contents = []

        self.contents = contents
```

Now each Kangaroo created without a contents list gets its own separate empty list.

This is a good example of why mutable objects like lists should usually not be used as default argument values.
