"""Comprehensive tests for the data_structures module."""

import pytest

from src.utils.data_structures import (
    Stack,
    Queue,
    LRUCache,
    flatten,
    chunk_list,
    unique_ordered,
)


class TestStack:
    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek(self):
        s = Stack()
        s.push(42)
        assert s.peek() == 42
        assert s.size() == 1

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty() is True
        s.push(1)
        assert s.is_empty() is False

    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push("a")
        s.push("b")
        assert s.size() == 2

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError):
            s.pop()

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError):
            s.peek()

    def test_lifo_order(self):
        s = Stack()
        for i in range(5):
            s.push(i)
        result = [s.pop() for _ in range(5)]
        assert result == [4, 3, 2, 1, 0]


class TestQueue:
    def test_enqueue_and_dequeue(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert q.dequeue() == 1
        assert q.dequeue() == 2

    def test_front(self):
        q = Queue()
        q.enqueue(42)
        assert q.front() == 42
        assert q.size() == 1

    def test_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        q.enqueue(1)
        assert q.is_empty() is False

    def test_size(self):
        q = Queue()
        assert q.size() == 0
        q.enqueue("a")
        q.enqueue("b")
        assert q.size() == 2

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.dequeue()

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.front()

    def test_fifo_order(self):
        q = Queue()
        for i in range(5):
            q.enqueue(i)
        result = [q.dequeue() for _ in range(5)]
        assert result == [0, 1, 2, 3, 4]


class TestLRUCache:
    def test_put_and_get(self):
        cache = LRUCache(3)
        cache.put("a", 1)
        assert cache.get("a") == 1

    def test_get_missing_returns_none(self):
        cache = LRUCache(3)
        assert cache.get("missing") is None

    def test_eviction_on_capacity(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.put("c", 3)
        assert cache.get("a") is None
        assert cache.get("b") == 2
        assert cache.get("c") == 3

    def test_access_updates_order(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.get("a")  # Access "a" to make it recent
        cache.put("c", 3)  # Should evict "b" not "a"
        assert cache.get("a") == 1
        assert cache.get("b") is None
        assert cache.get("c") == 3

    def test_update_existing_key(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("a", 10)
        assert cache.get("a") == 10
        assert cache.size() == 1

    def test_size(self):
        cache = LRUCache(5)
        cache.put("a", 1)
        cache.put("b", 2)
        assert cache.size() == 2

    def test_capacity_property(self):
        cache = LRUCache(10)
        assert cache.capacity == 10

    def test_invalid_capacity_raises(self):
        with pytest.raises(ValueError):
            LRUCache(0)
        with pytest.raises(ValueError):
            LRUCache(-1)
        with pytest.raises(ValueError):
            LRUCache("abc")


class TestFlatten:
    def test_flat_list(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_nested_list(self):
        assert flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]

    def test_deeply_nested(self):
        assert flatten([[[1]], [[2]], [[3]]]) == [1, 2, 3]

    def test_empty_list(self):
        assert flatten([]) == []

    def test_empty_nested_lists(self):
        assert flatten([[], [[]], [1]]) == [1]

    def test_mixed_types(self):
        assert flatten([1, ["a", 2], [True]]) == [1, "a", 2, True]

    def test_max_depth_exceeded_raises(self):
        # Build a list nested deeper than the limit
        deep = [42]
        for _ in range(10):
            deep = [deep]
        with pytest.raises(RecursionError, match="Maximum nesting depth"):
            flatten(deep, max_depth=5)

    def test_custom_max_depth_allows_deeper(self):
        deep = [42]
        for _ in range(50):
            deep = [deep]
        assert flatten(deep, max_depth=200) == [42]

    def test_default_depth_handles_normal_nesting(self):
        deep = [42]
        for _ in range(90):
            deep = [deep]
        assert flatten(deep) == [42]


class TestChunkList:
    def test_even_chunks(self):
        assert chunk_list([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_chunks(self):
        assert chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_single_element_chunks(self):
        assert chunk_list([1, 2, 3], 1) == [[1], [2], [3]]

    def test_chunk_larger_than_list(self):
        assert chunk_list([1, 2], 5) == [[1, 2]]

    def test_empty_list(self):
        assert chunk_list([], 3) == []

    def test_invalid_chunk_size_zero(self):
        with pytest.raises(ValueError):
            chunk_list([1, 2], 0)

    def test_invalid_chunk_size_negative(self):
        with pytest.raises(ValueError):
            chunk_list([1, 2], -1)

    def test_invalid_chunk_size_string(self):
        with pytest.raises(ValueError):
            chunk_list([1, 2], "abc")


class TestUniqueOrdered:
    def test_with_duplicates(self):
        assert unique_ordered([1, 2, 2, 3, 1, 4]) == [1, 2, 3, 4]

    def test_no_duplicates(self):
        assert unique_ordered([1, 2, 3]) == [1, 2, 3]

    def test_all_same(self):
        assert unique_ordered([5, 5, 5, 5]) == [5]

    def test_empty_list(self):
        assert unique_ordered([]) == []

    def test_preserves_order(self):
        assert unique_ordered([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_strings(self):
        assert unique_ordered(["b", "a", "b", "c"]) == ["b", "a", "c"]


class TestInputValidation:
    """Tests for input validation and error propagation."""

    def test_flatten_non_list_raises_typeerror(self):
        with pytest.raises(TypeError, match="Expected a list"):
            flatten("not a list")

    def test_flatten_tuple_raises_typeerror(self):
        with pytest.raises(TypeError, match="Expected a list"):
            flatten((1, 2, 3))

    def test_flatten_none_raises_typeerror(self):
        with pytest.raises(TypeError, match="Expected a list"):
            flatten(None)

    def test_chunk_list_non_list_raises_typeerror(self):
        with pytest.raises(TypeError, match="Expected a list"):
            chunk_list("abc", 2)

    def test_chunk_list_tuple_raises_typeerror(self):
        with pytest.raises(TypeError, match="Expected a list"):
            chunk_list((1, 2, 3), 2)

    def test_unique_ordered_non_list_raises_typeerror(self):
        with pytest.raises(TypeError, match="Expected a list"):
            unique_ordered("abc")

    def test_unique_ordered_unhashable_items_raises_typeerror(self):
        with pytest.raises(TypeError, match="Unhashable item at index"):
            unique_ordered([{"a": 1}, {"b": 2}])
