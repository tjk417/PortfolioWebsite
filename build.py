"""Build the static site: content.yaml + templates/ -> dist/index.html"""

import shutil
from datetime import datetime, timezone
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

ROOT = Path(__file__).parent
CONTENT_FILE = ROOT / "content.yaml"
TEMPLATES_DIR = ROOT / "templates"
STATIC_DIR = ROOT / "static"
OUTPUT_DIR = ROOT / "dist"


def main():
    # 1. Load the content.
    with CONTENT_FILE.open(encoding="utf-8") as f:
        content = yaml.safe_load(f)

    # 2. Set up Jinja2.
    #    autoescape: special characters in your content can't break the HTML.
    #    StrictUndefined: a typo like {{ intro.nmae }} fails the build loudly
    #    instead of silently rendering as blank.
    env = Environment(
        loader=FileSystemLoader(TEMPLATES_DIR),
        autoescape=select_autoescape(["html"]),
        undefined=StrictUndefined,
    )

    # 3. Render the page. Every top-level YAML key becomes a template variable.
    template = env.get_template("index.html")
    build_time = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    html = template.render(**content, build_time=build_time)

    # 4. Write a fresh output folder (removing old files so nothing stale is deployed).
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir()
    (OUTPUT_DIR / "index.html").write_text(html, encoding="utf-8")

    # 5. Copy CSS/JS alongside the page.
    if STATIC_DIR.exists():
        shutil.copytree(STATIC_DIR, OUTPUT_DIR / "static")
    else:
        print("Warning: no static/ folder found, so the page will have no CSS or JS.")

    print(f"Built {OUTPUT_DIR / 'index.html'}")


if __name__ == "__main__":
    main()
