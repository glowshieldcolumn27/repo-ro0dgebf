"""Data validation utility functions."""

import re


def is_valid_email(email):
    """Validate an email address format."""
    if not isinstance(email, str):
        raise TypeError("Input must be a string")
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url):
    """Validate a URL format."""
    if not isinstance(url, str):
        raise TypeError("Input must be a string")
    pattern = r"^https?://[a-zA-Z0-9.-]+(?:\.[a-zA-Z]{2,})(?:/[^\s]*)?$"
    return bool(re.match(pattern, url))


def is_valid_ip(ip):
    """Validate an IPv4 address."""
    if not isinstance(ip, str):
        raise TypeError("Input must be a string")
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):
                return False
        except ValueError:
            return False
    return True


def is_strong_password(password):
    """Check if a password meets strength requirements.

    Requirements:
    - At least 8 characters
    - Contains uppercase and lowercase letters
    - Contains at least one digit
    - Contains at least one special character
    """
    if not isinstance(password, str):
        raise TypeError("Input must be a string")
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_phone(phone):
    """Validate a US phone number format."""
    if not isinstance(phone, str):
        raise TypeError("Input must be a string")
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    pattern = r"^(\+1)?[2-9]\d{2}[2-9]\d{6}$"
    return bool(re.match(pattern, cleaned))


def sanitize_html(text):
    """Remove HTML tags and dangerous patterns from a string.

    Strips all HTML/XML tags (including unclosed tags, comments, and
    CDATA sections) and removes javascript:/data: URI schemes that
    could enable XSS when the output is embedded in HTML attributes.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    # Remove HTML comments (which may contain '>' characters)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    # Remove CDATA sections
    text = re.sub(r"<!\[CDATA\[.*?\]\]>", "", text, flags=re.DOTALL)
    # Remove complete tags (opening, closing, self-closing)
    text = re.sub(r"<[^>]+>", "", text)
    # Remove unclosed tags (e.g. '<script' without closing '>')
    text = re.sub(r"<[^>]*$", "", text)
    text = re.sub(r"^[^<]*>", "", text)
    # Remove dangerous URI schemes
    text = re.sub(r"javascript\s*:", "", text, flags=re.IGNORECASE)
    text = re.sub(r"data\s*:", "", text, flags=re.IGNORECASE)
    return text


def validate_date_format(date_string, fmt="%Y-%m-%d"):
    """Validate that a date string matches the expected format."""
    if not isinstance(date_string, str):
        raise TypeError("Input must be a string")
    from datetime import datetime

    try:
        datetime.strptime(date_string, fmt)
        return True
    except ValueError:
        return False
