"""Render the terminal-style profile footer."""

from textwrap import wrap
from typing import Any

from profilegen.cards.base import create_card, draw_divider
from profilegen.svg import SVG
from profilegen.theme import Theme

CARD_WIDTH = 760
PADDING = 28

CURSOR_STYLES = """
.footer-cursor {
    animation: cursor-blink 1.5s step-end 4;
}

@keyframes cursor-blink {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.2; }
}

@media (prefers-reduced-motion: reduce) {
    .footer-cursor {
        animation: none !important;
        opacity: 1;
    }
}
"""


def render_footer(
    config: dict[str, Any],
    theme: Theme,
) -> SVG:
    """Generate an animated terminal-style footer."""

    footer = config["footer"]

    quote = f"“{footer['quote']}”"

    quote_lines = wrap(
        quote,
        width=54,
        break_long_words=False,
        break_on_hyphens=False,
    )

    quote_lines = quote_lines or [""]

    attribution_y = 48 + (len(quote_lines) - 1) * 28 + 30

    divider_y = attribution_y + 24
    command_y = divider_y + 42
    height = command_y + PADDING

    svg = create_card(
        width=CARD_WIDTH,
        height=height,
        theme=theme,
        title="Profile footer",
        description=(f"{footer['quote']} — {footer['attribution']}"),
    )

    if config["animation"]["enabled"]:
        svg.style(CURSOR_STYLES)

    # Quote.
    for index, line in enumerate(quote_lines):
        svg.text(
            x=CARD_WIDTH // 2,
            y=48 + index * 28,
            content=line,
            fill=theme.text,
            font_size=21,
            font_style="italic",
            text_anchor="middle",
        )

    # Attribution.
    svg.text(
        x=CARD_WIDTH // 2,
        y=attribution_y,
        content=f"— {footer['attribution']}",
        fill=theme.text_secondary,
        font_size=16,
        text_anchor="middle",
    )

    draw_divider(
        svg,
        y=divider_y,
        theme=theme,
        padding=PADDING,
    )

    # Terminal exit command.
    svg.text(
        x=CARD_WIDTH // 2 - 10,
        y=command_y,
        content="$ exit 0",
        fill=theme.success,
        font_size=20,
        font_weight=600,
        text_anchor="middle",
    )

    # Animated terminal cursor.
    svg.rect(
        x=CARD_WIDTH // 2 + 48,
        y=command_y - 16,
        width=9,
        height=20,
        fill=theme.accent,
        rx=1,
        class_="footer-cursor",
    )

    return svg
