"""Redraw every scene, in both languages and both themes.

    python src/build.py

The renders in render/ come from src/model and only change when that runs.
"""
from pen import ROOT, THEMES
from scenes import SCENES

OUT = ROOT / "assets"


def main():
    OUT.mkdir(exist_ok=True)
    for lang, t in (("en", lambda en, es: en), ("es", lambda en, es: es)):
        for theme in THEMES:
            for name, draw in SCENES.items():
                (OUT / f"{name}-{lang}-{theme}.svg").write_text(draw(theme, t), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
