"""Tests for contribution-square image processing."""

import pytest
from PIL import Image

from profilegen.pixels import (
    draw_matrix,
    image_to_matrix,
    quantize,
)
from profilegen.svg import SVG
from profilegen.theme import DARK


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, 0),
        (64, 1),
        (128, 2),
        (192, 3),
        (255, 4),
    ],
)
def test_quantize(value, expected):
    assert quantize(value) == expected


@pytest.mark.parametrize("value", [-1, 256])
def test_invalid_intensity(value):
    with pytest.raises(ValueError, match="intensity"):
        quantize(value)


def test_image_matrix_dimensions(tmp_path):
    path = tmp_path / "test.png"

    Image.new(
        "RGBA",
        (64, 64),
        (255, 255, 255, 255),
    ).save(path)

    matrix = image_to_matrix(
        path,
        columns=16,
        rows=16,
    )

    assert len(matrix) == 16
    assert all(len(row) == 16 for row in matrix)


def test_transparent_pixels(tmp_path):
    path = tmp_path / "transparent.png"

    Image.new(
        "RGBA",
        (16, 16),
        (255, 255, 255, 0),
    ).save(path)

    matrix = image_to_matrix(path, 4, 4)

    assert all(level == 0 for row in matrix for level in row)


def test_opaque_pixels(tmp_path):
    path = tmp_path / "opaque.png"

    Image.new(
        "RGBA",
        (16, 16),
        (255, 255, 255, 255),
    ).save(path)

    matrix = image_to_matrix(path, 4, 4)

    assert all(level == 4 for row in matrix for level in row)


@pytest.mark.parametrize(
    ("mode", "expected"),
    [
        ("luminance", 0),
        ("inverted", 4),
    ],
)
def test_brightness_modes(tmp_path, mode, expected):
    path = tmp_path / "black.png"

    Image.new(
        "RGBA",
        (4, 4),
        (0, 0, 0, 255),
    ).save(path)

    matrix = image_to_matrix(
        path,
        4,
        4,
        mode=mode,
    )

    assert matrix[0][0] == expected


def test_draw_matrix():
    svg = SVG(100, 100)

    draw_matrix(
        svg,
        [[0, 1], [3, 4]],
        DARK,
    )

    rectangles = svg.root.findall("rect")

    assert len(rectangles) == 4

    assert rectangles[-1].attrib["fill"] == (DARK.contribution_levels[4])


def test_skip_empty_squares():
    svg = SVG(100, 100)

    draw_matrix(
        svg,
        [[0, 1], [0, 4]],
        DARK,
        show_empty=False,
    )

    assert len(svg.root.findall("rect")) == 2


def test_invalid_matrix_level():
    svg = SVG(100, 100)

    with pytest.raises(
        ValueError,
        match="Invalid contribution level",
    ):
        draw_matrix(svg, [[5]], DARK)


def test_invalid_matrix_shape():
    svg = SVG(100, 100)

    with pytest.raises(
        ValueError,
        match="rectangular",
    ):
        draw_matrix(svg, [[1, 2], [3]], DARK)
