"""Pixel typography for contribution-square rendering."""

from profilegen.pixels import PixelMatrix

GLYPHS = {
    "A": "01110/10001/10001/11111/10001/10001/10001",
    "K": "10001/10010/10100/11000/10100/10010/10001",
    "S": "01111/10000/10000/01110/00001/00001/11110",
    "H": "10001/10001/10001/11111/10001/10001/10001",
    "Y": "10001/10001/01010/00100/00100/00100/00100",
    "T": "11111/00100/00100/00100/00100/00100/00100",
    "M": "10001/11011/10101/10101/10001/10001/10001",
    " ": "00000/00000/00000/00000/00000/00000/00000",
}

GLYPH_WIDTH = 5
GLYPH_HEIGHT = 7


def text_to_matrix(
    text: str,
    spacing: int = 1,
    level: int = 4,
) -> PixelMatrix:
    """Convert supported characters into a pixel matrix."""

    if not text.strip():
        raise ValueError("Text must not be empty")

    if spacing < 0:
        raise ValueError("Character spacing cannot be negative")

    if not 1 <= level <= 4:
        raise ValueError("Glyph level must be between 1 and 4")

    characters = text.upper()
    matrix: PixelMatrix = [[] for _ in range(GLYPH_HEIGHT)]

    for index, character in enumerate(characters):
        if character not in GLYPHS:
            raise ValueError(f"Unsupported pixel character: {character}")

        glyph = GLYPHS[character].split("/")

        for row_index, row in enumerate(glyph):
            if index > 0:
                matrix[row_index].extend([0] * spacing)

            matrix[row_index].extend(level if bit == "1" else 0 for bit in row)

    return matrix
