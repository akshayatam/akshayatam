"""Generate production profile assets and documents."""

import re
from pathlib import Path
from typing import Any

from profilegen.cards.contributions import render_contributions
from profilegen.cards.footer import render_footer
from profilegen.cards.header import render_header
from profilegen.cards.projects import render_project
from profilegen.cards.stack import render_stack
from profilegen.config import load_config
from profilegen.render import render_readme
from profilegen.theme import THEMES

ROOT = Path(__file__).resolve().parent.parent

REPOSITORY_PATTERN = re.compile(r"^[A-Za-z0-9_.-]+$")


def generate_assets(
    config: dict[str, Any],
    output_dir: Path,
    source_root: Path = ROOT,
) -> list[Path]:
    """Generate all production SVG assets."""

    generated = []

    for theme_name, theme in THEMES.items():
        theme_dir = output_dir / theme_name

        icon_dir = source_root / "assets/icons/simple-icons"

        cards = {
            "header.svg": render_header(
                config,
                theme,
                source_root,
            ),
            "contributions.svg": render_contributions(
                config["contributions"],
                theme,
            ),
            "stack.svg": render_stack(
                config["stack"],
                theme,
                icon_dir,
            ),
            "footer.svg": render_footer(
                config,
                theme,
            ),
        }

        for project in config["projects"]:
            repository = project["repository"]

            if not REPOSITORY_PATTERN.fullmatch(repository):
                raise ValueError(f"Invalid repository name: {repository}")

            filename = f"project-{repository}.svg"

            if filename in cards:
                raise ValueError(f"Duplicate project: {repository}")

            cards[filename] = render_project(
                project,
                theme,
            )

        for filename, svg in cards.items():
            output = theme_dir / filename

            svg.save(output)

            generated.append(output)

    return generated


def build_profile(
    output_root: Path = ROOT,
) -> list[Path]:
    """Generate the complete profile."""

    config = load_config()

    asset_dir = output_root / "assets/cards"

    generated = generate_assets(
        config,
        asset_dir,
    )

    documents = {
        "README.md": render_readme(
            config,
            visual=True,
        ),
        "README.text.md": render_readme(
            config,
            visual=False,
        ),
    }

    for filename, content in documents.items():
        output = output_root / filename

        output.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        output.write_text(
            content,
            encoding="utf-8",
        )

        generated.append(output)

    return generated


def main() -> None:
    """Generate the production profile."""

    generated = build_profile()

    for path in generated:
        print(f"Generated: {path.relative_to(ROOT)}")

    print(f"\nGenerated {len(generated)} files.")


if __name__ == "__main__":
    main()
