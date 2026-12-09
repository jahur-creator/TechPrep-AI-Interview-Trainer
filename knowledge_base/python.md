# Python

## Q: What is the difference between a list and a tuple in Python?
- id: py-01
- difficulty: easy
- keywords: mutable, immutable, list, tuple, square brackets, parentheses, hashable, faster, fixed
**Model answer:** A list is mutable, so you can add, remove or change items after creation, and it is written with square brackets. A tuple is immutable, written with parentheses, so its contents cannot change once created. Because tuples are immutable and usually hashable they can be used as dictionary keys, and they are slightly faster and lighter in memory. Use a list for a collection that changes and a tuple for fixed records such as coordinates.

## Q: What are *args and **kwargs used for?
- id: py-02
- difficulty: easy
- keywords: variable number, arguments, positional, keyword, tuple, dictionary, unpack, function
**Model answer:** *args lets a function accept any number of positional arguments, which arrive as a tuple. **kwargs lets it accept any number of keyword arguments, which arrive as a dictionary. They are useful for flexible APIs, wrappers and decorators, and the same symbols can be used at call time to unpack a list or dictionary into arguments.

## Q: Explain the difference between a shallow copy and a deep copy.
- id: py-03
- difficulty: medium
- keywords: copy, shallow, deep, nested, reference, deepcopy, independent, object
**Model answer:** A shallow copy creates a new outer object but the inner nested objects are still shared by reference, so changing a nested list in the copy also changes the original. A deep copy, made with copy.deepcopy, recursively copies everything so the new object is fully independent. Use a deep copy when the data has nested mutable objects and you must not affect the original.

## Q: What is a generator and how is it different from a list comprehension?
- id: py-04
- difficulty: medium
- keywords: yield, lazy, memory, iterator, generator, on demand, one at a time, list comprehension
**Model answer:** A generator produces values lazily, one at a time, using yield or a generator expression, so it does not store the whole sequence in memory. A list comprehension builds the entire list immediately. Generators are ideal for large or infinite streams, and they can be consumed only once, while a list can be reused and indexed.

## Q: How do Python dictionaries work internally and why are lookups fast?
- id: py-05
- difficulty: medium
- keywords: hash, hash table, key, average, constant, O(1), collision, hashable, buckets
**Model answer:** A dictionary is implemented as a hash table. The key is passed through a hash function to find where its value is stored, which gives average O(1) lookup, insert and delete. Keys must be hashable, which is why lists cannot be keys. Collisions, where two keys map to the same slot, are resolved with probing, and in the worst case lookups degrade towards O(n).

## Q: What is a decorator in Python? Give a use case.
- id: py-06
- difficulty: hard
- keywords: function, wraps, wrapper, higher-order, modify, behaviour, @, logging, timing, closure, takes a function
**Model answer:** A decorator is a function that takes another function and returns a new function that adds behaviour around it, without changing the original code. It is applied with the @ syntax and relies on closures and first-class functions. Common use cases are logging, timing, authentication checks and caching. functools.wraps should be used inside the wrapper to preserve the original function name and docstring.

## Q: What is the Global Interpreter Lock (GIL) and how does it affect multithreading?
- id: py-07
- difficulty: hard
- keywords: GIL, lock, one thread, CPython, bytecode, CPU-bound, I/O-bound, multiprocessing, threading, parallel
**Model answer:** The GIL is a mutex in CPython that lets only one thread execute Python bytecode at a time. So threads do not give true parallelism for CPU-bound work, but they still help for I/O-bound tasks because the lock is released while waiting. For CPU-bound work you use multiprocessing, native extensions that release the GIL, or other interpreters.

## Q: What is the difference between is and == in Python?
- id: py-08
- difficulty: easy
- keywords: identity, equality, same object, value, memory, compare, None
**Model answer:** == compares values for equality, while is checks identity, meaning whether both names point to the same object in memory. Two equal lists are == but not is. Use is for singletons such as None, for example if x is None.
