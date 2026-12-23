"""Render a Git-inspired open-source contribution timeline."""

from textwrap import wrap
from typing import Any

from profilegen.cards.base import create_card
from profilegen.svg import SVG
from profilegen.theme import Theme

CARD_WIDTH = 760
PADDING = 28

GRAPH_X = 42
CONTENT_X = 76

TITLE_LINE_HEIGHT = 24
ROW_GAP = 38


def render_contributions(
    contributions: list[dict[str, Any]],
    theme: Theme,
) -> SVG:
    """Generate a themed open-source contribution timeline."""

    if not contributions:
        raise ValueError("Contributions must not be empty")

    rows = []
    cursor = 44

    # Calculate row positions before creating the SVG.
    for contribution in contributions:
        title_lines = wrap(
            contribution["title"],
            width=54,
            break_long_words=False,
            break_on_hyphens=False,
        )

        language_y = cursor + 32 + (len(title_lines) - 1) * TITLE_LINE_HEIGHT + 25

        rows.append(
            (
                contribution,
                title_lines,
                cursor,
                language_y,
            )
        )

        cursor = language_y + ROW_GAP

    height = rows[-1][3] + PADDING

    description = "; ".join(
        f"{item['name']} #{item['number']}: {item['description']}"
        for item in contributions
    )

    svg = create_card(
        width=CARD_WIDTH,
        height=height,
        theme=theme,
        title="Open-source contributions",
        description=description,
    )

    # Timeline connector.
    if len(rows) > 1:
        svg.line(
            x1=GRAPH_X,
            y1=rows[0][2] - 7,
            x2=GRAPH_X,
            y2=rows[-1][2] - 7,
            stroke=theme.border,
            stroke_width=3,
        )

    for contribution, title_lines, y, language_y in rows:
        # Commit node.
        svg.element(
            "circle",
            cx=GRAPH_X,
            cy=y - 7,
            r=7,
            fill=theme.surface,
            stroke=theme.accent,
            stroke_width=3,
        )

        # Repository name.
        svg.text(
            x=CONTENT_X,
            y=y,
            content=contribution["name"],
            fill=theme.accent,
            font_size=23,
            font_weight=600,
        )

        # Pull request number.
        svg.text(
            x=CARD_WIDTH - PADDING,
            y=y,
            content=f"#{contribution['number']}",
            fill=theme.text_secondary,
            font_size=16,
            text_anchor="end",
        )

        # Contribution title.
        for index, line in enumerate(title_lines):
            svg.text(
                x=CONTENT_X,
                y=y + 32 + index * TITLE_LINE_HEIGHT,
                content=line,
                fill=theme.text,
                font_size=18,
            )

        # Language or contribution category.
        svg.text(
            x=CONTENT_X,
            y=language_y,
            content=contribution["language"],
            fill=theme.text_secondary,
            font_size=15,
        )

    return svg
