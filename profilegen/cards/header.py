"""Render the animated profile identity header."""

from pathlib import Path
from typing import Any

from profilegen.cards.base import create_card
from profilegen.pixels import draw_matrix, image_to_matrix
from profilegen.svg import SVG
from profilegen.theme import Theme
from profilegen.typography import text_to_matrix

HEADER_HEIGHT = 350


def mark_pixels(
    svg: SVG,
    start: int,
    empty_colour: str,
    class_name: str,
) -> None:
    """Assign animation classes to non-empty matrix cells."""

    for element in list(svg.root)[start:]:
        if element.tag == "rect" and element.get("fill") != empty_colour:
            element.set("class", class_name)


def animation_styles(duration: float) -> str:
    """Build CSS animation definitions."""

    return f"""
.artwork-pixel {{
    animation: artwork-reveal {duration}s ease-in-out infinite;
}}

.name-pixel {{
    animation: name-reveal {duration}s ease-in-out infinite;
}}

@keyframes artwork-reveal {{
    0% {{ opacity: 0.35; }}
    5% {{ opacity: 0.55; }}
    16% {{ opacity: 1; }}
    94% {{ opacity: 1; }}
    100% {{ opacity: 0.35; }}
}}

@keyframes name-reveal {{
    0% {{ opacity: 0.45; }}
    10% {{ opacity: 0.45; }}
    25% {{ opacity: 1; }}
    94% {{ opacity: 1; }}
    100% {{ opacity: 0.45; }}
}}

@media (prefers-reduced-motion: reduce) {{
    .artwork-pixel,
    .name-pixel {{
        animation: none !important;
        opacity: 1;
    }}
}}
"""


def render_header(
    config: dict[str, Any],
    theme: Theme,
    root: Path,
) -> SVG:
    """Render a themed identity banner."""

    profile = config["profile"]
    design = config["design"]
    artwork = config["artwork"]
    animation = config["animation"]

    width = design["card_width"]
    padding = design["card_padding"]

    svg = create_card(
        width=width,
        height=HEADER_HEIGHT,
        theme=theme,
        title=profile["name"],
        description=(f"{profile['role']} — {profile['specialization']}"),
        radius=design["card_radius"],
    )

    if animation["enabled"]:
        duration = float(animation["duration_seconds"])

        if duration <= 0:
            raise ValueError("Animation duration must be positive")

        svg.style(animation_styles(duration))

    # Aperture artwork.
    artwork_matrix = image_to_matrix(
        path=root / artwork["source"],
        columns=artwork["columns"],
        rows=artwork["rows"],
        mode=artwork["mode"],
    )

    artwork_cell = 7
    artwork_gap = 2

    artwork_width = (
        artwork["columns"] * artwork_cell + (artwork["columns"] - 1) * artwork_gap
    )

    artwork_height = (
        artwork["rows"] * artwork_cell + (artwork["rows"] - 1) * artwork_gap
    )

    start = len(svg.root)

    draw_matrix(
        svg,
        artwork_matrix,
        theme,
        x=padding,
        y=(HEADER_HEIGHT - artwork_height) // 2,
        cell_size=artwork_cell,
        gap=artwork_gap,
        radius=1,
    )

    mark_pixels(
        svg,
        start,
        theme.contribution_levels[0],
        "artwork-pixel",
    )

    content_x = padding + artwork_width + 40

    # Terminal label.
    svg.text(
        x=content_x,
        y=64,
        content=design["name"].upper(),
        fill=theme.text_secondary,
        font_size=18,
        letter_spacing=4,
    )

    # Pixel-based name.
    name_matrix = text_to_matrix(profile["name"])

    name_cell = 10
    name_gap = 3

    name_width = len(name_matrix[0]) * name_cell + (len(name_matrix[0]) - 1) * name_gap

    if content_x + name_width > width - padding:
        raise ValueError("Pixel name exceeds header width")

    start = len(svg.root)

    draw_matrix(
        svg,
        name_matrix,
        theme,
        x=content_x,
        y=92,
        cell_size=name_cell,
        gap=name_gap,
        radius=2,
        show_empty=False,
    )

    mark_pixels(
        svg,
        start,
        theme.contribution_levels[0],
        "name-pixel",
    )

    # Professional identity.
    svg.text(
        x=content_x,
        y=226,
        content=profile["role"],
        fill=theme.text,
        font_size=30,
        font_weight=600,
    )

    svg.text(
        x=content_x,
        y=263,
        content=profile["specialization"],
        fill=theme.text_secondary,
        font_size=23,
    )

    # Status indicator.
    svg.element(
        "circle",
        cx=content_x + 6,
        cy=303,
        r=6,
        fill=theme.accent_secondary,
    )

    svg.text(
        x=content_x + 24,
        y=309,
        content="SYSTEM OPERATIONAL",
        fill=theme.accent_secondary,
        font_size=16,
        letter_spacing=2,
    )

    return svg
