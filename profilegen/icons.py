"""Load and render locally stored technology icons."""

from pathlib import Path
from xml.etree import ElementTree as ET

from profilegen.svg import SVG
from profilegen.theme import Theme

ICON_SLUGS = {
    "Python": "python",
    "Rust": "rust",
    "TypeScript": "typescript",
    "PyTorch": "pytorch",
    "Hugging Face": "huggingface",
    "Qdrant": "qdrant",
    "LangGraph": "langgraph",
    "Polars": "polars",
    "Apache Spark": "apachespark",
    "PostgreSQL": "postgresql",
    "Docker": "docker",
    "FastAPI": "fastapi",
    "Linux": "linux",
    "Git": "git",
    "GCP": "googlecloud",
}

SVG_NAMESPACE = "http://www.w3.org/2000/svg"


def load_icon(
    technology: str,
    icon_dir: Path,
) -> tuple[str, ...]:
    """Extract path geometry from a local Simple Icons SVG."""

    slug = ICON_SLUGS.get(technology)

    if slug is None:
        return ()

    path = icon_dir / f"{slug}.svg"

    if not path.is_file():
        return ()

    try:
        root = ET.parse(path).getroot()
    except ET.ParseError, OSError:
        return ()

    if root.tag != f"{{{SVG_NAMESPACE}}}svg":
        return ()

    if root.get("viewBox") != "0 0 24 24":
        return ()

    return tuple(
        element.attrib["d"]
        for element in root.findall(f".//{{{SVG_NAMESPACE}}}path")
        if element.get("d")
    )


def draw_icon(
    svg: SVG,
    technology: str,
    icon_dir: Path,
    theme: Theme,
    x: float,
    y: float,
    size: int = 24,
) -> None:
    """Draw a technology icon or neutral fallback."""

    paths = load_icon(technology, icon_dir)

    if not paths:
        svg.rect(
            x=x + size * 0.25,
            y=y + size * 0.25,
            width=size * 0.5,
            height=size * 0.5,
            fill=theme.accent,
            rx=2,
        )

        return

    scale = size / 24

    for path in paths:
        svg.element(
            "path",
            d=path,
            fill=theme.accent,
            transform=(f"translate({x} {y}) scale({scale})"),
        )
