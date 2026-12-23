"""Integration tests for the identity header."""

from pathlib import Path
from xml.etree import ElementTree as ET

import pytest

from profilegen.cards.header import render_header
from profilegen.config import load_config
from profilegen.theme import DARK, LIGHT

ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.parametrize("theme", [DARK, LIGHT])
def test_header_rendering(theme):
    svg = render_header(load_config(), theme, ROOT)

    root = ET.fromstring(svg.render())

    assert root.tag.endswith("svg")
    assert svg.width == 1280
    assert svg.height == 350


def test_header_identity():
    content = render_header(load_config(), DARK, ROOT).render()

    assert "Akshay Atam" in content
    assert "AI Engineer" in content
    assert "SYSTEM OPERATIONAL" in content


def test_header_animation():
    content = render_header(load_config(), DARK, ROOT).render()

    assert "@keyframes artwork-reveal" in content
    assert "@keyframes name-reveal" in content
    assert "prefers-reduced-motion" in content


def test_animation_can_be_disabled():
    config = load_config()
    config["animation"]["enabled"] = False

    svg = render_header(config, DARK, ROOT)

    assert svg.root.find("style") is None


def test_header_is_deterministic():
    config = load_config()

    first = render_header(config, DARK, ROOT)
    second = render_header(config, DARK, ROOT)

    assert first.render() == second.render()


def test_header_rectangles_fit():
    svg = render_header(load_config(), DARK, ROOT)

    for rect in svg.root.findall("rect"):
        x = float(rect.attrib["x"])
        y = float(rect.attrib["y"])
        width = float(rect.attrib["width"])
        height = float(rect.attrib["height"])

        assert x >= 0
        assert y >= 0
        assert x + width <= svg.width
        assert y + height <= svg.height
