"""Integration tests for the production profile build."""

from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET

from profilegen.build import build_profile
from profilegen.config import load_config


class AssetParser(HTMLParser):
    """Collect local SVG asset references."""

    def __init__(self):
        super().__init__()

        self.assets: set[str] = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)

        for attribute in ("src", "srcset"):
            value = attributes.get(attribute)

            if value and value.startswith("assets/cards/"):
                self.assets.add(value)


def test_build_generates_expected_files(tmp_path):
    config = load_config()

    outputs = build_profile(tmp_path)

    cards_per_theme = 4 + len(config["projects"])

    expected = cards_per_theme * 2 + 2

    assert len(outputs) == expected

    assert all(path.is_file() for path in outputs)

    assert (tmp_path / "README.md").exists()
    assert (tmp_path / "README.text.md").exists()


def test_generated_svgs_are_valid(tmp_path):
    outputs = build_profile(tmp_path)

    for path in outputs:
        if path.suffix == ".svg":
            root = ET.parse(path).getroot()

            assert root.tag.endswith("svg")


def test_readme_asset_references(tmp_path):
    outputs = build_profile(tmp_path)

    content = (tmp_path / "README.md").read_text(encoding="utf-8")

    parser = AssetParser()
    parser.feed(content)

    expected = {
        path.relative_to(tmp_path).as_posix()
        for path in outputs
        if path.suffix == ".svg"
    }

    assert parser.assets == expected

    for asset in parser.assets:
        assert (tmp_path / Path(asset)).is_file()


def test_build_is_deterministic(tmp_path):
    first_outputs = build_profile(tmp_path)

    first = {path.relative_to(tmp_path): path.read_bytes() for path in first_outputs}

    second_outputs = build_profile(tmp_path)

    second = {path.relative_to(tmp_path): path.read_bytes() for path in second_outputs}

    assert first == second
