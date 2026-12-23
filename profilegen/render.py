"""Render the GitHub profile from its configuration."""

from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, StrictUndefined

from profilegen.config import load_config

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_DIR = ROOT / "templates"
README_PATH = ROOT / "README.md"


def create_environment() -> Environment:
    """Create the template rendering environment."""

    return Environment(
        loader=FileSystemLoader(TEMPLATE_DIR),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
        autoescape=False,
    )


def render_readme(
    config: dict[str, Any],
    *,
    visual: bool = True,
) -> str:
    """Render the visual or text-only profile README."""

    environment = create_environment()
    template = environment.get_template("README.md.j2")

    return template.render(
        **config,
        visual=visual,
    )


def write_readme(
    output: Path = README_PATH,
) -> Path:
    """Generate and write the README."""

    content = render_readme(load_config())
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(content, encoding="utf-8")

    return output


def main() -> None:
    """Generate the profile README."""

    output = write_readme()

    print(f"Generated README: {output}")


if __name__ == "__main__":
    main()
