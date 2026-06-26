"""Comprehensive tests for the string_utils module."""

import pytest

from src.utils.string_utils import (
    capitalize_words,
    reverse_string,
    truncate,
    count_vowels,
    is_palindrome,
    snake_to_camel,
    camel_to_snake,
)


class TestCapitalizeWords:
    def test_simple_sentence(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_all_lowercase(self):
        assert capitalize_words("foo bar baz") == "Foo Bar Baz"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty_string(self):
        assert capitalize_words("") == ""

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            capitalize_words(123)


class TestReverseString:
    def test_simple(self):
        assert reverse_string("hello") == "olleh"

    def test_palindrome(self):
        assert reverse_string("racecar") == "racecar"

    def test_empty_string(self):
        assert reverse_string("") == ""

    def test_single_char(self):
        assert reverse_string("a") == "a"

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            reverse_string(123)


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hello", 10) == "hello"

    def test_truncate_with_suffix(self):
        assert truncate("hello world", 8) == "hello..."

    def test_truncate_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 9, suffix="--") == "hello w--"

    def test_max_length_less_than_suffix(self):
        assert truncate("hello world", 2) == "he"

    def test_zero_length(self):
        assert truncate("hello", 0) == ""

    def test_negative_max_length_raises(self):
        with pytest.raises(ValueError):
            truncate("hello", -1)

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            truncate(123, 5)


class TestCountVowels:
    def test_simple_word(self):
        assert count_vowels("hello") == 2

    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_no_vowels(self):
        assert count_vowels("xyz") == 0

    def test_uppercase_vowels(self):
        assert count_vowels("AEIOU") == 5

    def test_empty_string(self):
        assert count_vowels("") == 0

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            count_vowels(123)


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_ignores_case(self):
        assert is_palindrome("Racecar") is True

    def test_ignores_spaces(self):
        assert is_palindrome("A man a plan a canal Panama") is True

    def test_ignores_punctuation(self):
        assert is_palindrome("Was it a car or a cat I saw?") is True

    def test_empty_string(self):
        assert is_palindrome("") is True

    def test_single_char(self):
        assert is_palindrome("a") is True

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            is_palindrome(123)


class TestSnakeToCamel:
    def test_simple(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_multiple_words(self):
        assert snake_to_camel("my_variable_name") == "myVariableName"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_already_camel(self):
        assert snake_to_camel("helloWorld") == "helloWorld"

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            snake_to_camel(123)


class TestCamelToSnake:
    def test_simple(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_multiple_words(self):
        assert camel_to_snake("myVariableName") == "my_variable_name"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_starts_with_lowercase(self):
        assert camel_to_snake("getElementById") == "get_element_by_id"

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            camel_to_snake(123)
