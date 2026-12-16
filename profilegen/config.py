"""Load and validate GitHub profile configuration."""

import tomllib
from pathlib import Path
from typing import Any

CONFIG_PATH = Path(__file__).with_name("config.toml")

REQUIRED_SECTIONS = (
    "profile",
    "links",
    "about",
    "stack",
    "currently",
    "design",
    "animation",
    "footer",
    "projects",
    "contributions",
)


def load_config(
    path: Path = CONFIG_PATH,
) -> dict[str, Any]:
    """Load profile configuration from a TOML file."""

    with path.open("rb") as file:
        config = tomllib.load(file)

    validate_config(config)

    return config


def validate_entries(
    entries: Any,
    required_fields: tuple[str, ...],
    section: str,
) -> None:
    """Validate a collection of profile entries."""

    if not isinstance(entries, list) or not entries:
        raise ValueError(f"Section '{section}' must contain at least one entry")

    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise ValueError(f"Invalid entry in '{section}' at index {index}")

        for field in required_fields:
            value = entry.get(field)

            if field == "number":
                valid = type(value) is int and value > 0
            else:
                valid = isinstance(value, str) and bool(value.strip())

            if not valid:
                raise ValueError(
                    f"Invalid field '{field}' in '{section}' at index {index}"
                )


def validate_config(config: dict[str, Any]) -> None:
    """Validate required profile configuration fields."""

    missing = [section for section in REQUIRED_SECTIONS if section not in config]

    if missing:
        raise ValueError(f"Missing configuration sections: {', '.join(missing)}")

    profile = config["profile"]

    for field in ("name", "username", "role"):
        value = profile.get(field)

        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Missing or invalid profile field: {field}")

        validate_entries(
            config["projects"],
            required_fields=(
                "name",
                "repository",
                "description",
                "language",
            ),
            section="projects",
        )

        validate_entries(
            config["contributions"],
            required_fields=(
                "name",
                "repository",
                "number",
                "title",
                "description",
                "language",
            ),
            section="contributions",
        )
