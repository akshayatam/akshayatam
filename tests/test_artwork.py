"""Integration tests for generated artwork cards."""

from xml.etree import ElementTree as ET

import pytest
from PIL import Image

from profilegen.cards.artwork import render_artwork
from profilegen.theme import DARK, LIGHT


@pytest.fixture
def source_image(tmp_path):
    path = tmp_path / "artwork.png"

    Image.new(
        "RGBA",
        (32, 32),
        (255, 255, 255, 255),
    ).save(path)

    return path


@pytest.mark.parametrize("theme", [DARK, LIGHT])
def test_artwork_rendering(source_image, theme):
    svg = render_artwork(
        source_image,
        theme,
        columns=8,
        rows=8,
    )

    root = ET.fromstring(svg.render())

    assert root.tag.endswith("svg")
    assert "APERTURE MATRIX" in svg.render()


def test_artwork_matrix_square_count(source_image):
    svg = render_artwork(
        source_image,
        DARK,
        columns=8,
        rows=8,
    )

    rectangles = svg.root.findall("rect")

    # 64 matrix cells, one background,
    # and one section-label indicator.
    assert len(rectangles) == 66


def test_artwork_is_deterministic(source_image):
    first = render_artwork(source_image, DARK)
    second = render_artwork(source_image, DARK)

    assert first.render() == second.render()


def test_theme_changes_output(source_image):
    dark = render_artwork(source_image, DARK)
    light = render_artwork(source_image, LIGHT)

    assert dark.render() != light.render()
