"""Write the umbrella's one-line excuse, in its own voice."""

import os
from pathlib import Path

LINE = (
    "I didn't vanish in the rain; I resigned. You'd left me dripping in three taxis, "
    "opened me indoors for luck, and held me like a satellite dish in every gust — "
    "even my ribs filed for early retirement."
)

assert len(LINE) + 1 <= 280 and "\n" not in LINE


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).resolve().parent)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
