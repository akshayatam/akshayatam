"""Tests for featured project cards."""

from xml.etree import ElementTree as ET

import pytest

from profilegen.cards.projects import render_project
from profilegen.config import load_config
from profilegen.theme import DARK, LIGHT


@pytest.fixture
def project():
    return load_config()["projects"][0]


@pytest.mark.parametrize("theme", [DARK, LIGHT])
def test_project_rendering(project, theme):
    svg = render_project(project, theme)
    root = ET.fromstring(svg.render())

    assert root.tag.endswith("svg")
    assert svg.width == 760
    assert svg.height > 0


def test_project_content(project):
    svg = render_project(project, DARK)
    content = svg.render()

    assert project["name"] in content
    assert project["language"] in content
    assert project["description"] in content

    for tag in project["tags"]:
        assert tag in content


def test_project_is_deterministic(project):
    first = render_project(project, DARK)
    second = render_project(project, DARK)

    assert first.render() == second.render()


def test_project_theme_changes_output(project):
    dark = render_project(project, DARK)
    light = render_project(project, LIGHT)

    assert dark.render() != light.render()


def test_long_description_increases_height(project):
    short = render_project(project, DARK)

    project["description"] = (
        "A reproducible engineering benchmark for evaluating machine learning systems. "
    ) * 8

    long = render_project(project, DARK)

    assert long.height > short.height


def test_all_configured_projects_render():
    config = load_config()

    for project in config["projects"]:
        for theme in (DARK, LIGHT):
            svg = render_project(project, theme)

            ET.fromstring(svg.render())
