"""File handling utility functions."""

import os
import json
import csv
from pathlib import Path


def _resolve_safe_path(filepath, base_dir=None):
    """Resolve a file path and guard against path traversal.

    If base_dir is provided, the resolved path must reside within it.
    Symlinks are resolved before the check so that symlink-based escapes
    are caught.
    """
    resolved = Path(filepath).resolve()
    if base_dir is not None:
        base = Path(base_dir).resolve()
        if not str(resolved).startswith(str(base) + os.sep) and resolved != base:
            raise ValueError(
                f"Path traversal detected: '{filepath}' resolves outside "
                f"the allowed base directory '{base_dir}'"
            )
    return resolved


def read_json(filepath, base_dir=None):
    """Read and parse a JSON file.

    Args:
        filepath: Path to the JSON file.
        base_dir: If provided, filepath must resolve within this directory.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file does not have a .json extension or contains
            invalid JSON.
    """
    filepath = _resolve_safe_path(filepath, base_dir)
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    if not filepath.suffix == ".json":
        raise ValueError("File must have .json extension")
    with open(filepath, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(
                f"Invalid JSON in file '{filepath}': {e}"
            ) from e


def write_json(filepath, data, indent=2, base_dir=None):
    """Write data to a JSON file.

    Args:
        filepath: Path to the output JSON file.
        data: Data to serialize.
        indent: JSON indentation level.
        base_dir: If provided, filepath must resolve within this directory.

    Raises:
        TypeError: If data contains non-serializable objects.
    """
    filepath = _resolve_safe_path(filepath, base_dir)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        try:
            json.dump(data, f, indent=indent)
        except TypeError as e:
            raise TypeError(
                f"Failed to serialize data to JSON file '{filepath}': {e}"
            ) from e


def read_csv_as_dicts(filepath, base_dir=None):
    """Read a CSV file and return a list of dictionaries.

    Args:
        filepath: Path to the CSV file.
        base_dir: If provided, filepath must resolve within this directory.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file does not have a .csv extension or contains
            malformed CSV data.
    """
    filepath = _resolve_safe_path(filepath, base_dir)
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    if not filepath.suffix == ".csv":
        raise ValueError("File must have .csv extension")
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        try:
            reader = csv.DictReader(f)
            return list(reader)
        except csv.Error as e:
            raise ValueError(
                f"Failed to parse CSV file '{filepath}': {e}"
            ) from e


def write_csv(filepath, data, fieldnames=None, base_dir=None):
    """Write a list of dictionaries to a CSV file.

    Args:
        filepath: Path to the output CSV file.
        data: List of dictionaries to write.
        fieldnames: Optional list of column names.
        base_dir: If provided, filepath must resolve within this directory.

    Raises:
        ValueError: If data is empty.
        TypeError: If data items are not dictionaries.
    """
    filepath = _resolve_safe_path(filepath, base_dir)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    if not data:
        raise ValueError("Data must not be empty")
    for i, item in enumerate(data):
        if not isinstance(item, dict):
            raise TypeError(
                f"Expected dict at index {i}, got {type(item).__name__}"
            )
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        try:
            writer.writerows(data)
        except (ValueError, csv.Error) as e:
            raise ValueError(
                f"Failed to write CSV to '{filepath}': {e}"
            ) from e


def get_file_size(filepath, base_dir=None):
    """Get the size of a file in bytes.

    Args:
        filepath: Path to the file.
        base_dir: If provided, filepath must resolve within this directory.
    """
    filepath = _resolve_safe_path(filepath, base_dir)
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    return filepath.stat().st_size


def list_files(directory, extension=None, base_dir=None):
    """List files in a directory, optionally filtered by extension.

    Args:
        directory: Path to the directory to list.
        extension: Optional file extension filter.
        base_dir: If provided, directory must resolve within this path.
    """
    directory = _resolve_safe_path(directory, base_dir)
    if not directory.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")
    if not directory.is_dir():
        raise NotADirectoryError(f"Not a directory: {directory}")
    if extension:
        if not extension.startswith("."):
            extension = f".{extension}"
        return [f.name for f in directory.iterdir() if f.is_file() and f.suffix == extension]
    return [f.name for f in directory.iterdir() if f.is_file()]


def ensure_directory(directory, base_dir=None):
    """Ensure a directory exists, creating it if necessary.

    Args:
        directory: Path to the directory to ensure.
        base_dir: If provided, directory must resolve within this path.
    """
    directory = _resolve_safe_path(directory, base_dir)
    directory.mkdir(parents=True, exist_ok=True)
    return directory
