"""Render themed featured project cards."""

from textwrap import wrap
from typing import Any

from profilegen.cards.base import create_card, draw_divider
from profilegen.svg import SVG
from profilegen.theme import Theme

CARD_WIDTH = 760
CARD_PADDING = 28

LANGUAGE_COLOURS = {
    "Python": "#3572A5",
    "Rust": "#DEA584",
    "TypeScript": "#3178C6",
    "JavaScript": "#F1E05A",
    "C++": "#F34B7D",
    "Go": "#00ADD8",
    "Java": "#B07219",
}


def render_project(
    project: dict[str, Any],
    theme: Theme,
) -> SVG:
    """Generate an individual featured project card."""

    name = project["name"]
    description = project["description"]
    language = project["language"]
    tags = project.get("tags", [])

    description_lines = wrap(
        description,
        width=54,
        break_long_words=False,
        break_on_hyphens=False,
    )

    tag_lines = wrap(
        " · ".join(tags),
        width=64,
    )

    # Reserve consistent description space.
    description_rows = max(2, len(description_lines))

    divider_y = 88 + (description_rows - 1) * 28 + 16

    height = divider_y + 29 + max(1, len(tag_lines)) * 22 + 8

    svg = create_card(
        width=CARD_WIDTH,
        height=height,
        theme=theme,
        title=name,
        description=description,
    )

    # Project name.
    svg.text(
        x=CARD_PADDING,
        y=48,
        content=name,
        fill=theme.accent,
        font_size=28,
        font_weight=600,
    )

    # Programming language.
    language_colour = LANGUAGE_COLOURS.get(
        language,
        theme.text_secondary,
    )

    language_width = len(language) * 10

    svg.element(
        "circle",
        cx=CARD_WIDTH - CARD_PADDING - language_width - 16,
        cy=41,
        r=5,
        fill=language_colour,
    )

    svg.text(
        x=CARD_WIDTH - CARD_PADDING,
        y=47,
        content=language,
        fill=theme.text_secondary,
        font_size=16,
        text_anchor="end",
    )

    # Project description.
    for index, line in enumerate(description_lines):
        svg.text(
            x=CARD_PADDING,
            y=88 + index * 28,
            content=line,
            fill=theme.text,
            font_size=20,
        )

    draw_divider(
        svg,
        y=divider_y,
        theme=theme,
        padding=CARD_PADDING,
    )

    # Technology and engineering tags.
    for index, line in enumerate(tag_lines):
        svg.text(
            x=CARD_PADDING,
            y=divider_y + 29 + index * 22,
            content=line,
            fill=theme.text_secondary,
            font_size=16,
        )

    # Repository link indicator.
    svg.element(
        "path",
        d=(
            f"M {CARD_WIDTH - 44} {divider_y + 32} "
            f"L {CARD_WIDTH - 30} {divider_y + 18} "
            f"M {CARD_WIDTH - 44} {divider_y + 18} "
            f"H {CARD_WIDTH - 30} "
            f"V {divider_y + 32}"
        ),
        stroke=theme.accent,
        stroke_width=2,
        stroke_linecap="round",
        stroke_linejoin="round",
        fill="none",
    )

    return svg
