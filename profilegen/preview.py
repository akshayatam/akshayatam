"""Generate local previews of profile artwork."""

from pathlib import Path

from profilegen.cards.artwork import render_artwork
from profilegen.cards.header import render_header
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
        <p>Phase 03C / Identity header and artwork</p>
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
