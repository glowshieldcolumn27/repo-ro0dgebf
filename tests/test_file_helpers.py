"""Comprehensive tests for the file_helpers module."""

import json
import os
import pytest
from pathlib import Path

from src.utils.file_helpers import (
    read_json,
    write_json,
    read_csv_as_dicts,
    write_csv,
    get_file_size,
    list_files,
    ensure_directory,
    _resolve_safe_path,
)


@pytest.fixture
def tmp_dir(tmp_path):
    """Provide a temporary directory for file operations."""
    return tmp_path


class TestReadJson:
    def test_read_valid_json(self, tmp_dir):
        data = {"key": "value", "number": 42}
        filepath = tmp_dir / "test.json"
        filepath.write_text(json.dumps(data))
        result = read_json(filepath)
        assert result == data

    def test_read_json_list(self, tmp_dir):
        data = [1, 2, 3]
        filepath = tmp_dir / "list.json"
        filepath.write_text(json.dumps(data))
        result = read_json(filepath)
        assert result == data

    def test_read_json_file_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            read_json(tmp_dir / "nonexistent.json")

    def test_read_json_wrong_extension(self, tmp_dir):
        filepath = tmp_dir / "test.txt"
        filepath.write_text('{"key": "value"}')
        with pytest.raises(ValueError):
            read_json(filepath)


class TestWriteJson:
    def test_write_json_simple(self, tmp_dir):
        filepath = tmp_dir / "output.json"
        data = {"name": "test", "value": 123}
        write_json(filepath, data)
        assert filepath.exists()
        with open(filepath) as f:
            result = json.load(f)
        assert result == data

    def test_write_json_creates_parent_dirs(self, tmp_dir):
        filepath = tmp_dir / "subdir" / "nested" / "output.json"
        data = {"key": "value"}
        write_json(filepath, data)
        assert filepath.exists()

    def test_write_json_custom_indent(self, tmp_dir):
        filepath = tmp_dir / "indented.json"
        data = {"key": "value"}
        write_json(filepath, data, indent=4)
        content = filepath.read_text()
        assert "    " in content


class TestReadCsvAsDicts:
    def test_read_valid_csv(self, tmp_dir):
        filepath = tmp_dir / "test.csv"
        filepath.write_text("name,age\nAlice,30\nBob,25\n")
        result = read_csv_as_dicts(filepath)
        assert len(result) == 2
        assert result[0] == {"name": "Alice", "age": "30"}
        assert result[1] == {"name": "Bob", "age": "25"}

    def test_read_csv_file_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            read_csv_as_dicts(tmp_dir / "nonexistent.csv")

    def test_read_csv_wrong_extension(self, tmp_dir):
        filepath = tmp_dir / "test.txt"
        filepath.write_text("name,age\nAlice,30\n")
        with pytest.raises(ValueError):
            read_csv_as_dicts(filepath)


class TestWriteCsv:
    def test_write_csv_simple(self, tmp_dir):
        filepath = tmp_dir / "output.csv"
        data = [{"name": "Alice", "age": "30"}, {"name": "Bob", "age": "25"}]
        write_csv(filepath, data)
        assert filepath.exists()
        content = filepath.read_text()
        assert "name,age" in content
        assert "Alice,30" in content

    def test_write_csv_custom_fieldnames(self, tmp_dir):
        filepath = tmp_dir / "output.csv"
        data = [{"name": "Alice", "city": "NY"}]
        write_csv(filepath, data, fieldnames=["name", "city"])
        content = filepath.read_text()
        assert "name,city" in content
        assert "Alice,NY" in content

    def test_write_csv_empty_data_raises(self, tmp_dir):
        filepath = tmp_dir / "output.csv"
        with pytest.raises(ValueError):
            write_csv(filepath, [])

    def test_write_csv_creates_parent_dirs(self, tmp_dir):
        filepath = tmp_dir / "sub" / "output.csv"
        data = [{"name": "Alice"}]
        write_csv(filepath, data)
        assert filepath.exists()


class TestGetFileSize:
    def test_get_file_size(self, tmp_dir):
        filepath = tmp_dir / "test.txt"
        filepath.write_text("hello")
        assert get_file_size(filepath) == 5

    def test_get_file_size_empty(self, tmp_dir):
        filepath = tmp_dir / "empty.txt"
        filepath.write_text("")
        assert get_file_size(filepath) == 0

    def test_get_file_size_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            get_file_size(tmp_dir / "nonexistent.txt")


class TestListFiles:
    def test_list_all_files(self, tmp_dir):
        (tmp_dir / "a.txt").write_text("a")
        (tmp_dir / "b.py").write_text("b")
        (tmp_dir / "subdir").mkdir()
        result = list_files(tmp_dir)
        assert sorted(result) == ["a.txt", "b.py"]

    def test_list_files_with_extension(self, tmp_dir):
        (tmp_dir / "a.txt").write_text("a")
        (tmp_dir / "b.py").write_text("b")
        (tmp_dir / "c.txt").write_text("c")
        result = list_files(tmp_dir, extension=".txt")
        assert sorted(result) == ["a.txt", "c.txt"]

    def test_list_files_extension_without_dot(self, tmp_dir):
        (tmp_dir / "a.txt").write_text("a")
        result = list_files(tmp_dir, extension="txt")
        assert result == ["a.txt"]

    def test_list_files_dir_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            list_files(tmp_dir / "nonexistent")

    def test_list_files_not_a_directory(self, tmp_dir):
        filepath = tmp_dir / "file.txt"
        filepath.write_text("content")
        with pytest.raises(NotADirectoryError):
            list_files(filepath)


class TestEnsureDirectory:
    def test_creates_directory(self, tmp_dir):
        new_dir = tmp_dir / "new_dir"
        result = ensure_directory(new_dir)
        assert new_dir.exists()
        assert result == new_dir

    def test_creates_nested_directories(self, tmp_dir):
        nested = tmp_dir / "a" / "b" / "c"
        ensure_directory(nested)
        assert nested.exists()

    def test_existing_directory_no_error(self, tmp_dir):
        ensure_directory(tmp_dir)
        assert tmp_dir.exists()


class TestPathTraversalProtection:
    """Tests for path traversal prevention."""

    def test_traversal_with_dotdot(self, tmp_dir):
        with pytest.raises(ValueError, match="Path traversal detected"):
            read_json(tmp_dir / ".." / ".." / "etc" / "passwd.json", base_dir=tmp_dir)

    def test_traversal_write_json(self, tmp_dir):
        with pytest.raises(ValueError, match="Path traversal detected"):
            write_json("/tmp/evil.json", {"key": "val"}, base_dir=tmp_dir)

    def test_traversal_read_csv(self, tmp_dir):
        with pytest.raises(ValueError, match="Path traversal detected"):
            read_csv_as_dicts(tmp_dir / ".." / "secret.csv", base_dir=tmp_dir)

    def test_traversal_write_csv(self, tmp_dir):
        with pytest.raises(ValueError, match="Path traversal detected"):
            write_csv("/etc/shadow", [{"x": "y"}], base_dir=tmp_dir)

    def test_traversal_list_files(self, tmp_dir):
        with pytest.raises(ValueError, match="Path traversal detected"):
            list_files("/etc", base_dir=tmp_dir)

    def test_traversal_get_file_size(self, tmp_dir):
        with pytest.raises(ValueError, match="Path traversal detected"):
            get_file_size("/etc/passwd", base_dir=tmp_dir)

    def test_traversal_ensure_directory(self, tmp_dir):
        with pytest.raises(ValueError, match="Path traversal detected"):
            ensure_directory("/tmp/evil_dir", base_dir=tmp_dir)

    def test_valid_path_within_base(self, tmp_dir):
        filepath = tmp_dir / "safe.json"
        filepath.write_text('{"ok": true}')
        result = read_json(filepath, base_dir=tmp_dir)
        assert result == {"ok": True}

    def test_no_base_dir_allows_any_path(self, tmp_dir):
        filepath = tmp_dir / "test.json"
        filepath.write_text('{"ok": true}')
        result = read_json(filepath)
        assert result == {"ok": True}

    def test_symlink_escape_blocked(self, tmp_dir):
        target = Path("/tmp/symlink_target_test")
        target.mkdir(exist_ok=True)
        link = tmp_dir / "escape_link"
        if link.exists():
            link.unlink()
        link.symlink_to(target)
        with pytest.raises(ValueError, match="Path traversal detected"):
            list_files(link, base_dir=tmp_dir)


class TestErrorPropagation:
    """Tests for improved error propagation with context."""

    def test_read_json_invalid_json_raises_valueerror(self, tmp_dir):
        filepath = tmp_dir / "bad.json"
        filepath.write_text("{invalid json content")
        with pytest.raises(ValueError, match="Invalid JSON in file"):
            read_json(filepath)

    def test_read_json_invalid_json_includes_filepath(self, tmp_dir):
        filepath = tmp_dir / "bad.json"
        filepath.write_text("{not valid")
        with pytest.raises(ValueError, match=str(filepath)):
            read_json(filepath)

    def test_write_json_non_serializable_raises_typeerror(self, tmp_dir):
        filepath = tmp_dir / "out.json"
        with pytest.raises(TypeError, match="Failed to serialize data"):
            write_json(filepath, {"key": object()})

    def test_write_json_error_includes_filepath(self, tmp_dir):
        filepath = tmp_dir / "out.json"
        with pytest.raises(TypeError, match=str(filepath)):
            write_json(filepath, {"key": object()})

    def test_write_csv_non_dict_item_raises_typeerror(self, tmp_dir):
        filepath = tmp_dir / "out.csv"
        with pytest.raises(TypeError, match="Expected dict at index 1"):
            write_csv(filepath, [{"a": "1"}, "not a dict"])

    def test_write_csv_non_dict_first_item_raises_typeerror(self, tmp_dir):
        filepath = tmp_dir / "out.csv"
        with pytest.raises(TypeError, match="Expected dict at index 0"):
            write_csv(filepath, [42])
