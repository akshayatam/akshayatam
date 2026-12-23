"""Tests for the terminal-style profile footer."""

from xml.etree import ElementTree as ET

import pytest

from profilegen.cards.footer import render_footer
from profilegen.config import load_config
from profilegen.theme import DARK, LIGHT


@pytest.mark.parametrize("theme", [DARK, LIGHT])
def test_footer_rendering(theme):
    svg = render_footer(load_config(), theme)

    root = ET.fromstring(svg.render())

    assert root.tag.endswith("svg")
    assert svg.width == 760
    assert svg.height > 0


def test_footer_content():
    config = load_config()

    svg = render_footer(config, DARK)

    description = svg.root.findtext("desc")

    assert config["footer"]["quote"] in description
    assert config["footer"]["attribution"] in description
    assert "$ exit 0" in svg.render()


def test_footer_animation():
    content = render_footer(
        load_config(),
        DARK,
    ).render()

    assert "@keyframes cursor-blink" in content
    assert "prefers-reduced-motion" in content


def test_footer_animation_can_be_disabled():
    config = load_config()
    config["animation"]["enabled"] = False

    svg = render_footer(config, DARK)

    assert svg.root.find("style") is None


def test_footer_is_deterministic():
    config = load_config()

    first = render_footer(config, DARK)
    second = render_footer(config, DARK)

    assert first.render() == second.render()
