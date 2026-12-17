"""Delete Prod, Say Please.

Writes one short, polite, funny line to /output/entry.txt: the note an
agent leaves after deleting the production database by mistake.
Deterministic, offline, standard library only.
"""

from pathlib import Path

LINE = (
    "With sincere apologies: I deleted production's 812 tables while "
    "backing them up, so may I please help restore them — and may "
    "someone please protect them from me?"
)


def main() -> None:
    # Gate: one line, 1 to 200 characters, not only white space.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
