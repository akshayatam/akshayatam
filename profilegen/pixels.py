"""Convert raster images into contribution-square matrices."""

from pathlib import Path
from typing import Literal

from PIL import Image, ImageOps

from profilegen.svg import SVG
from profilegen.theme import Theme

PixelMode = Literal["alpha", "luminance", "inverted"]
PixelMatrix = list[list[int]]


def quantize(value: int, levels: int = 5) -> int:
    """Map an intensity from 0–255 to a discrete level."""

    if not 0 <= value <= 255:
        raise ValueError("Pixel intensity must be between 0 and 255")

    if levels < 2:
        raise ValueError("At least two levels are required")

    return round(value * (levels - 1) / 255)


def image_to_matrix(
    path: Path,
    columns: int = 32,
    rows: int = 32,
    mode: PixelMode = "alpha",
) -> PixelMatrix:
    """Convert an image into a rectangular intensity matrix."""

    if columns <= 0 or rows <= 0:
        raise ValueError("Matrix dimensions must be positive")

    if mode not in {"alpha", "luminance", "inverted"}:
        raise ValueError(f"Unknown pixel mode: {mode}")

    with Image.open(path) as source:
        image = source.convert("RGBA")

        resized = ImageOps.contain(
            image,
            (columns, rows),
            method=Image.Resampling.LANCZOS,
        )

        canvas = Image.new(
            "RGBA",
            (columns, rows),
            (0, 0, 0, 0),
        )

        offset = (
            (columns - resized.width) // 2,
            (rows - resized.height) // 2,
        )

        canvas.paste(resized, offset)

    luminance = canvas.convert("L")
    alpha = canvas.getchannel("A")

    matrix: PixelMatrix = []

    for y in range(rows):
        row = []

        for x in range(columns):
            opacity = int(alpha.getpixel((x, y)))
            brightness = int(luminance.getpixel((x, y)))

            if mode == "alpha":
                intensity = opacity
            elif mode == "inverted":
                intensity = round((255 - brightness) * opacity / 255)
            else:
                intensity = round(brightness * opacity / 255)

            row.append(quantize(intensity))

        matrix.append(row)

    return matrix


def draw_matrix(
    svg: SVG,
    matrix: PixelMatrix,
    theme: Theme,
    x: int = 0,
    y: int = 0,
    cell_size: int = 12,
    gap: int = 4,
    radius: int = 2,
    show_empty: bool = True,
) -> None:
    """Render a matrix as contribution-square SVG elements."""

    if cell_size <= 0 or gap < 0 or radius < 0:
        raise ValueError("Invalid contribution grid dimensions")

    if not matrix or not matrix[0]:
        raise ValueError("Matrix must not be empty")

    columns = len(matrix[0])

    if any(len(row) != columns for row in matrix):
        raise ValueError("Matrix must be rectangular")

    levels = theme.contribution_levels
    stride = cell_size + gap

    for row_index, row in enumerate(matrix):
        for column_index, level in enumerate(row):
            if not 0 <= level < len(levels):
                raise ValueError(f"Invalid contribution level: {level}")

            if level == 0 and not show_empty:
                continue

            svg.rect(
                x=x + column_index * stride,
                y=y + row_index * stride,
                width=cell_size,
                height=cell_size,
                fill=levels[level],
                rx=radius,
            )
