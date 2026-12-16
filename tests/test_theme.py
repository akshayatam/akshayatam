"""Tests for the profile design system."""

import re
from dataclasses import FrozenInstanceError

import pytest

from profilegen.theme import DARK, LIGHT, get_theme

HEX_PATTERN = re.compile(r"^#[0-9A-Fa-f]{6}$")


@pytest.mark.parametrize("name", ["dark", "light"])
def test_get_theme(name):
    theme = get_theme(name)

    assert theme.name == name


@pytest.mark.parametrize("theme", [DARK, LIGHT])
def test_theme_colours_are_valid(theme):
    colours = (
        theme.background,
        theme.surface,
        theme.border,
        theme.text,
        theme.text_secondary,
        theme.accent,
        theme.accent_secondary,
        theme.success,
        *theme.contribution_levels,
    )

    for colour in colours:
        assert HEX_PATTERN.fullmatch(colour)


@pytest.mark.parametrize("theme", [DARK, LIGHT])
def test_contribution_levels(theme):
    assert len(theme.contribution_levels) == 5
    assert len(set(theme.contribution_levels)) == 5


def test_themes_are_immutable():
    with pytest.raises(FrozenInstanceError):
        DARK.accent = "#FFFFFF"


def test_unknown_theme_raises_error():
    with pytest.raises(ValueError, match="Unknown theme"):
        get_theme("unknown")
