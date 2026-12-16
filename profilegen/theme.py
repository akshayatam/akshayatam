"""Semantic colour tokens for the Aperture Terminal design."""

from dataclasses import dataclass
from typing import Literal

ThemeName = Literal["dark", "light"]


@dataclass(frozen=True, slots=True)
class Theme:
    """Immutable design tokens for an SVG theme."""

    name: ThemeName
    background: str
    surface: str
    border: str
    text: str
    text_secondary: str
    accent: str
    accent_secondary: str
    success: str
    contribution_levels: tuple[str, ...]


DARK = Theme(
    name="dark",
    background="#0D1117",
    surface="#161B22",
    border="#30363D",
    text="#F0F6FC",
    text_secondary="#8B949E",
    accent="#38BDF8",
    accent_secondary="#EAB308",
    success="#3FB950",
    contribution_levels=(
        "#161B22",
        "#123747",
        "#155E75",
        "#0891B2",
        "#38BDF8",
    ),
)


LIGHT = Theme(
    name="light",
    background="#FFFFFF",
    surface="#F6F8FA",
    border="#D0D7DE",
    text="#24292F",
    text_secondary="#57606A",
    accent="#0369A1",
    accent_secondary="#A16207",
    success="#1A7F37",
    contribution_levels=(
        "#EBEDF0",
        "#BAE6FD",
        "#7DD3FC",
        "#0284C7",
        "#075985",
    ),
)


THEMES = {
    "dark": DARK,
    "light": LIGHT,
}


def get_theme(name: ThemeName) -> Theme:
    """Return the requested colour theme."""

    if name not in THEMES:
        raise ValueError(f"Unknown theme: {name}")

    return THEMES[name]
