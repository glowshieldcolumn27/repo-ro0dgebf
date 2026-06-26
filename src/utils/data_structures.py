"""Custom data structure utilities."""


class Stack:
    """A simple stack implementation using a list."""

    def __init__(self):
        self._items = []

    def push(self, item):
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self):
        """Pop an item from the stack."""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Peek at the top item without removing it."""
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]

    def is_empty(self):
        """Check if the stack is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the stack."""
        return len(self._items)


class Queue:
    """A simple queue implementation using a list."""

    def __init__(self):
        self._items = []

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item."""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.pop(0)

    def front(self):
        """Peek at the front item without removing it."""
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self._items[0]

    def is_empty(self):
        """Check if the queue is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the queue."""
        return len(self._items)


class LRUCache:
    """A Least Recently Used (LRU) cache implementation."""

    def __init__(self, capacity):
        if not isinstance(capacity, int) or capacity <= 0:
            raise ValueError("Capacity must be a positive integer")
        self._capacity = capacity
        self._cache = {}
        self._order = []

    def get(self, key):
        """Get a value from the cache. Returns None if not found."""
        if key in self._cache:
            self._order.remove(key)
            self._order.append(key)
            return self._cache[key]
        return None

    def put(self, key, value):
        """Put a key-value pair into the cache."""
        if key in self._cache:
            self._order.remove(key)
        elif len(self._cache) >= self._capacity:
            oldest = self._order.pop(0)
            del self._cache[oldest]
        self._cache[key] = value
        self._order.append(key)

    def size(self):
        """Return the current size of the cache."""
        return len(self._cache)

    @property
    def capacity(self):
        """Return the capacity of the cache."""
        return self._capacity


def flatten(nested_list, max_depth=100):
    """Flatten a nested list into a single list.

    Args:
        nested_list: The list to flatten.
        max_depth: Maximum recursion depth (default 100). Prevents
            stack overflow from maliciously crafted deeply-nested input.

    Raises:
        TypeError: If nested_list is not a list.
        RecursionError: If nesting exceeds max_depth.
    """
    if not isinstance(nested_list, list):
        raise TypeError(
            f"Expected a list, got {type(nested_list).__name__}"
        )

    def _flatten(lst, current_depth):
        if current_depth > max_depth:
            raise RecursionError(
                f"Maximum nesting depth ({max_depth}) exceeded"
            )
        result = []
        for item in lst:
            if isinstance(item, list):
                result.extend(_flatten(item, current_depth + 1))
            else:
                result.append(item)
        return result

    return _flatten(nested_list, 0)


def chunk_list(lst, chunk_size):
    """Split a list into chunks of a specified size.

    Raises:
        TypeError: If lst is not a list.
        ValueError: If chunk_size is not a positive integer.
    """
    if not isinstance(lst, list):
        raise TypeError(
            f"Expected a list, got {type(lst).__name__}"
        )
    if not isinstance(chunk_size, int) or chunk_size <= 0:
        raise ValueError("chunk_size must be a positive integer")
    return [lst[i : i + chunk_size] for i in range(0, len(lst), chunk_size)]


def unique_ordered(lst):
    """Return unique elements preserving order.

    Raises:
        TypeError: If lst is not a list or contains unhashable items.
    """
    if not isinstance(lst, list):
        raise TypeError(
            f"Expected a list, got {type(lst).__name__}"
        )
    seen = set()
    result = []
    for i, item in enumerate(lst):
        try:
            if item not in seen:
                seen.add(item)
                result.append(item)
        except TypeError as e:
            raise TypeError(
                f"Unhashable item at index {i}: {e}"
            ) from e
    return result
