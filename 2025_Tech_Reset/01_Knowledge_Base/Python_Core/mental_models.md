# Python Core Imbuement: Mental Models

## 1. Everything is an Object
In Python, variables are just labels (references) pointing to objects in memory.
- **Identity (`id()`)**: The memory address.
- **Type (`type()`)**: The class of the object.
- **Value**: The data it holds.

```python
a = [1, 2, 3]
b = a  # b points to the SAME object as a
b.append(4)
print(a) # [1, 2, 3, 4] -> "Action at a distance"
```

## 2. Scope (LEGB Rule)
Python resolves names in this order:
1.  **L**ocal (Inside function)
2.  **E**nclosing (Nested functions)
3.  **G**lobal (Module level)
4.  **B**uilt-in (Python defaults)

## 3. Iterables vs. Iterators
- **Iterable**: Anything you can loop over (list, str, dict). Has `__iter__()`.
- **Iterator**: The agent that performs the loop. Has `__next__()`.
- **Generator**: A lazy iterator (uses `yield`). Saves memory.

## 4. Decorators
Functions that take a function and return a new function. Used for logging, timing, authentication.
```python
@my_decorator
def my_func():
    pass
# Equivalent to: my_func = my_decorator(my_func)
```

## 5. Context Managers (`with`)
Manage resources (files, locks, connections) automatically.
Ensures `__exit__` is called even if errors occur.
