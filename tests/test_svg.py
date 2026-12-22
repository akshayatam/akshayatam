"""Tests for reusable SVG primitives."""

from xml.etree import ElementTree as ET

import pytest

from profilegen.svg import SVG


def test_svg_dimensions():
    svg = SVG(1280, 420)

    assert svg.root.attrib["width"] == "1280"
    assert svg.root.attrib["height"] == "420"
    assert svg.root.attrib["viewBox"] == "0 0 1280 420"


@pytest.mark.parametrize(
    ("width", "height"),
    [(0, 100), (100, 0), (-1, 100)],
)
def test_invalid_dimensions(width, height):
    with pytest.raises(ValueError, match="positive"):
        SVG(width, height)


def test_rectangle_attributes():
    svg = SVG(100, 100)

    rect = svg.rect(
        x=10,
        y=10,
        width=20,
        height=20,
        fill="#FFFFFF",
        stroke_width=2,
        class_="pixel",
    )

    assert rect.attrib["fill"] == "#FFFFFF"
    assert rect.attrib["stroke-width"] == "2"
    assert rect.attrib["class"] == "pixel"


def test_text_is_xml_escaped():
    svg = SVG(100, 100)

    svg.text(
        10,
        20,
        "ML & Systems",
        "#FFFFFF",
    )

    assert "ML &amp; Systems" in svg.render()


def test_svg_is_valid_xml():
    svg = SVG(100, 100)
    svg.title("Test artwork")
    svg.rect(0, 0, 10, 10, "#FFFFFF")

    root = ET.fromstring(svg.render())

    assert root.tag.endswith("svg")


def test_svg_group():
    svg = SVG(100, 100)
    group = svg.group(id="pixels")

    svg.element(
        "rect",
        parent=group,
        x=0,
        y=0,
        width=10,
        height=10,
    )

    assert len(group) == 1


def test_svg_save(tmp_path):
    svg = SVG(100, 100)

    output = tmp_path / "cards" / "test.svg"

    assert svg.save(output) == output
    assert output.exists()

    ET.parse(output)
