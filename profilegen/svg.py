"""Reusable SVG rendering primitives."""

from pathlib import Path
from xml.etree import ElementTree as ET

SVG_NAMESPACE = "http://www.w3.org/2000/svg"

Attribute = str | int | float


def normalize_attributes(
    attributes: dict[str, Attribute],
) -> dict[str, str]:
    """Convert Python-style attributes into SVG attributes."""

    return {
        key.rstrip("_").replace("_", "-"): str(value)
        for key, value in attributes.items()
    }


class SVG:
    """Construct an SVG document using reusable primitives."""

    def __init__(self, width: int, height: int) -> None:
        if width <= 0 or height <= 0:
            raise ValueError("SVG dimensions must be positive")

        self.width = width
        self.height = height

        self.root = ET.Element(
            "svg",
            {
                "xmlns": SVG_NAMESPACE,
                "width": str(width),
                "height": str(height),
                "viewBox": f"0 0 {width} {height}",
                "role": "img",
            },
        )

    def element(
        self,
        tag: str,
        parent: ET.Element | None = None,
        **attributes: Attribute,
    ) -> ET.Element:
        """Append an SVG element."""

        target = self.root if parent is None else parent

        return ET.SubElement(
            target,
            tag,
            normalize_attributes(attributes),
        )

    def title(self, content: str) -> ET.Element:
        """Add an accessible SVG title."""

        element = self.element("title")
        element.text = content
        return element

    def description(self, content: str) -> ET.Element:
        """Add an accessible SVG description."""

        element = self.element("desc")
        element.text = content
        return element

    def rect(
        self,
        x: float,
        y: float,
        width: float,
        height: float,
        fill: str,
        **attributes: Attribute,
    ) -> ET.Element:
        """Draw a rectangle."""

        return self.element(
            "rect",
            x=x,
            y=y,
            width=width,
            height=height,
            fill=fill,
            **attributes,
        )

    def text(
        self,
        x: float,
        y: float,
        content: str,
        fill: str,
        font_size: int = 24,
        **attributes: Attribute,
    ) -> ET.Element:
        """Draw text using a system monospace font stack."""

        element = self.element(
            "text",
            x=x,
            y=y,
            fill=fill,
            font_size=font_size,
            font_family="JetBrains Mono, Consolas, monospace",
            **attributes,
        )

        element.text = content
        return element

    def line(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        stroke: str,
        **attributes: Attribute,
    ) -> ET.Element:
        """Draw a line."""

        return self.element(
            "line",
            x1=x1,
            y1=y1,
            x2=x2,
            y2=y2,
            stroke=stroke,
            **attributes,
        )

    def group(
        self,
        **attributes: Attribute,
    ) -> ET.Element:
        """Create a group of SVG elements."""

        return self.element("g", **attributes)

    def style(self, css: str) -> ET.Element:
        """Embed CSS for styling and animation."""

        element = self.element("style")
        element.text = css
        return element

    def render(self) -> str:
        """Return the complete SVG document."""

        return ET.tostring(
            self.root,
            encoding="unicode",
        )

    def save(self, path: Path) -> Path:
        """Write the SVG document to disk."""

        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            self.render() + "\n",
            encoding="utf-8",
        )

        return path
