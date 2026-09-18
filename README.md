# Escondite

Escondite is a simple caching library for Python that allows you to store and retrieve data with string keys.

Escondite is used by the [Bolinette project](https://github.com/bolinette) to cache classes at script load time.

```python
from escondite import Cache

cache = Cache()


class MyClass:
    pass


cache.add("stored_classes", MyClass)

assert "stored_classes" in cache
assert cache.get("stored_classes") == {MyClass}
```

## Installation

```shell
$ pip install escondite  # or use your preferred package manager
```

## Requirements

Escondite requires Python 3.13 (or newer) and no other dependencies.

## Usage

Escondite provides a `Cache` class that can be used as a singleton or instantiated as needed.
You can also use the default user cache instance `__user_cache__` to store everything in a single global cache.

```python
from collections.abc import Callable
from escondite import Cache, __user_cache__


def cache_class[**P, T](cls: Callable[P, T], *, cache: Cache | None = None) -> Callable[P, T]:
    Cache.with_fallback(cache).add("stored_classes", cls)
    return cls


@cache_class
class MyClass:
    pass


assert "stored_classes" in __user_cache__
assert __user_cache__.get("stored_classes") == {MyClass}
```

In this example, the `cache_class` decorator adds the decorated class to the cache under the key `'stored_classes'`.
If the cache function is called without a specific cache, it uses the global `__user_cache__` instance with the `with_fallback` method.

A key holds a set, so adding the same value twice stores it once, and the order values were added in is not kept.
`get` raises a `KeyError` on a key that was never used, unless it is called with `raises=False`, which returns an empty set instead.
It also takes a `hint`, which types the returned set for the type checker without checking anything at runtime.

```python
from escondite import Cache

cache = Cache()

assert cache.get("nothing_here", raises=False) == set()

cache.add("counts", 1)
cache.add("counts", 1)
assert cache.get("counts", hint=int) == {1}
```

Two caches can be merged with `|`, which is how an application layers its own registrations over the ones a library collected.
The result is a new cache, and neither operand is modified.

```python
from escondite import Cache

library = Cache()
library.add("services", "from_library")

application = Cache()
application.add("services", "from_application")

merged = library | application
assert merged.get("services") == {"from_library", "from_application"}
```

## Reference

| Member                       | Behaviour                                                             |
| ---------------------------- | --------------------------------------------------------------------- |
| `add(key, value)`            | Adds a value to the set under a key, creating the key if needed       |
| `get(key, hint=, raises=)`   | Returns the set under a key, raises `KeyError` unless `raises=False`  |
| `remove(key, value)`         | Removes one value, raises `KeyError` when the key or value is unknown |
| `delete(key)`                | Removes a key and everything under it                                 |
| `init(key)`                  | Creates an empty set under a key                                      |
| `clear()`                    | Empties the whole cache                                               |
| `key in cache`, `len(cache)` | Tests a key, counts the keys                                          |
| `cache1 \| cache2`           | Merges two caches into a new one                                      |
| `Cache.with_fallback(cache)` | Returns `cache`, or `__user_cache__` when it is `None`                |

## License

Escondite is released under the MIT license, see [LICENSE.txt](LICENSE.txt).
