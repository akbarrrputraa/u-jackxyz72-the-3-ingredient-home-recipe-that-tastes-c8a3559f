"""Write the one-line recipe entry for the make.fun bounty.

The gate wants UTF-8 text of 1 to 160 characters in /output/entry.txt.
The line names exactly three cheap ingredients (potato gnocchi, butter,
sage) and the elevating trick: fry undisturbed for a crisp crust, brown
the butter, and crisp the sage in it.
"""

from pathlib import Path

LINE = (
    "Potato gnocchi, butter, sage: fry undisturbed 3 min till crisp-golden, "
    "brown the butter, crisp sage in it, spoon over — nutty, crunchy, "
    "silky, restaurant-rich."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        # Local run outside the grader sandbox: fall back beside the repo.
        local = Path(__file__).resolve().parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
