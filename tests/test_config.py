"""Tests for profile configuration."""

import pytest

from profilegen.config import (
    REQUIRED_SECTIONS,
    load_config,
    validate_config,
)


def test_load_config():
    config = load_config()

    assert config["profile"]["username"] == "akshayatam"
    assert config["profile"]["name"] == "Akshay Atam"


def test_required_sections_exist():
    config = load_config()

    for section in REQUIRED_SECTIONS:
        assert section in config


def test_missing_section_raises_error():
    config = load_config()
    del config["links"]

    with pytest.raises(
        ValueError,
        match="Missing configuration sections",
    ):
        validate_config(config)


@pytest.mark.parametrize(
    "field",
    ["name", "username", "role"],
)
def test_missing_profile_field(field):
    config = load_config()
    del config["profile"][field]

    with pytest.raises(
        ValueError,
        match="Missing or invalid profile field",
    ):
        validate_config(config)


def test_design_dimensions():
    config = load_config()

    assert config["design"]["card_width"] > 0
    assert config["design"]["card_padding"] > 0


def test_projects_are_required():
    config = load_config()
    config["projects"] = []

    with pytest.raises(ValueError, match="projects"):
        validate_config(config)


def test_contributions_are_required():
    config = load_config()
    config["contributions"] = []

    with pytest.raises(ValueError, match="contributions"):
        validate_config(config)


def test_invalid_project():
    config = load_config()
    del config["projects"][0]["name"]

    with pytest.raises(ValueError, match="Invalid field 'name'"):
        validate_config(config)


def test_invalid_pull_request_number():
    config = load_config()
    config["contributions"][0]["number"] = -1

    with pytest.raises(ValueError, match="Invalid field 'number'"):
        validate_config(config)
