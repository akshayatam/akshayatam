"""Shared visual structure for profile cards."""

from profilegen.svg import SVG
from profilegen.theme import Theme


def create_card(
    width: int,
    height: int,
    theme: Theme,
    title: str,
    description: str = "",
    radius: int = 12,
) -> SVG:
    """Create a themed SVG card with accessible metadata."""

    svg = SVG(width, height)

    svg.title(title)

    if description:
        svg.description(description)

    svg.rect(
        x=1,
        y=1,
        width=width - 2,
        height=height - 2,
        fill=theme.surface,
        stroke=theme.border,
        stroke_width=2,
        rx=radius,
    )

    return svg


def draw_section_label(
    svg: SVG,
    label: str,
    theme: Theme,
    padding: int = 32,
) -> None:
    """Draw a standard terminal-style section label."""

    svg.rect(
        x=padding,
        y=padding,
        width=12,
        height=12,
        fill=theme.accent,
        rx=2,
    )

    svg.text(
        x=padding + 24,
        y=padding + 12,
        content=label.upper(),
        fill=theme.text_secondary,
        font_size=16,
        font_weight=500,
        letter_spacing=2,
    )


def draw_divider(
    svg: SVG,
    y: int,
    theme: Theme,
    padding: int = 32,
) -> None:
    """Draw a horizontal card divider."""

    svg.line(
        x1=padding,
        y1=y,
        x2=svg.width - padding,
        y2=y,
        stroke=theme.border,
        stroke_width=1,
    )
