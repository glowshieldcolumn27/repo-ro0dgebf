"""File handling utility functions."""

import os
import json
import csv
from pathlib import Path


def read_json(filepath):
    """Read and parse a JSON file."""
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    if not filepath.suffix == ".json":
        raise ValueError("File must have .json extension")
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(filepath, data, indent=2):
    """Write data to a JSON file."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent)


def read_csv_as_dicts(filepath):
    """Read a CSV file and return a list of dictionaries."""
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    if not filepath.suffix == ".csv":
        raise ValueError("File must have .csv extension")
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(filepath, data, fieldnames=None):
    """Write a list of dictionaries to a CSV file."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    if not data:
        raise ValueError("Data must not be empty")
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def get_file_size(filepath):
    """Get the size of a file in bytes."""
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    return filepath.stat().st_size


def list_files(directory, extension=None):
    """List files in a directory, optionally filtered by extension."""
    directory = Path(directory)
    if not directory.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")
    if not directory.is_dir():
        raise NotADirectoryError(f"Not a directory: {directory}")
    if extension:
        if not extension.startswith("."):
            extension = f".{extension}"
        return [f.name for f in directory.iterdir() if f.is_file() and f.suffix == extension]
    return [f.name for f in directory.iterdir() if f.is_file()]


def ensure_directory(directory):
    """Ensure a directory exists, creating it if necessary."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    return directory
