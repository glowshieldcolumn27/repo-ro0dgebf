"""String utility functions for common text manipulation operations."""

from src.utils.type_guards import require_string


def capitalize_words(text):
    """Capitalize the first letter of each word in a string."""
    require_string(text)
    return " ".join(word.capitalize() for word in text.split())


def reverse_string(text):
    """Reverse a string."""
    require_string(text)
    return text[::-1]


def truncate(text, max_length, suffix="..."):
    """Truncate a string to a maximum length, adding a suffix if truncated."""
    require_string(text)
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(text) <= max_length:
        return text
    if max_length < len(suffix):
        return text[:max_length]
    return text[: max_length - len(suffix)] + suffix


def count_vowels(text):
    """Count the number of vowels in a string."""
    require_string(text)
    return sum(1 for char in text.lower() if char in "aeiou")


def is_palindrome(text):
    """Check if a string is a palindrome (ignoring case and spaces)."""
    require_string(text)
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]


def snake_to_camel(text):
    """Convert a snake_case string to camelCase."""
    require_string(text)
    components = text.split("_")
    return components[0] + "".join(x.title() for x in components[1:])


def camel_to_snake(text):
    """Convert a camelCase string to snake_case."""
    require_string(text)
    result = []
    for i, char in enumerate(text):
        if char.isupper() and i > 0:
            result.append("_")
        result.append(char.lower())
    return "".join(result)
