"""Comprehensive tests for the math_utils module."""

import pytest

from src.utils.math_utils import (
    factorial,
    fibonacci,
    is_prime,
    gcd,
    lcm,
    clamp,
    mean,
    median,
)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_five(self):
        assert factorial(5) == 120

    def test_ten(self):
        assert factorial(10) == 3628800

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            factorial(-1)

    def test_type_error_on_float(self):
        with pytest.raises(TypeError):
            factorial(3.5)

    def test_type_error_on_string(self):
        with pytest.raises(TypeError):
            factorial("5")


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == 0

    def test_one(self):
        assert fibonacci(1) == 1

    def test_small_values(self):
        assert fibonacci(2) == 1
        assert fibonacci(3) == 2
        assert fibonacci(4) == 3
        assert fibonacci(5) == 5

    def test_ten(self):
        assert fibonacci(10) == 55

    def test_negative_raises(self):
        with pytest.raises(ValueError):
            fibonacci(-1)

    def test_type_error_on_float(self):
        with pytest.raises(TypeError):
            fibonacci(3.5)


class TestIsPrime:
    def test_two_is_prime(self):
        assert is_prime(2) is True

    def test_three_is_prime(self):
        assert is_prime(3) is True

    def test_four_is_not_prime(self):
        assert is_prime(4) is False

    def test_large_prime(self):
        assert is_prime(97) is True

    def test_large_composite(self):
        assert is_prime(100) is False

    def test_one_is_not_prime(self):
        assert is_prime(1) is False

    def test_zero_is_not_prime(self):
        assert is_prime(0) is False

    def test_negative_is_not_prime(self):
        assert is_prime(-5) is False

    def test_even_number(self):
        assert is_prime(8) is False

    def test_odd_composite(self):
        assert is_prime(9) is False
        assert is_prime(25) is False

    def test_type_error_on_float(self):
        with pytest.raises(TypeError):
            is_prime(3.5)


class TestGcd:
    def test_simple(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same_number(self):
        assert gcd(5, 5) == 5

    def test_one_zero(self):
        assert gcd(5, 0) == 5
        assert gcd(0, 5) == 5

    def test_both_zero(self):
        assert gcd(0, 0) == 0

    def test_negative_numbers(self):
        assert gcd(-12, 8) == 4

    def test_type_error_on_float(self):
        with pytest.raises(TypeError):
            gcd(3.5, 2)


class TestLcm:
    def test_simple(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(3, 7) == 21

    def test_same_number(self):
        assert lcm(5, 5) == 5

    def test_one_zero(self):
        assert lcm(0, 5) == 0

    def test_both_zero(self):
        assert lcm(0, 0) == 0

    def test_type_error_on_float(self):
        with pytest.raises(TypeError):
            lcm(3.5, 2)


class TestClamp:
    def test_value_in_range(self):
        assert clamp(5, 0, 10) == 5

    def test_value_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_value_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_value_at_min(self):
        assert clamp(0, 0, 10) == 0

    def test_value_at_max(self):
        assert clamp(10, 0, 10) == 10

    def test_min_equals_max(self):
        assert clamp(5, 3, 3) == 3

    def test_invalid_range_raises(self):
        with pytest.raises(ValueError):
            clamp(5, 10, 0)


class TestMean:
    def test_simple(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_value(self):
        assert mean([42]) == 42.0

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_negative_values(self):
        assert mean([-1, 1]) == 0.0

    def test_empty_list_raises(self):
        with pytest.raises(ValueError):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 2, 3, 4, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_value(self):
        assert median([42]) == 42

    def test_unsorted_input(self):
        assert median([5, 1, 3, 2, 4]) == 3

    def test_with_duplicates(self):
        assert median([1, 1, 1]) == 1

    def test_empty_list_raises(self):
        with pytest.raises(ValueError):
            median([])


class TestInputValidation:
    """Tests for input validation and error propagation."""

    def test_mean_non_list_raises_typeerror(self):
        with pytest.raises(TypeError, match="Expected a list or tuple"):
            mean("not a list")

    def test_mean_non_numeric_item_raises_typeerror(self):
        with pytest.raises(TypeError, match="Expected numeric value at index 2"):
            mean([1, 2, "three"])

    def test_mean_none_item_raises_typeerror(self):
        with pytest.raises(TypeError, match="Expected numeric value at index 0"):
            mean([None])

    def test_mean_accepts_tuple(self):
        assert mean((1, 2, 3)) == 2.0

    def test_median_non_list_raises_typeerror(self):
        with pytest.raises(TypeError, match="Expected a list or tuple"):
            median(42)

    def test_median_non_numeric_item_raises_typeerror(self):
        with pytest.raises(TypeError, match="Expected numeric value at index 1"):
            median([1, "two", 3])

    def test_median_accepts_tuple(self):
        assert median((1, 2, 3)) == 2
