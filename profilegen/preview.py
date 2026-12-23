"""Generate local previews of profile artwork."""

from html import escape
from pathlib import Path

from profilegen.cards.artwork import render_artwork
from profilegen.cards.contributions import render_contributions
from profilegen.cards.footer import render_footer
from profilegen.cards.header import render_header
from profilegen.cards.projects import render_project
from profilegen.cards.stack import render_stack
from profilegen.config import load_config
from profilegen.theme import THEMES

ROOT = Path(__file__).resolve().parent.parent
PREVIEW_DIR = ROOT / "preview"


def generate_preview() -> Path:
    """Generate artwork variants and an HTML comparison page."""

    config = load_config()
    artwork = config["artwork"]

    source = ROOT / artwork["source"]

    PREVIEW_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    cards = []

    for theme_name, theme in THEMES.items():
        header = render_header(
            config=config,
            theme=theme,
            root=ROOT,
        )

        header_filename = f"header-{theme_name}.svg"

        header.save(PREVIEW_DIR / "generated" / header_filename)

        cards.append(
            f"""
            <section class="{theme_name} header">
                <h2>{theme_name} / identity header</h2>
                <img
                    src="generated/{header_filename}"
                    alt="Profile identity header in {theme_name} mode"
                >
            </section>
            """
        )

        project_cards = []

        for project in config["projects"]:
            filename = f"project-{theme_name}-{project['repository']}.svg"

            svg = render_project(project, theme)

            svg.save(PREVIEW_DIR / "generated" / filename)

            repository_url = f"{config['links']['github']}/{project['repository']}"

            project_cards.append(
                f"""
                <a
                    href="{escape(repository_url)}"
                    target="_blank"
                    rel="noopener noreferrer"
                >
                    <img
                        src="generated/{escape(filename)}"
                        alt="{escape(project["name"])}"
                    >
                </a>
                """
            )

        cards.append(
            f"""
            <section class="{theme_name} projects">
                <h2>$ ls ~/projects</h2>
                <div class="project-list">
                    {"".join(project_cards)}
                </div>
            </section>
            """
        )

        stack_filename = f"stack-{theme_name}.svg"

        stack = render_stack(
            stack=config["stack"],
            theme=theme,
            icon_dir=ROOT / "assets/icons/simple-icons",
        )

        stack.save(PREVIEW_DIR / "generated" / stack_filename)

        cards.append(
            f"""
            <section class="{theme_name} stack">
                <h2>$ cat stack.toml</h2>
                <img
                    src="generated/{stack_filename}"
                    alt="Technology stack in {theme_name} mode"
                >
            </section>
            """
        )

        contributions_filename = f"contributions-{theme_name}.svg"

        timeline = render_contributions(
            config["contributions"],
            theme,
        )

        timeline.save(PREVIEW_DIR / "generated" / contributions_filename)

        contribution_links = []

        for contribution in config["contributions"]:
            url = (
                f"https://github.com/"
                f"{contribution['repository']}/pull/"
                f"{contribution['number']}"
            )

            label = f"{contribution['name']} #{contribution['number']}"

            contribution_links.append(
                f"""
                <a href="{escape(url)}"
                   target="_blank"
                   rel="noopener noreferrer">
                    {escape(label)}
                </a>
                """
            )

        cards.append(
            f"""
            <section class="{theme_name} contributions">
                <h2>$ git log --graph</h2>

                <img
                    src="generated/{contributions_filename}"
                    alt="Open-source contribution timeline"
                >

                <div class="contribution-links">
                    {"".join(contribution_links)}
                </div>
            </section>
            """
        )

        footer_filename = f"footer-{theme_name}.svg"

        footer = render_footer(config, theme)

        footer.save(PREVIEW_DIR / "generated" / footer_filename)

        cards.append(
            f"""
            <section class="{theme_name} footer">
                <h2>Terminal footer</h2>

                <img
                    src="../assets/glados.gif"
                    alt="GLaDOS animation"
                    class="glados"
                >

                <img
                    src="generated/{footer_filename}"
                    alt="Profile footer and terminal exit command"
                >
            </section>
            """
        )

        for mode in ("alpha", "luminance", "inverted"):
            svg = render_artwork(
                source=source,
                theme=theme,
                columns=artwork["columns"],
                rows=artwork["rows"],
                mode=mode,
                cell_size=artwork["cell_size"],
                gap=artwork["cell_gap"],
                radius=artwork["cell_radius"],
            )

            filename = f"artwork-{theme_name}-{mode}.svg"

            svg.save(PREVIEW_DIR / "generated" / filename)

            cards.append(
                f"""
                <section class="{theme_name}">
                    <h2>{theme_name} / {mode}</h2>
                    <img
                        src="generated/{filename}"
                        alt="Artwork: {theme_name}, {mode}"
                    >
                </section>
                """
            )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport"
          content="width=device-width, initial-scale=1">
    <title>Aperture Terminal Preview</title>
    <style>
        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            padding: 32px;
            background: #0d1117;
            color: #f0f6fc;
            font-family: monospace;
        }}

        main {{
            max-width: 1400px;
            margin: auto;
        }}

        .grid {{
            display: grid;
            grid-template-columns:
                repeat(auto-fit, minmax(min(100%, 340px), 1fr));
            gap: 24px;
        }}

        section {{
            padding: 20px;
            border-radius: 12px;
        }}

        section.dark {{
            background: #0d1117;
            color: #f0f6fc;
            border: 1px solid #30363d;
        }}

        section.light {{
            background: #ffffff;
            color: #24292f;
            border: 1px solid #d0d7de;
        }}

        section.header {{
            grid-column: 1 / -1;
        }}

        section.projects {{
            grid-column: 1 / -1;
        }}

        section.stack {{
            grid-column: 1 / -1;
        }}

        section.stack img {{
            max-width: 760px;
            margin: 0 auto;
        }}

        section.contributions,
        section.footer {{
            grid-column: 1 / -1;
        }}

        section.contributions img,
        section.footer img {{
            max-width: 760px;
            margin: 0 auto;
        }}

        section.footer img.glados {{
            width: 280px;
            margin: 12px auto 24px;
        }}

        .contribution-links {{
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 12px;
            margin-top: 20px;
            font-size: 12px;
        }}

        .contribution-links a {{
            color: inherit;
            text-decoration: underline;
            text-underline-offset: 4px;
        }}

        .project-list {{
            display: grid;
            gap: 12px;
            max-width: 760px;
            margin: 0 auto;
        }}

        .project-list a {{
            display: block;
            border-radius: 12px;
            transition: transform 150ms ease;
        }}

        .project-list a:hover {{
            transform: translateY(-2px);
        }}

        .project-list a:focus-visible {{
            outline: 2px solid #38bdf8;
            outline-offset: 4px;
        }}

        @media (prefers-reduced-motion: reduce) {{
            .project-list a {{
                transition: none;
            }}

            .project-list a:hover {{
                transform: none;
            }}
        }}

        img {{
            width: 100%;
            height: auto;
            display: block;
        }}

        h2 {{
            font-size: 14px;
            font-weight: normal;
        }}
    </style>
</head>
<body>
    <main>
        <h1>Aperture Terminal</h1>
        <p>Phase 03F / Open-source timeline and footer</p>
        <div class="grid">
            {"".join(cards)}
        </div>
    </main>
</body>
</html>
"""

    output = PREVIEW_DIR / "index.html"
    output.write_text(html, encoding="utf-8")

    return output


def main() -> None:
    """Generate the local artwork preview."""

    output = generate_preview()
    print(f"Generated preview: {output}")


if __name__ == "__main__":
    main()
