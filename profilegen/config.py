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
)


def load_config(
    path: Path = CONFIG_PATH,
) -> dict[str, Any]:
    """Load profile configuration from a TOML file."""

    with path.open("rb") as file:
        config = tomllib.load(file)

    validate_config(config)

    return config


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
