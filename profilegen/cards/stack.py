"""Render a themed technology stack card."""

from pathlib import Path

from profilegen.cards.base import create_card
from profilegen.icons import draw_icon
from profilegen.svg import SVG
from profilegen.theme import Theme

CARD_WIDTH = 760
PADDING = 28

BADGE_HEIGHT = 40
BADGE_GAP = 10

ICON_SIZE = 20
GROUP_GAP = 24
LABEL_GAP = 16


def badge_width(name: str) -> int:
    """Estimate badge width using monospace typography."""

    return 54 + len(name) * 10


def layout_badges(
    technologies: list[str],
    start_y: int,
) -> tuple[list[tuple[str, int, int, int]], int]:
    """Position badges, wrapping when a row becomes full."""

    positions = []

    x = PADDING
    y = start_y

    for technology in technologies:
        width = badge_width(technology)

        if width > CARD_WIDTH - PADDING * 2:
            raise ValueError(f"Technology name is too long: {technology}")

        if x + width > CARD_WIDTH - PADDING:
            x = PADDING
            y += BADGE_HEIGHT + BADGE_GAP

        positions.append((technology, x, y, width))

        x += width + BADGE_GAP

    if not positions:
        return positions, start_y

    return positions, y + BADGE_HEIGHT


def draw_badge(
    svg: SVG,
    technology: str,
    theme: Theme,
    icon_dir: Path,
    x: int,
    y: int,
    width: int,
) -> None:
    """Draw an individual technology badge."""

    svg.rect(
        x=x,
        y=y,
        width=width,
        height=BADGE_HEIGHT,
        fill=theme.background,
        stroke=theme.border,
        stroke_width=1,
        rx=7,
    )

    draw_icon(
        svg=svg,
        technology=technology,
        icon_dir=icon_dir,
        theme=theme,
        x=x + 12,
        y=y + 10,
        size=ICON_SIZE,
    )

    svg.text(
        x=x + 42,
        y=y + 26,
        content=technology,
        fill=theme.text,
        font_size=16,
        font_weight=500,
    )


def render_stack(
    stack: dict[str, list[str]],
    theme: Theme,
    icon_dir: Path,
) -> SVG:
    """Generate a complete technology stack card."""

    groups = []
    cursor = PADDING

    for category, technologies in stack.items():
        if not technologies:
            continue

        label = category.replace("_", " ").upper()
        label_y = cursor + 15

        positions, bottom = layout_badges(
            technologies,
            start_y=label_y + LABEL_GAP,
        )

        groups.append((label, label_y, positions))

        cursor = bottom + GROUP_GAP

    if not groups:
        raise ValueError("Technology stack must not be empty")

    height = cursor - GROUP_GAP + PADDING

    description = "; ".join(
        f"{category.replace('_', ' ')}: {', '.join(technologies)}"
        for category, technologies in stack.items()
        if technologies
    )

    svg = create_card(
        width=CARD_WIDTH,
        height=height,
        theme=theme,
        title="Technology Stack",
        description=description,
    )

    for label, label_y, positions in groups:
        svg.text(
            x=PADDING,
            y=label_y,
            content=label,
            fill=theme.text_secondary,
            font_size=14,
            font_weight=600,
            letter_spacing=2,
        )

        for technology, x, y, width in positions:
            draw_badge(
                svg=svg,
                technology=technology,
                theme=theme,
                icon_dir=icon_dir,
                x=x,
                y=y,
                width=width,
            )

    return svg
