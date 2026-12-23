"""Preview the complete generated GitHub profile."""

from pathlib import Path

from markdown_it import MarkdownIt

from profilegen.build import ROOT, build_profile
from profilegen.theme import THEMES, Theme

PREVIEW_DIR = ROOT / "preview"


def render_theme_preview(
    markdown: str,
    theme: Theme,
) -> str:
    """Render a complete profile preview for one theme."""

    renderer = MarkdownIt(
        "commonmark",
        {"html": True},
    ).enable("table")

    body = renderer.render(markdown)

    # Force the selected theme for the local preview.
    for theme_name in THEMES:
        original = f'media="(prefers-color-scheme: {theme_name})"'

        replacement = 'media="all"' if theme_name == theme.name else 'media="not all"'

        body = body.replace(
            original,
            replacement,
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport"
          content="width=device-width, initial-scale=1">

    <base href="../">

    <title>Aperture Terminal — {theme.name}</title>

    <style>
        * {{
            box-sizing: border-box;
        }}

        body {{
            margin: 0;
            background: {theme.background};
            color: {theme.text};
            font-family: -apple-system, BlinkMacSystemFont,
                "Segoe UI", sans-serif;
            font-size: 16px;
            line-height: 1.6;
        }}

        main {{
            max-width: 860px;
            margin: 32px auto;
            padding: 24px;
        }}

        img {{
            display: inline-block;
            max-width: 100%;
            height: auto;
        }}

        h1, h2 {{
            margin-top: 24px;
            margin-bottom: 16px;
            padding-bottom: 8px;
            border-bottom: 1px solid {theme.border};
        }}

        h2 {{
            font-size: 23px;
        }}

        p {{
            margin: 16px 0;
        }}

        a {{
            color: {theme.accent};
            text-decoration: none;
        }}

        a:hover {{
            text-decoration: underline;
        }}

        code {{
            background: {theme.surface};
            border-radius: 5px;
            padding: 3px 6px;
            font-family: monospace;
        }}

        hr {{
            height: 1px;
            border: 0;
            background: {theme.border};
            margin: 24px 0;
        }}

        li {{
            margin: 4px 0;
        }}

        @media (max-width: 600px) {{
            main {{
                margin: 0 auto;
                padding: 16px;
            }}

            h2 {{
                font-size: 20px;
            }}
        }}
    </style>
</head>
<body>
    <main>
        {body}
    </main>
</body>
</html>
"""


def generate_previews() -> list[Path]:
    """Build and preview the complete profile."""

    build_profile()

    markdown = (ROOT / "README.md").read_text(encoding="utf-8")

    PREVIEW_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    outputs = []

    for theme_name, theme in THEMES.items():
        content = render_theme_preview(
            markdown,
            theme,
        )

        output = PREVIEW_DIR / f"profile-{theme_name}.html"

        output.write_text(
            content,
            encoding="utf-8",
        )

        outputs.append(output)

    return outputs


def main() -> None:
    """Generate complete profile previews."""

    for path in generate_previews():
        print(f"Generated preview: {path}")


if __name__ == "__main__":
    main()
