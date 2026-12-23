"""Tests for local technology icon rendering."""

from profilegen.icons import draw_icon, load_icon
from profilegen.svg import SVG
from profilegen.theme import DARK

SAMPLE_ICON = """
<svg xmlns="http://www.w3.org/2000/svg"
     viewBox="0 0 24 24">
    <path d="M0 0H24V24H0Z"/>
</svg>
"""


def test_load_existing_icon(tmp_path):
    path = tmp_path / "python.svg"
    path.write_text(SAMPLE_ICON, encoding="utf-8")

    assert load_icon("Python", tmp_path) == ("M0 0H24V24H0Z",)


def test_missing_icon(tmp_path):
    assert load_icon("Python", tmp_path) == ()


def test_unknown_technology(tmp_path):
    assert load_icon("Unknown", tmp_path) == ()


def test_invalid_svg(tmp_path):
    path = tmp_path / "python.svg"
    path.write_text("Invalid SVG", encoding="utf-8")

    assert load_icon("Python", tmp_path) == ()


def test_draw_existing_icon(tmp_path):
    path = tmp_path / "python.svg"
    path.write_text(SAMPLE_ICON, encoding="utf-8")

    svg = SVG(100, 100)

    draw_icon(
        svg,
        "Python",
        tmp_path,
        DARK,
        x=10,
        y=10,
    )

    paths = svg.root.findall("path")

    assert len(paths) == 1
    assert paths[0].get("fill") == DARK.accent


def test_draw_fallback_icon(tmp_path):
    svg = SVG(100, 100)

    draw_icon(
        svg,
        "SQL",
        tmp_path,
        DARK,
        x=10,
        y=10,
    )

    assert len(svg.root.findall("rect")) == 1
