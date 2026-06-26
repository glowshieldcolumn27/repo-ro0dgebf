"""Comprehensive tests for the validation module."""

import pytest

from src.utils.validation import (
    is_valid_email,
    is_valid_url,
    is_valid_ip,
    is_strong_password,
    is_valid_phone,
    sanitize_html,
    validate_date_format,
)


class TestIsValidEmail:
    def test_valid_simple_email(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_email_with_dots(self):
        assert is_valid_email("first.last@example.com") is True

    def test_valid_email_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_valid_email_with_subdomain(self):
        assert is_valid_email("user@mail.example.co.uk") is True

    def test_invalid_email_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_invalid_email_no_domain(self):
        assert is_valid_email("user@") is False

    def test_invalid_email_no_tld(self):
        assert is_valid_email("user@example") is False

    def test_invalid_email_spaces(self):
        assert is_valid_email("user @example.com") is False

    def test_empty_string(self):
        assert is_valid_email("") is False

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            is_valid_email(123)


class TestIsValidUrl:
    def test_valid_http_url(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https_url(self):
        assert is_valid_url("https://example.com") is True

    def test_valid_url_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_invalid_url_no_scheme(self):
        assert is_valid_url("example.com") is False

    def test_invalid_url_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_empty_string(self):
        assert is_valid_url("") is False

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            is_valid_url(123)


class TestIsValidIp:
    def test_valid_ip(self):
        assert is_valid_ip("192.168.1.1") is True

    def test_valid_ip_zeros(self):
        assert is_valid_ip("0.0.0.0") is True

    def test_valid_ip_max(self):
        assert is_valid_ip("255.255.255.255") is True

    def test_invalid_ip_out_of_range(self):
        assert is_valid_ip("256.1.1.1") is False

    def test_invalid_ip_too_few_octets(self):
        assert is_valid_ip("192.168.1") is False

    def test_invalid_ip_too_many_octets(self):
        assert is_valid_ip("192.168.1.1.1") is False

    def test_invalid_ip_letters(self):
        assert is_valid_ip("abc.def.ghi.jkl") is False

    def test_invalid_ip_leading_zeros(self):
        assert is_valid_ip("192.168.01.1") is False

    def test_invalid_ip_negative(self):
        assert is_valid_ip("-1.0.0.0") is False

    def test_empty_string(self):
        assert is_valid_ip("") is False

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            is_valid_ip(123)


class TestIsStrongPassword:
    def test_strong_password(self):
        assert is_strong_password("Str0ng!Pass") is True

    def test_weak_password_too_short(self):
        assert is_strong_password("Ab1!") is False

    def test_weak_password_no_uppercase(self):
        assert is_strong_password("weak1!pass") is False

    def test_weak_password_no_lowercase(self):
        assert is_strong_password("WEAK1!PASS") is False

    def test_weak_password_no_digit(self):
        assert is_strong_password("Weak!Pass") is False

    def test_weak_password_no_special(self):
        assert is_strong_password("Weak1Pass") is False

    def test_exactly_8_chars_strong(self):
        assert is_strong_password("Ab1!cdef") is True

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            is_strong_password(123)


class TestIsValidPhone:
    def test_valid_phone_simple(self):
        assert is_valid_phone("2125551234") is True

    def test_valid_phone_with_dashes(self):
        assert is_valid_phone("212-555-1234") is True

    def test_valid_phone_with_parens(self):
        assert is_valid_phone("(212) 555-1234") is True

    def test_valid_phone_with_country_code(self):
        assert is_valid_phone("+12125551234") is True

    def test_invalid_phone_too_short(self):
        assert is_valid_phone("12345") is False

    def test_invalid_phone_starts_with_0(self):
        assert is_valid_phone("0125551234") is False

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            is_valid_phone(123)


class TestSanitizeHtml:
    def test_removes_simple_tags(self):
        assert sanitize_html("<p>Hello</p>") == "Hello"

    def test_removes_nested_tags(self):
        assert sanitize_html("<div><b>Bold</b></div>") == "Bold"

    def test_removes_self_closing_tags(self):
        assert sanitize_html("Hello<br/>World") == "HelloWorld"

    def test_no_tags_unchanged(self):
        assert sanitize_html("Hello World") == "Hello World"

    def test_empty_string(self):
        assert sanitize_html("") == ""

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            sanitize_html(123)

    def test_removes_html_comments(self):
        assert sanitize_html("Hello<!-- secret -->World") == "HelloWorld"

    def test_removes_multiline_comments(self):
        assert sanitize_html("A<!--\nmultiline\n-->B") == "AB"

    def test_removes_script_tags(self):
        result = sanitize_html("<script>alert('xss')</script>")
        assert "<script>" not in result
        assert "alert" in result  # content is preserved, tags removed

    def test_removes_javascript_uri(self):
        result = sanitize_html("javascript:alert(1)")
        assert "javascript:" not in result.lower()

    def test_removes_javascript_uri_case_insensitive(self):
        result = sanitize_html("JavaScript:alert(1)")
        assert "javascript:" not in result.lower()

    def test_removes_data_uri(self):
        result = sanitize_html("data:text/html,<script>alert(1)</script>")
        assert "data:" not in result.lower()

    def test_removes_unclosed_tag_at_end(self):
        result = sanitize_html("Hello<script")
        assert "<script" not in result


class TestValidateDateFormat:
    def test_valid_date_default_format(self):
        assert validate_date_format("2024-01-15") is True

    def test_invalid_date_wrong_format(self):
        assert validate_date_format("01/15/2024") is False

    def test_valid_date_custom_format(self):
        assert validate_date_format("15/01/2024", "%d/%m/%Y") is True

    def test_invalid_date_impossible(self):
        assert validate_date_format("2024-13-01") is False

    def test_invalid_date_feb_30(self):
        assert validate_date_format("2024-02-30") is False

    def test_empty_string(self):
        assert validate_date_format("") is False

    def test_type_error_on_non_string(self):
        with pytest.raises(TypeError):
            validate_date_format(123)
