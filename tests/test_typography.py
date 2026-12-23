"""Tests for contribution-square typography."""

import pytest

from profilegen.typography import text_to_matrix


def test_single_character_dimensions():
    matrix = text_to_matrix("A")

    assert len(matrix) == 7
    assert all(len(row) == 5 for row in matrix)


def test_full_name_dimensions():
    matrix = text_to_matrix("AKSHAY ATAM")

    assert len(matrix) == 7
    assert all(len(row) == 65 for row in matrix)


def test_case_insensitive():
    assert text_to_matrix("Akshay") == text_to_matrix("AKSHAY")


def test_glyph_intensity():
    matrix = text_to_matrix("A", level=3)

    assert {value for row in matrix for value in row} == {
        0,
        3,
    }


def test_character_spacing():
    matrix = text_to_matrix("AA", spacing=2)

    assert all(len(row) == 12 for row in matrix)


def test_unsupported_character():
    with pytest.raises(ValueError, match="Unsupported"):
        text_to_matrix("Z")


def test_empty_text():
    with pytest.raises(ValueError, match="empty"):
        text_to_matrix(" ")
