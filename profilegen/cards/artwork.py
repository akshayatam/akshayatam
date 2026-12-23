"""Generate contribution-square artwork cards."""

from pathlib import Path

from profilegen.cards.base import (
    create_card,
    draw_divider,
    draw_section_label,
)
from profilegen.pixels import PixelMode, draw_matrix, image_to_matrix
from profilegen.svg import SVG
from profilegen.theme import Theme


def render_artwork(
    source: Path,
    theme: Theme,
    columns: int = 32,
    rows: int = 32,
    mode: PixelMode = "alpha",
    cell_size: int = 12,
    gap: int = 4,
    radius: int = 2,
) -> SVG:
    """Render an image as a themed contribution-square card."""

    matrix = image_to_matrix(
        source,
        columns=columns,
        rows=rows,
        mode=mode,
    )

    padding = 32
    grid_width = columns * cell_size + (columns - 1) * gap
    grid_height = rows * cell_size + (rows - 1) * gap

    width = max(grid_width + padding * 2, 400)
    height = grid_height + 160

    svg = create_card(
        width=width,
        height=height,
        theme=theme,
        title="Aperture Terminal artwork",
        description=(
            f"A contribution-square artwork matrix "
            f"with {columns} columns and {rows} rows."
        ),
    )

    draw_section_label(
        svg,
        "Aperture Matrix",
        theme,
    )

    draw_matrix(
        svg,
        matrix,
        theme,
        x=(width - grid_width) // 2,
        y=76,
        cell_size=cell_size,
        gap=gap,
        radius=radius,
    )

    divider_y = 76 + grid_height + 24

    draw_divider(svg, divider_y, theme)

    svg.text(
        x=padding,
        y=divider_y + 26,
        content=f"MATRIX: {columns} x {rows}",
        fill=theme.text_secondary,
        font_size=14,
    )

    svg.text(
        x=width - padding,
        y=divider_y + 26,
        content=mode.upper(),
        fill=theme.accent,
        font_size=14,
        text_anchor="end",
    )

    return svg
