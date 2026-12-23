"""Tests for technology stack card generation."""

from xml.etree import ElementTree as ET

import pytest

from profilegen.cards.stack import (
    CARD_WIDTH,
    PADDING,
    layout_badges,
    render_stack,
)
from profilegen.config import load_config
from profilegen.theme import DARK, LIGHT


@pytest.mark.parametrize("theme", [DARK, LIGHT])
def test_stack_rendering(tmp_path, theme):
    config = load_config()

    svg = render_stack(
        config["stack"],
        theme,
        tmp_path,
    )

    root = ET.fromstring(svg.render())

    assert root.tag.endswith("svg")
    assert svg.width == CARD_WIDTH
    assert svg.height > 0


def test_stack_contains_all_technologies(tmp_path):
    config = load_config()

    content = render_stack(
        config["stack"],
        DARK,
        tmp_path,
    ).render()

    for technologies in config["stack"].values():
        for technology in technologies:
            assert technology in content


def test_stack_is_deterministic(tmp_path):
    stack = load_config()["stack"]

    first = render_stack(stack, DARK, tmp_path)
    second = render_stack(stack, DARK, tmp_path)

    assert first.render() == second.render()


def test_badge_wrapping():
    technologies = ["Python"] * 12

    positions, _ = layout_badges(
        technologies,
        start_y=50,
    )

    rows = {y for _, _, y, _ in positions}

    assert len(rows) > 1


def test_badges_stay_within_width():
    technologies = ["TypeScript"] * 12

    positions, _ = layout_badges(
        technologies,
        start_y=50,
    )

    for _, x, _, width in positions:
        assert x >= PADDING
        assert x + width <= CARD_WIDTH - PADDING


def test_expanded_stack_increases_height(tmp_path):
    stack = {
        "languages": ["Python"],
    }

    original = render_stack(
        stack,
        DARK,
        tmp_path,
    )

    stack["languages"].extend(["TypeScript"] * 12)

    expanded = render_stack(
        stack,
        DARK,
        tmp_path,
    )

    assert expanded.height > original.height


def test_empty_stack(tmp_path):
    with pytest.raises(ValueError, match="empty"):
        render_stack({}, DARK, tmp_path)
