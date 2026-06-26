"""String utility functions for common text manipulation operations."""


def capitalize_words(text):
    """Capitalize the first letter of each word in a string."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    return " ".join(word.capitalize() for word in text.split())


def reverse_string(text):
    """Reverse a string."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    return text[::-1]


def truncate(text, max_length, suffix="..."):
    """Truncate a string to a maximum length, adding a suffix if truncated."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(text) <= max_length:
        return text
    if max_length < len(suffix):
        return text[:max_length]
    return text[: max_length - len(suffix)] + suffix


def count_vowels(text):
    """Count the number of vowels in a string."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    return sum(1 for char in text.lower() if char in "aeiou")


def is_palindrome(text):
    """Check if a string is a palindrome (ignoring case and spaces)."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]


def snake_to_camel(text):
    """Convert a snake_case string to camelCase."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    components = text.split("_")
    return components[0] + "".join(x.title() for x in components[1:])


def camel_to_snake(text):
    """Convert a camelCase string to snake_case."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    result = []
    for i, char in enumerate(text):
        if char.isupper() and i > 0:
            result.append("_")
        result.append(char.lower())
    return "".join(result)
