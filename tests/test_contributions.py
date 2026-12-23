"""Tests for open-source contribution cards."""

from xml.etree import ElementTree as ET

import pytest

from profilegen.cards.contributions import (
    render_contributions,
)
from profilegen.config import load_config
from profilegen.theme import DARK, LIGHT


@pytest.mark.parametrize("theme", [DARK, LIGHT])
def test_timeline_rendering(theme):
    contributions = load_config()["contributions"]

    svg = render_contributions(contributions, theme)

    root = ET.fromstring(svg.render())

    assert root.tag.endswith("svg")
    assert svg.width == 760
    assert svg.height > 0


def test_timeline_content():
    contributions = load_config()["contributions"]

    svg = render_contributions(contributions, DARK)

    text = [element.text for element in svg.root.findall("text")]

    for contribution in contributions:
        assert contribution["name"] in text
        assert f"#{contribution['number']}" in text


def test_timeline_node_count():
    contributions = load_config()["contributions"]

    svg = render_contributions(contributions, DARK)

    assert len(svg.root.findall("circle")) == len(contributions)


def test_timeline_is_deterministic():
    contributions = load_config()["contributions"]

    first = render_contributions(contributions, DARK)
    second = render_contributions(contributions, DARK)

    assert first.render() == second.render()


def test_timeline_expands():
    contributions = load_config()["contributions"]

    short = render_contributions(
        contributions[:1],
        DARK,
    )

    full = render_contributions(
        contributions,
        DARK,
    )

    assert full.height > short.height


def test_empty_timeline():
    with pytest.raises(ValueError, match="empty"):
        render_contributions([], DARK)
